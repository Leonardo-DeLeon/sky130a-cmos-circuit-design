from pathlib import Path
import re,subprocess,os,resource
R=Path(__file__).resolve().parent;os.chdir(R)
resource.setrlimit(resource.RLIMIT_NOFILE,(1024,1024))
for p in R.glob('*.sym'):
    p.write_text(p.read_text().replace('B 4 -80 -50 80 50 {}','B 4 -80 -50 80 50 {fill=false}'))
for p in R.glob('tb_*.sch'):
    t=p.read_text().replace('print v(IREF) v(ID2) -i(VOUT)','let iout=-i(VOUT)\nprint v(IREF) v(ID2) iout').replace('dc VOUT 0 1.8 0.01','dc VOUT 0 1.8 0.005')
    p.write_text(t)
    cmd=['xschem','--rcfile','xschemrc','-n','-s','-x','-q','-o',str(R),'-N',p.stem+'.spice',p.name]
    result=subprocess.run(cmd,capture_output=True,text=True)
    (R/'logs'/(p.stem+'-netlist.log')).write_text(result.stdout+result.stderr)
    assert result.returncode==0
for name in ['espejo_corriente','tb_espejo_corriente']:
    command=f'xschem print svg resultados/{name}.svg 1600 1100 50 0 1050 {1050 if name.startswith("tb") else 600}'
    # Con Tk activo se evitan los avisos de tk scaling de la exportacion sin GUI.
    result=subprocess.run(['xschem','--rcfile','xschemrc','-q','--command',command,name+'.sch'],capture_output=True,text=True)
    (R/'logs'/('render_'+name+'.log')).write_text(result.stdout+result.stderr)
    assert result.returncode==0
result=subprocess.run(['ngspice','-b','tb_espejo_corriente.spice'],capture_output=True,text=True)
(R/'logs/tb_xschem_ejecutado.log').write_text(result.stdout+result.stderr)
assert result.returncode==0
assert 'Error:' not in result.stdout+result.stderr
print('Banco Xschem final ejecutado correctamente.')
