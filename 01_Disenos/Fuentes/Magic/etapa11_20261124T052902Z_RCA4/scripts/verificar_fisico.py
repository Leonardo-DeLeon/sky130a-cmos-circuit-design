"""Verify top wiring by port name, MOS properties and RC body continuity."""
from collections import Counter, defaultdict
import json
from pathlib import Path
import re

from banco import A, B, CARRIES, PORTS, SUM

PARENS = re.compile(r'^\.subckt (\w+) ([^\n]+)\n(.*?)^\.ends', re.M | re.S | re.I)
MODELS = {'sky130_fd_pr__nfet_01v8':'gnd', 'sky130_fd_pr__pfet_01v8':'vdd'}


def subckts(path):
    data = path.read_text().lower()
    data = re.sub(r'\n\+\s*', ' ', data)
    return {cell:(ports.split(), [line.split() for line in block.splitlines() if line.strip()])
            for cell,ports,block in PARENS.findall(data)}


def top_wiring(data):
    ports, body = data['rca4']
    assert ports == [pin.lower() for pin in PORTS], ports
    rows = [line for line in body if line[0].startswith('x')]
    expected = {}
    for i in range(4):
        nets = (A[i], B[i], ('Cin',*CARRIES)[i], SUM[i], (*CARRIES,'Cout')[i], 'VDD', 'GND')
        expected[f'fa{i}'] = dict(zip(('a','b','cin','s','cout','vdd','gnd'), (p.lower() for p in nets)))
    actual = {}
    for name,*nets,cell in rows:
        assert cell == 'full_adder', (name, cell)
        iface = data[cell][0]
        assert len(nets) == len(iface)
        actual[name.lstrip('x')] = dict(zip(iface,nets))
    assert actual == expected, (actual,expected)
    return actual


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
    ports, rows = data['rca4_rc']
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
    assert len(r)>4*300 and len(c)>4*200, (len(r),len(c))
    carries = {}
    for pin in ('c1','c2','c3'):
        subnet = reachable(neighbors,pin)
        assert len(subnet)>5 and all(subnet.isdisjoint(p) for p in power.values())
        assert all(x not in subnet for x in ports)
        device_terminals = [(row[0],i) for row in rows if row[0].startswith('x')
                            for i,n in enumerate(row[1:5]) if n in subnet]
        assert device_terminals, pin
        c_count = sum(a in subnet or b in subnet for _,a,b,*_ in c)
        assert c_count > 0
        carries[pin] = dict(nodos_R=len(subnet),terminales_MOS=device_terminals,capacitores=c_count)
    return inventory, len(r),len(c), carries


pre = subckts(Path('RCA4.spice'))
lvs = subckts(Path('fisico/RCA4_lvs.spice'))
rc = subckts(Path('RCA4_parasitos.spice'))
ref = subckts(Path(__file__).resolve().parents[1]/'referencia_FA/FULL_ADDER.spice')
assert top_wiring(pre)==top_wiring(lvs)
assert pre['full_adder'] == ref['full_adder']
one = hierarchy_inventory(ref, 'full_adder', {})
a = hierarchy_inventory(pre, 'rca4', {})
b = hierarchy_inventory(lvs, 'rca4', {})
c, r_count, c_count, carries = rc_inventory(rc)
assert a == b == c and a == Counter({k:4*v for k,v in one.items()}), (a,b,c)
assert sum(a.values()) == 168
assert sum(v for k,v in a.items() if k[1]=='vdd') == 84
assert sum(v for k,v in a.items() if k[1]=='gnd') == 84
matcher = Path('RCA4_lvs.out').read_text()
assert 'Final result: Circuits match uniquely.' in matcher
assert not re.search(r'property errors|property mismatches|do not match',matcher,re.I), matcher
report = dict(puertos=pre['rca4'][0],instancias=top_wiring(lvs),mos=168,
              inventario=[dict(modelo=m,cuerpo=bulk,W_um=w,L_um=l,nf=n,mult=u,cantidad=v)
                          for (m,bulk,w,l,n,u),v in sorted(a.items())],
              copias_geometricas_identicas=all((Path('fisico')/f.name).read_bytes()==f.read_bytes()
                  for f in (Path(__file__).resolve().parents[1]/'layout_fuente').glob('*.mag')),
              resistencias_RC=r_count,capacitancias_RC=c_count,acarreos_RC=carries)
assert report['copias_geometricas_identicas']
Path('control_fisico.json').write_text(json.dumps(report,indent=2)+'\n')
print('FISICO', len(report['puertos']), report['mos'], r_count,c_count)
