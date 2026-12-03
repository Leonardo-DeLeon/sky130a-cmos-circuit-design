from pathlib import Path
import os, subprocess, json, hashlib, resource
R=Path(__file__).resolve().parent
resource.setrlimit(resource.RLIMIT_NOFILE,(1024,1024))
P=Path('/usr/local/share/pdk/sky130A')
D=R/'resultados/gds_reimportado'; D.mkdir(exist_ok=True)
script=f'''gds read {R}/espejo_corriente.gds
load espejo_corriente
drc style drc(full)
drc check
drc catchup
puts "DRC_GDS_COUNT=[drc list count total]"
puts "DRC_GDS_DETAILS=[drc listall why]"
extract all
ext2spice lvs
ext2spice -o gds_extraido.spice
quit -noprompt
'''
(D/'verificar_gds.tcl').write_text(script)
def run(args,log):
    p=subprocess.run(args,cwd=D,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    (R/'logs'/log).write_text(p.stdout)
    assert p.returncode==0,p.stdout
    return p.stdout
out=run(['magic','-dnull','-noconsole','-rcfile',str(P/'libs.tech/magic/sky130A.magicrc'),'verificar_gds.tcl'],'gds_drc.log')
assert 'DRC_GDS_COUNT=0' in out,out
run(['netgen','-batch','lvs','gds_extraido.spice espejo_corriente',str(R/'espejo_corriente.spice')+' espejo_corriente',str(P/'libs.tech/netgen/sky130A_setup.tcl'),str(R/'logs/gds_lvs.out')],'gds_netgen.log')
for name in ['lvs.out','gds_lvs.out']:
    s=(R/'logs'/name).read_text()
    assert 'Circuits match uniquely.' in s and 'Property errors were found' not in s,s
print('GDS reimportado: DRC=0 y LVS MATCH sin errores de propiedades.')
env={}
for command in [['xschem','--version'],['ngspice','--version'],['magic','--version'],['netgen','-batch']]:
    p=subprocess.run(command,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    env[command[0]]=dict(path=__import__('shutil').which(command[0]),version_output=p.stdout)
env['pdk']=dict(path=str(P),libraries=sorted(x.name for x in (P/'libs.ref').iterdir()),nodeinfo=json.loads((P/'.config/nodeinfo.json').read_text()))
env['configuration']={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in [P/'libs.tech/magic/sky130A.tech',P/'libs.tech/netgen/sky130A_setup.tcl',P/'libs.tech/ngspice/sky130.lib.spice',P/'libs.tech/xschem/xschemrc',P/'libs.tech/klayout/tech/sky130A.lyt'] if p.exists()}
(R/'resultados/entorno.json').write_text(json.dumps(env,indent=2))
