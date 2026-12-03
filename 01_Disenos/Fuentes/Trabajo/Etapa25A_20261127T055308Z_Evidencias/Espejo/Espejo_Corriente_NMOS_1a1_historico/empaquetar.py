"""Audita la entrega guardada y crea un ZIP con manifiesto SHA-256."""
from pathlib import Path
import hashlib, json, re, zipfile
import numpy as np
R=Path(__file__).resolve().parent
required=['espejo_corriente.sch','espejo_corriente.mag','espejo_corriente.gds',
          'tb_espejo_corriente.sch','INFORME.md','LEEME.md',
          'resultados/layout_klayout.png','resultados/klayout.json']
for f in required: assert (R/f).stat().st_size>0,f
for f,marker in [('logs/magic.log','DRC_COUNT=0'),('logs/gds_drc.log','DRC_GDS_COUNT=0')]:
    assert marker in (R/f).read_text(),f
for f in ['logs/lvs.out','logs/gds_lvs.out']:
    s=(R/f).read_text()
    assert 'Circuits match uniquely.' in s and 'Property errors were found' not in s,f
rows=json.loads((R/'resultados/op.json').read_text())
assert len(rows)==12
for row in rows:
    name=row['name']
    assert not re.search(r'Error:|no such|unknown parameter',(R/f'logs/{name}.log').read_text(),re.I),name
    for m in ['m1','m2']:
        assert row[m+'_margin_square_V']>0 and row[m+'_margin_bsim_V']>0,name
    assert abs(row['m1_vgs']-row['m2_vgs'])<1e-6,name
    for kind in ['dc','tran']:
        a=np.loadtxt(R/f'resultados/{name}_{kind}.txt',skiprows=1)
        assert a.ndim==2 and a.shape[1]==3 and np.isfinite(a).all(),(name,kind)
        assert np.all(np.diff(a[:,0])>0),(name,kind)
        if kind=='dc':
            assert len(a)==361 and abs(a[0,0])<1e-12 and abs(a[-1,0]-1.8)<1e-12,name
            assert abs(a[180,2]-row['io'])<1e-10,name
def devices(text):
    text=re.sub(r'\n\+\s*',' ',text)
    return [' '.join(l.split()) for l in text.splitlines() if l.startswith(('XM1 ','XM2 '))]
for schematic,case in [('tb_espejo_corriente','pre_20u'),('tb_espejo_corriente_1a2','ratio_1a2'),('tb_espejo_corriente_1a2_dedos','ratio_1a2_dedos')]:
    assert devices((R/(schematic+'.spice')).read_text())==devices((R/f'simulaciones/{case}.spice').read_text()),schematic
a=np.loadtxt(R/'resultados/tb_interactivo_dc.txt',skiprows=1)
b=np.loadtxt(R/'resultados/pre_20u_dc.txt',skiprows=1)
assert a.shape==b.shape and np.allclose(a,b,rtol=1e-7,atol=1e-12)
assert json.loads((R/'resultados/klayout.json').read_text())['channel_count']==2
for f in ['INFORME.md','LEEME.md']:
    s=(R/f).read_text(encoding='utf-8')
    assert not any(ord(c)<32 and c not in '\n\r\t' for c in s),f
    for image in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',s): assert (R/image).is_file(),image
status=dict(status='VERIFICADO',nominal=dict(W_um=4,L_um=2,IREF_uA=20,VOUT_V=.9,VDD_V=1.8,corner='tt',temperature_C=27),
            DRC_Magic=0,LVS='MATCH',DRC_GDS_reimportado=0,LVS_GDS='MATCH',
            KLayout='GDS leido; dos canales de 4 x 2 um',OP_cases=len(rows),
            testbench_Xschem_matches_automated_DC=True,
            limitations=['Sin imagenes del profesor adjuntas','PEX capacitiva, sin red distribuida R','Layout fisico solamente 1:1','Sin Monte Carlo, barrido termico ni signoff de chip completo'])
(R/'resultados/estado_entrega.json').write_text(json.dumps(status,indent=2),encoding='utf-8')
files=sorted(p for p in R.rglob('*') if p.is_file() and p.name!='MANIFIESTO_SHA256.json' and '__pycache__' not in p.parts)
manifest={str(p.relative_to(R)).replace('\\','/'):hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
(R/'MANIFIESTO_SHA256.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
archive=R.parent/'Espejo_Corriente_NMOS.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for p in files+[R/'MANIFIESTO_SHA256.json']: z.write(p,str(Path(R.name)/p.relative_to(R)))
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    for f,digest in manifest.items():
        assert hashlib.sha256(z.read(R.name+'/'+f)).hexdigest()==digest,f
print(json.dumps(dict(archive=str(archive),files=len(files)+1,bytes=archive.stat().st_size,sha256=hashlib.sha256(archive.read_bytes()).hexdigest(),checks=status),indent=2))
