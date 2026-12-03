"""Verify top wiring by port name, MOS properties and RC body continuity."""
from collections import Counter, defaultdict
import json
from pathlib import Path
import re

from banco import PORTS, INTERNALS
from esquematicos import CMP1_PORTS

PARENS = re.compile(r'^\.subckt (\w+) ([^\n]+)\n(.*?)^\.ends', re.M | re.S | re.I)
MODELS = {'sky130_fd_pr__nfet_01v8':'gnd', 'sky130_fd_pr__pfet_01v8':'vdd'}


def subckts(path):
    data = path.read_text().lower()
    data = re.sub(r'\n\+\s*', ' ', data)
    return {cell:(ports.split(), [line.split() for line in block.splitlines() if line.strip()])
            for cell,ports,block in PARENS.findall(data)}


def read_instances(data,cell,port_order):
    ports,body=data[cell]
    assert ports==[pin.lower() for pin in port_order],(cell,ports)
    instances={}
    for name,*nets,model in (r for r in body if r[0].startswith('x')):
        iface=data[model][0]
        assert len(nets)==len(iface)
        instances[name.lstrip('x')]=(model,dict(zip(iface,nets)))
    return instances


def top_wiring(data):
    actual=read_instances(data,'cmp2',PORTS)
    aliases={'xgt/a':'g1','xlt/a':'l1','xpg/b':'g0','xpl/b':'l0',
             'xpg/z':'pg','xpl/z':'pl'}
    for _,wires in actual.values():
        for pin,net in wires.items():
            wires[pin]=aliases.get(net,net)
    expected={}
    for name,nets in (('msb',('a1','b1','g1','e1','l1')),
                      ('lsb',('a0','b0','g0','e0','l0'))):
        expected[name]=('cmp1',dict(zip(
            ('a','b','gt','eq','lt','vdd','gnd'),(*nets,'vdd','gnd'))))
    for name,cell,a,b,y in (('pg','and2_compact','e1','g0','pg'),
                             ('eq','and2_compact','e1','e0','eq'),
                             ('pl','and2_compact','e1','l0','pl'),
                             ('gt','or2','g1','pg','gt'),
                             ('lt','or2','l1','pl','lt')):
        expected[name]=(cell,dict(a=a,b=b,vdd='vdd',gnd='gnd',
                                  **{'z' if cell=='and2_compact' else 'y':y}))
    assert actual==expected,(actual,expected)
    return actual


def bit_wiring(data):
    actual=read_instances(data,'cmp1',CMP1_PORTS)
    expected={'eq':('xnor2',dict(a='a',b='b',y='eq',vdd='vdd',gnd='gnd')),
              'gt':('and2_compact',dict(a='a',b='nb',z='gt',vdd='vdd',gnd='gnd')),
              'lt':('and2_compact',dict(a='na',b='b',z='lt',vdd='vdd',gnd='gnd'))}
    for key,net,out in (('ia','a','na'),('ib','b','nb')):
        model=actual[key][0]
        assert model in ('inv','inver')
        expected[key]=(model,dict(input=net,out=out,vdd='vdd',gnd='gnd'))
    expected={name:(model if model!='inv' else 'inver',wires) for name,(model,wires) in expected.items()}
    normalized={name:(model if model!='inv' else 'inver',wires) for name,(model,wires) in actual.items()}
    # Magic can keep the child path as the canonical name of an unlabelled net.
    for _,wires in normalized.values():
        for pin,net in list(wires.items()):
            if '/' in net:
                owner,wire=net.lower().split('/',1)
                aliases={('xia','out'):'na',('xib','out'):'nb',
                         ('xlt','a'):'na',('xgt','b'):'nb'}
                wires[pin]=aliases.get((owner,wire),net)
    assert normalized==expected,(normalized,expected)
    return normalized


def properties(row, body):
    model = row[5]
    vals = {k:float(v) for field in row[6:] if '=' in field for k,v in (field.split('=',1),)}
    assert body == MODELS[model], row
    return (model, body, vals['w'], vals['l'], vals.get('nf',1), vals.get('mult',1))


def hierarchy_inventory(data, cell, rails):
    ports, rows = data[cell]
    inventory = Counter()
    for row in rows:
        if not row[0].startswith('x'):
            continue
        if row[-1] in data:
            child_ports = data[row[-1]][0]
            assert len(row[1:-1]) == len(child_ports)
            child_rails = {p:rails.get(n,n) for p,n in zip(child_ports,row[1:-1])}
            inventory.update(hierarchy_inventory(data,row[-1],child_rails))
        else:
            inventory[properties(row, rails.get(row[4],row[4]))] += 1
    return inventory


def reachable(neighbors, root):
    visited = {root}
    pending = [root]
    while pending:
        new = neighbors[pending.pop()] - visited
        visited.update(new)
        pending.extend(new)
    return visited


def rc_inventory(data):
    ports, rows = data['cmp2_rc']
    assert ports == [pin.lower() for pin in PORTS], ports
    neighbors = defaultdict(set)
    r, c, inventory = [], [], Counter()
    for row in rows:
        if row[0].startswith('r'):
            a,b = row[1:3]
            neighbors[a].add(b)
            neighbors[b].add(a)
            r.append(row)
        if row[0].startswith('c'):
            c.append(row)
    power = {p:reachable(neighbors,p) for p in ('vdd','gnd')}
    assert power['vdd'].isdisjoint(power['gnd'])
    for row in rows:
        if row[0].startswith('x'):
            rail = MODELS[row[5]]
            assert row[4] in power[rail], row
            inventory[properties(row,rail)] += 1
    assert len(r)>0 and len(c)>0, (len(r),len(c))
    carries = {}
    for pin in (p.lower() for p in INTERNALS):
        subnet = reachable(neighbors,pin)
        assert len(subnet)>2 and all(subnet.isdisjoint(p) for p in power.values())
        assert all(x not in subnet for x in ports)
        device_terminals = [(row[0],i) for row in rows if row[0].startswith('x')
                            for i,n in enumerate(row[1:5]) if n in subnet]
        assert device_terminals, pin
        c_count = sum(a in subnet or b in subnet for _,a,b,*_ in c)
        assert c_count > 0
        carries[pin] = dict(nodos_R=len(subnet),terminales_MOS=device_terminals,capacitores=c_count)
    return inventory, len(r),len(c), carries


pre = subckts(Path('CMP2.spice'))
lvs = subckts(Path('fisico/CMP2_lvs.spice'))
rc = subckts(Path('CMP2_parasitos.spice'))
assert top_wiring(pre)==top_wiring(lvs)
assert bit_wiring(pre)==bit_wiring(lvs)
a = hierarchy_inventory(pre,'cmp2',{})
b = hierarchy_inventory(lvs,'cmp2',{})
c,r_count,c_count,equalities = rc_inventory(rc)
assert a==b==c,(a,b,c)
assert sum(a.values())==98 and all(sum(v for k,v in a.items() if k[1]==p)==49 for p in ('vdd','gnd'))
matcher=Path('CMP2_lvs.out').read_text()
assert 'Final result: Circuits match uniquely.' in matcher
assert not re.search(r'property errors|property mismatches|do not match',matcher,re.I),matcher
report=dict(puertos=pre['cmp2'][0],instancias=top_wiring(lvs),
            cmp1=bit_wiring(lvs),mos=98,
            inventario=[dict(modelo=m,cuerpo=bulk,W_um=w,L_um=l,nf=n,mult=u,cantidad=v)
                        for (m,bulk,w,l,n,u),v in sorted(a.items())],
            copias_geometricas_identicas=all((Path('fisico')/f.name).read_bytes()==f.read_bytes()
                for f in (Path(__file__).resolve().parents[1]/'layout_fuente').glob('*.mag')),
            resistencias_RC=r_count,capacitancias_RC=c_count,igualdades_RC=equalities)
assert report['copias_geometricas_identicas']
Path('control_fisico.json').write_text(json.dumps(report,indent=2)+'\n')
print('FISICO',len(report['puertos']),report['mos'],r_count,c_count)
