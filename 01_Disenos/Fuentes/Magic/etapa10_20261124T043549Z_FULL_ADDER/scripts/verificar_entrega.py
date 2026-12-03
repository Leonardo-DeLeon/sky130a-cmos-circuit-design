"""Cross-check the delivered files against the measured Full Adder contract."""
from collections import Counter
import csv
import hashlib
from itertools import permutations
import json
from pathlib import Path
import re
from xml.etree import ElementTree as ET


def planes(file):
    return {name:sorted(block.splitlines()) for name,block in re.findall(
        r'^<< ([^\n]+) >>\n(.*?)(?=^<< |\Z)',file.read_text(),re.M|re.S)}


def subckts(path):
    return {name.lower():(ports.lower().split(),block) for name,ports,block in re.findall(
        r'^\.subckt (\w+) ([^\n]+)\n(.*?)^\.ends',path.read_text(),re.M|re.S|re.I)}


def devices(block):
    counts=Counter()
    for row in re.findall(r'^[xX](?:M)?\d+ .+$',block,re.M):
        _,d,g,s,body,model,*_=row.lower().split()
        expected='gnd' if model=='sky130_fd_pr__nfet_01v8' else 'vdd'
        assert model in ('sky130_fd_pr__nfet_01v8','sky130_fd_pr__pfet_01v8') and body==expected
        w,l=(float(re.search(rf'\b{prop}=([\d.]+)',row,re.I)[1]) for prop in ('w','l'))
        counts[(model,body,w,l)]+=1
    return counts


def instances(data):
    actual={}
    _,root=data['full_adder']
    for line in root.lower().splitlines():
        if line.startswith(('x_','xx_')):
            name,*nodes,cell=line.split()
            if name.startswith('xx_'):
                name=name[1:]
            iface=data[cell][0]
            assert len(nodes)==len(iface)
            actual[name]=(cell,dict(zip(iface,nodes)))
    return actual


def table(file):
    with file.open() as f:
        return list(csv.DictReader(f))


def states(code):
    a,b,cin=map(int,code)
    return dict(S=(a+b+cin)%2,Cout=(a+b+cin)//2,S1=a^b,C1=a&b,C2=(a^b)&cin)


def good(v,bit):
    return 1.44<=v<=1.85 if bit else -.05<=v<=.36


def verify(project):
    run=project/'20261124T043549Z_r01'
    phy=run/'fisico'
    backup=project.parents[1]/'respaldos_cmos'/project.name
    ha=backup/'magic_practicas/etapa9_20261124T041950Z_HALF_ADDER'
    old_or=backup/'magic_practicas/etapa3_OR2_20261123T223246Z'
    sheets={**dict.fromkeys(('HALF_ADDER','XOR2_CMOS','AND2_COMPACT'),ha/'diseno'),
            **dict.fromkeys(('OR2','NOR2_COMPACT','inver'),old_or)}
    for cell,src in sheets.items():
        for ext in ('sch','sym'):
            name=f'{cell}.{ext}'
            assert (project/'diseno'/name).read_bytes()==(src/name).read_bytes()
    for cell in ('HALF_ADDER','XOR2_CMOS','AND2_COMPACT'):
        name=f'{cell}.mag'
        assert (phy/name).read_bytes()==(ha/'20261124T041950Z_r01'/'fisico'/name).read_bytes()
    p0,p1=planes(old_or/'OR2.mag'),planes(phy/'OR2.mag')
    assert {'nwell','nmos','pmos','nsubdiffcont','psubdiffcont'}<=p0.keys()
    connected={'locali','metal1','metal2','viali','m2contact','metal3','via2','labels','checkpaint','end'}
    for layer in p0.keys()-connected:
        assert p0[layer]==p1[layer],layer
    ref,ex=subckts(run/'FULL_ADDER.spice'),subckts(phy/'FULL_ADDER_lvs.spice')
    ports={'a','b','cin','s','cout','vdd','gnd'}
    expected={
        'x_ha1':('half_adder',dict(a='a',b='b',s='s1',c='c1',vdd='vdd',gnd='gnd')),
        'x_ha2':('half_adder',dict(a='s1',b='cin',s='s',c='c2',vdd='vdd',gnd='gnd')),
        'x_or':('or2',dict(a='c1',b='c2',y='cout',vdd='vdd',gnd='gnd')),
    }
    for dataset in (ref,ex):
        assert len(dataset['full_adder'][0])==7 and set(dataset['full_adder'][0])==ports
        assert instances(dataset)==expected,instances(dataset)
    for cell,n in [('xor2_cmos',12),('and2_compact',6)]:
        a,b=devices(ref[cell][1]),devices(ex[cell][1])
        assert a==b and sum(b.values())==n
    original_or=subckts(old_or/'or2_lvs.spice')['or2'][1]
    or_devices=devices(ex['or2'][1])
    assert or_devices==devices(original_or) and sum(or_devices.values())==6
    pex=subckts(run/'FULL_ADDER_parasitos.spice')
    pins,rc=pex['full_adder_rc']
    assert len(pins)==7 and set(pins)==ports
    assert tuple(len(re.findall(rf'^{kind}\d+ ',rc,re.M)) for kind in 'XRC')==(42,323,227)
    codes={f'{i:03b}' for i in range(8)}
    plan=table(run/'estimulos.csv')
    assert {(r['origen'],r['destino']) for r in plan if r['modo']=='alineado'}==set(permutations(codes,2))
    assert Counter((r['modo'],r['hamming']) for r in plan)=={
        ('alineado','1'):24,('alineado','2'):24,('alineado','3'):8,('desfasado','2'):24,('desfasado','3'):8}
    metrics=json.loads((run/'resultados_pre_post.json').read_text())
    assert metrics['banco_xschem']['transiciones_correctas']==88
    for phase in ('pre','post'):
        m=metrics[phase]
        assert (m['dc_correctos'],m['niveles_correctos'],m['tran_correctos'],m['retardos'])==(8,16,88,36)
        dc=table(run/f'{phase}_dc.csv')
        assert {r['ABCin'] for r in dc}==codes and len(dc)==8
        for r in dc:
            assert all(good(float(r[k+'_V']),states(r['ABCin'])[k]) for k in ('S','Cout'))
        dynamic=table(run/f'{phase}_tran.csv')
        assert len(dynamic)==len({(r['origen'],r['destino'],r['modo']) for r in dynamic})==88
        for r in dynamic:
            assert r['cumple']=='True'
            for side in ('origen','destino'):
                assert all(good(float(r[f'{k}_{side}_V']),bit) for k,bit in states(r[side]).items())
        assert {(r['AB'],r['flanco']) for r in m['cin_cout']}=={(ab,f) for ab in ('01','10') for f in ('subida','bajada')}
    drc=(phy/'drc.log').read_text()
    assert 'The current style is "drc(full)".' in drc
    assert dict(re.findall(r'^DRC_COUNT (\w+) (\d+)$',drc,re.M))==dict.fromkeys(
        ('XOR2_CMOS','AND2_COMPACT','HALF_ADDER','OR2','FULL_ADDER'),'0')
    lvs=(run/'FULL_ADDER_lvs.out').read_text()
    assert 'Final result: Circuits match uniquely.' in lvs and 'Device classes FULL_ADDER and FULL_ADDER are equivalent.' in lvs
    assert not re.search(r'property errors|mismatch',lvs,re.I)
    ki=json.loads((phy/'FULL_ADDER_klayout_intento02.json').read_text())
    top=ki['celdas']['FULL_ADDER']
    assert ki['top']=='FULL_ADDER' and len(ki['celdas'])==5
    assert ki['sha256']==hashlib.sha256((phy/'FULL_ADDER.gds').read_bytes()).hexdigest()
    assert {key.lower() for key in top['capa_por_puerto']}==ports and set(top['capa_por_puerto'].values())=={70}
    assert top['instancias']=={'OR2':1,'HALF_ADDER':2}
    assert top['canales_MOS']==42 and top['taps_en_nwell']==top['taps_fuera_nwell']==16
    assert (phy/ki['imagen']).read_bytes().startswith(b'\x89PNG')
    for name in ('transitorio_pre.svg','cin_cout.svg','glitch_max.svg','conmutacion_acarreo.svg','peor_glitch_cout.svg'):
        ET.parse(run/name)
    replay=json.loads((project/'20261124T044238Z_reproduccion/cotejo.json').read_text())
    assert replay['RC_equivalente'] and replay['GDS_identico_salvo_fechas']
    return dict(actividad=13,estado='COMPLETA',conexiones_S1_C1_C2=True,
                HA_identico_a_original=True,OR2_MOS_y_cuerpos_preservados=True,
                MOS_totales=42,casos_DC_por_modelo=8,niveles_validos_por_modelo=16,
                transiciones_por_modelo=88,retardos_por_modelo=36,arcos_Cin_Cout_por_modelo=4,
                DRC=0,LVS='FULL_ADDER',puertos=7,GDS_inspeccionado=ki['sha256'],
                reproduccion_verificada=True)


if __name__=='__main__':
    print(json.dumps(verify(Path(__file__).resolve().parents[1]),indent=2))
