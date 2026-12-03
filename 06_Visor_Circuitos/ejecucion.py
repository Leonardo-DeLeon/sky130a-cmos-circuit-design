"""Ejecución de bancos y preparación de copias para consulta."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import os
import re
import shutil
import subprocess
import tempfile

from proyecto import ROOT

INPUT = re.compile(r'^([ \t]*\.(?:inc(?:lude)?|lib)\s+)(?:"([^"]+)"|\x27([^\x27]+)\x27|([^ \t\r\n]+))([^\r\n]*)$', re.I|re.M)
CONTROL = re.compile(r'^\s*(?:shell|source|exec|cd|load)\b', re.I|re.M)
OUTPUT = re.compile(r'^\s*(?:wrdata|write|hardcopy|print|echo)\b\s+([^\s]+)(.*)$', re.I|re.M)
ORIGINAL_PDK = '/usr/local/share/pdk/sky130A/'

def dentro(path, base=ROOT):
    resolved = Path(path).resolve(strict=True)
    if resolved!=base and base not in resolved.parents:
        raise ValueError(f'Ruta fuera del directorio permitido: {path}')
    return resolved

def modelo(env):
    return (Path(env['PDK_ROOT'])/env['PDK']).resolve()

def esquema_copia(source, work, env):
    source=dentro(source)
    profile=work/'preferencias'
    profile.mkdir()
    design=ROOT/'01_Disenos'
    pdk=modelo(env)
    for pattern in ('*.sch','*.sym'):
        for path in design.rglob(pattern):
            dest=work/path.relative_to(ROOT)
            dest.parent.mkdir(parents=True,exist_ok=True)
            data=path.read_bytes()
            if path.suffix=='.sch':
                data=re.sub(rb'^([ \t]*\.(?:lib|include) |[^\n]*value="\.(?:lib|include) )"?/usr/local/share/pdk/sky130A/([^"\s]+)"?',
                            lambda m:m[1]+b'"'+os.fsencode(pdk/m[2].decode())+b'"',data,flags=re.M)
                # Las cadenas de los atributos Xschem requieren comillas escapadas.
                data=re.sub(rb'(value="\.(?:lib|include) )"([^"\n]+)"',rb'\1\\"\2\\"',data)
            dest.write_bytes(data)
    copied=work/source.relative_to(ROOT)
    return copied, dict(env,SKY130_DESIGN=str(copied.parent),SKY130_SCRATCH=str(work),SPICE_USERINIT_DIR=str(work))

def deck(source, work, env):
    pdk=modelo(env)
    loaded={}
    def normalize(file):
        file=dentro(file)
        if file in loaded:
            return loaded[file]
        dst=work/file.relative_to(ROOT)
        dst.parent.mkdir(parents=True,exist_ok=True)
        loaded[file]=dst
        raw=file.read_text(errors='surrogateescape')
        for block in re.findall(r'^\s*\.control\b(.*?)^\s*\.endc\b',raw,re.I|re.M|re.S):
            if CONTROL.search(block):
                raise ValueError(f'Comando externo o entrada implícita en {file.name}')
            for name, tail in OUTPUT.findall(block):
                for path in [name]+re.findall(r'>\s*([^\s]+)',tail):
                    address=Path(path)
                    if address.is_absolute() or '..' in address.parts or any(c in path for c in ('\\','$','~',';')):
                        raise ValueError(f'Ruta de salida requiere revisión: {path}')
                    if address.parent!=Path('.'):
                        (work/address.parent).mkdir(parents=True,exist_ok=True)
        def include(m):
            name=m[2] or m[3] or m[4]
            if m[1].strip().lower()=='.lib' and not m[5].strip():
                return m[0]
            if name.startswith('@SKY130_PDK@/'):
                dep=dentro(pdk/name[len('@SKY130_PDK@/'):],pdk)
            else:
                dep=normalize(file.parent/name)
            return m[1]+'"'+str(dep)+'"'+m[5]
        dst.write_text(INPUT.sub(include,raw),errors='surrogateescape')
        return dst
    return normalize(source),loaded

def validar_banco(source, env):
    with tempfile.TemporaryDirectory(prefix='sky130_validar_') as tmp:
        deck(source,Path(tmp),env)

def ejecutar_banco(source, runs, ngspice, env):
    runs.mkdir(exist_ok=True,parents=True)
    stamp=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    work=Path(tempfile.mkdtemp(prefix=f'{stamp}_{source.stem}_',dir=runs))
    print(f'Nueva corrida\n{work}',flush=True)
    entry, loaded=deck(source,work,env)
    with (work/'SHA256_ENTRADAS.txt').open('w') as f:
        for path in sorted(loaded):
            f.write(f'{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(ROOT)}\n')
    cmd = [ngspice, '-n', '-b', '-o', 'ngspice.log']
    text = entry.read_text(errors='replace')
    if not re.search(r'^\s*\.control\b', text, re.I | re.M) and re.search(
        r'^\s*\.(?:op|dc|tran|ac|noise)\b', text, re.I | re.M
    ):
        cmd.extend(['-r', 'ondas.raw'])
    cmd.append(str(entry))
    env=dict(env,SPICE_USERINIT_DIR=str(work))
    with (work/'traza.log').open('w') as trace:
        print(str(work),cmd,file=trace,flush=True)
        result=subprocess.run(cmd,cwd=work,stdout=trace,stderr=subprocess.STDOUT,env=env)
        print(f'exit={result.returncode}',file=trace)
    result.check_returncode()
    log=(work/'ngspice.log').read_text(errors='replace')
    if re.search(r'^\s*(?:fatal error|error:)\b|simulation\(s\) aborted',log,re.I|re.M):
        raise ValueError(f'Ngspice informa un error. Revisa {work}/ngspice.log')
    return work
