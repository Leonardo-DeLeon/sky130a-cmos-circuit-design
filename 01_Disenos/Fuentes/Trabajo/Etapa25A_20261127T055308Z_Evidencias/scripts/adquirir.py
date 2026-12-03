"""Prepare separate evidence and execute only the requested Ngspice runs."""
import concurrent.futures
import csv
import datetime
import hashlib
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import zipfile

UNIT = Path(__file__).resolve().parents[1]
ROOT = UNIT.parents[2]
AUDIT = ROOT / '04_Documentacion/Auditorias/2026-11-26_ETAPA_24'
RING = UNIT.parent / 'Etapa23_20261127T033654Z_Act33_RING5/20261127T035756447924365Z_principal'
PDK = Path('/usr/local/share/pdk/sky130A')
MODEL = PDK / 'libs.tech/ngspice/sky130.lib.spice'
SPICE = '/usr/local/bin/ngspice'
MIRROR_ZIP = 'ec764aa75cb2e37949aae43bd6505a399b3a8eaf3b987aee9c4f3ecfe1852db9'
MIRROR_MANIFEST = '948b6956e42cc5bdcf328d2260776cbf7b512bfb87d36b7c9b63635652becc99'
MIRROR_GDS = '4095dcf4a08fa651b7f363f95b814c202b9b4bb83615bf34ef2e48727c191721'
PRESERVED = []


def sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as handle:
        for block in iter(lambda: handle.read(1048576), b''):
            digest.update(block)
    return digest.hexdigest()


def copy(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    original = sha(src)
    shutil.copy2(src, dst)
    assert sha(dst) == original == sha(src)
    PRESERVED.append([str(src), original, dst.relative_to(UNIT).as_posix()])


def table(path, columns, rows):
    with path.open('w', newline='') as output:
        writer = csv.writer(output)
        writer.writerow(columns)
        writer.writerows(rows)


def gate(name, historical_folder):
    folder = UNIT / name
    historical = Path('@PERFIL_HISTORICO@/magic_practicas') / historical_folder
    revision = historical / 'etapa1_20261123T221824Z'
    hist = revision / 'historico_work'
    registry = folder / 'historico'
    count = 4 if name == 'NOR2' else 6
    pattern = re.compile(r'^\.tran\b', re.I | re.M)
    hits = []
    for file in sorted(historical.rglob('*.spice')):
        contents = file.read_text(errors='replace')
        if pattern.search(contents):
            includes = re.findall(r'^\.include\s+(.+)', contents, re.M | re.I)
            hits.append([file, ' | '.join(includes), sha(file)])
    assert hits and all(f'{name}_POST.spice' in row[1] for row in hits)
    table(folder/'busqueda_transitorios.csv', ['ruta', 'include', 'sha256'], hits)
    source_files = [revision / n for n in ['INFORME.md', 'trazabilidad.json', 'SHA256SUMS.txt', 'tabla_dc.csv',
                                          'dc.svg', 'resultados.json', 'pre_dut.inc', 'post_dut.inc']]
    for mode in ('pre', 'post'):
        source_files.extend(p for p in revision.glob(f'{mode}_[ab]_*.?*') if p.suffix in {'.spice','.tsv','.log'})
    source_files += [hist/n for n in [
        f'{name}_COMPACT.sch', f'{name}_COMPACT.mag', f'{name}_COMPACT.gds', f'{name}_COMPACT.spice',
        f'{name}_REFERENCE.spice', f'{name}_POST.spice', f'{name}_waveforms.txt', f'{name}_lvs.out',
        'GDS_lvs.out','POST_tt_27.spice', 'POST_tt_27.log', 'magic.log', 'klayout_actual.json',
        'evidencia_drc_lvs.json', 'simulation_results.json', 'SHA256.json', 'LEEME.md',
    ]]
    if name == 'AND2':
        source_files.extend(hist/n for n in ['SCHEMATIC.spice', 'final_verification.log'])
    for src in source_files:
        copy(src, registry/src.relative_to(revision))
    reference = hist/f'{name}_REFERENCE.spice'
    net = reference.read_text()
    top = f'{name}_COMPACT'
    assert f'.subckt {top} A B Z VDD GND' in net
    assert len(re.findall(r'^XM\d+ .*W=0\.42 .*', net, re.M)) == count
    assert net.count('L=0.15') == count
    assert [line for line in net.splitlines() if re.match(r'^XM|^\+',line)] == [
        line for line in (revision/'pre_dut.inc').read_text().splitlines() if re.match(r'^XM|^\+',line)
    ]
    if name == 'AND2':
        assert [line for line in net.splitlines() if re.match(r'^XM|^\+',line)] == [
            line for line in (hist/'SCHEMATIC.spice').read_text().splitlines() if re.match(r'^XM|^\+',line)
        ]
    with (revision/'tabla_dc.csv').open() as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 16 and all(row['resultado']=='PASS' for row in rows)
    old = (hist/'POST_tt_27.spice').read_text()
    assert re.fullmatch(r'.*\n\.end\s*', old, re.S)
    new = old.replace(f'{name} extracted capacitances', f'{name} referencia esquemática definitiva')
    new = new.replace(f'.include {name}_POST.spice', f'.include historico/historico_work/{reference.name}')
    new = new.replace(f'wrdata {name}_waveforms.txt', f'wrdata {name}_pre_waveforms.txt')
    new = new.replace('.endc','quit\n.endc')
    out = folder / 'PRE_tt_27.spice'
    out.write_text(new)
    return [(folder, [SPICE, '-n', '-b', out.name])]


def ring():
    folder = UNIT/'RING5'
    for name in ('SHA256SUMS.txt','fisico','xschem'):
        source = RING/name
        for src in sorted(source.rglob('*')) if source.is_dir() else [source]:
            if src.is_file():
                copy(src, folder/'historico'/src.relative_to(RING))
    for name in ('diseno','INFORME.md','INCIDENCIAS.md','MATRIZ.md','SHA256_ENTRADAS.txt','scripts/criterios.json'):
        source = RING.parent/name
        for src in sorted(source.rglob('*')) if source.is_dir() else [source]:
            if src.is_file():
                copy(src, folder/'historico_unidad'/src.relative_to(RING.parent))
    rc = RING/'fisico/RING5_RC.spice'
    lines = rc.read_text().lower().splitlines()
    topology = {}
    for line in lines:
        if line.startswith('r'):
            _, left, right, _ = line.split()
            topology.setdefault(left,set()).add(right)
            topology.setdefault(right,set()).add(left)
    contracted = {}
    for node in ['vdd','gnd','out','n1','n2','n3','n4','n5']:
        todo = [node]
        while todo:
            terminal = todo.pop()
            if terminal in contracted:
                assert contracted[terminal] == node
                continue
            contracted[terminal] = node
            todo.extend(topology.get(terminal, ()))
    ext = {}
    for line in (RING/'fisico/RING5_FLAT.res.ext').read_text().lower().splitlines():
        if line.startswith('device '):
            parts = line.split()
            body, gate, diffusion1, diffusion2 = re.findall(r'"([^"]+)"',line)
            ext[gate] = parts[2],int(parts[3]),body,{diffusion1,diffusion2}
    schematic = (RING/'xschem/RING5.spice').read_text().lower()
    gate_rows = {}
    instances = {}
    node_for_pre = lambda node: 'vdd' if node == 'vdd' else ('0' if node == 'gnd' else ('out' if node == 'out' else 'xosc.'+node))
    for line in schematic.splitlines():
        if re.match(r'^x(?:[1-5]|buf[1-3])\s',line):
            name,g,vdd,gnd,d,inv = line.split()
            assert (vdd,gnd,inv)==('vdd','gnd','inver')
            gate_rows[name] = g,d
        elif re.match(r'^xm[12]\s',line):
            name,d,g,s,b,model,*parameters = line.split()
            assert d=='out' and g=='input' and s==b
            assert 'l=0.15' in parameters and 'w=0.42' in parameters
            instances[model] = name,s
    assert len(gate_rows)==8 and len(instances)==2
    devices = []
    for line in filter(lambda line: re.match(r'^x\d+ ',line),lines):
        inst,d,g,s,b,model,*parameters = line.split()
        assert 'l=0.15' in parameters and 'w=0.42' in parameters
        ext_model,x,ext_body,ext_ds = ext[g]
        assert (ext_model,ext_body,ext_ds)==(model,b,{d,s})
        stage = (x-58)//340 + 1
        assert x == 58 + 340*(stage-1)
        pre_stage = f'x{stage}' if stage<=5 else f'xbuf{stage-5}'
        pre_mos,rail = instances[model]
        pre_g,pre_d = gate_rows[pre_stage]
        actual = (contracted[d],contracted[g],contracted[s],contracted[b])
        reference = (pre_d,pre_g,rail,rail)
        swap = actual != reference
        assert actual == (reference[2],reference[1],reference[0],reference[3]) if swap else actual==reference
        devices.append([f'{pre_stage}.{pre_mos}', inst, model, x, 'D/S' if swap else 'directa',
                        *map(node_for_pre,reference),*('xosc.'+node for node in (d,g,s,b)),*actual])
    assert len(devices)==len({row[0] for row in devices})==16
    devices.sort(key=lambda row: (row[3],row[2]))
    table(folder/'mapa_terminales.csv',
          ['mos_esquematico','mos_rc','modelo','x_ext','orientacion_rc','pre_D','pre_G','pre_S','pre_B',
           'post_D','post_G','post_S','post_B','rc_D_contraido','rc_G_contraido','rc_S_contraido','rc_B_contraido'], devices)
    jobs = []
    for phase in ('pre','post'):
        nodes = sorted({node for row in devices for node in row[5 if phase=='pre' else 9:9 if phase=='pre' else 13]}-{'0'})
        for case in ('C_pos','VDD_1p85'):
            originals = RING/phase/case
            for name in ('banco.spice','medidas.json','periodos.csv','nodos.csv','comando.log','ngspice.log'):
                copy(originals/name, folder/'historico'/phase/case/name)
            template = (originals/'banco.spice').read_text()
            assert [line for line in template.splitlines() if line.startswith('.include ')] == [
                '.include "'+str(RING / ('xschem/RING5.spice' if phase=='pre' else 'fisico/RING5_RC.spice'))+'"'
            ]
            assert '.save v(vdd) i(vvdd) v(xosc.n1) v(xosc.n2) v(xosc.n3) v(xosc.n4) v(xosc.n5) v(out)' in template
            new = template.replace(str(RING)+'/', '../../../historico/')
            saved = set(re.search(r'^\.save (.+)',new,re.M)[1].split())
            probes = sorted({f'v({node})' for node in nodes} - saved)
            for start in range(0,len(probes),8):
                new = new.replace('.tran ', '.save '+' '.join(probes[start:start+8])+'\n.tran ',1)
            for method,step in (('trap',2),('trap',1),('trap',.5),('gear',1),('gear',.5)):
                leaf = folder/phase/case/f'{method}_{step:g}ps'
                leaf.mkdir(parents=True,exist_ok=True)
                contents = new.replace('method=trap',f'method={method}').replace(
                        '.tran 2p 55n 0 2p', f'.tran {step:g}p 55n 0 {step:g}p')
                (leaf/'banco.spice').write_text(contents)
                jobs.append((leaf,[SPICE,'-n','-b','-r','ondas.raw','banco.spice']))
    return jobs


def simulate(job):
    cwd, command = job
    assert not (cwd/'.spiceinit').exists()
    environment = dict(os.environ, PDK_ROOT=str(PDK.parent), PDK=PDK.name)
    started = datetime.datetime.now(datetime.timezone.utc)
    with (cwd/'ngspice.log').open('xb') as output:
        res = subprocess.run(command,cwd=cwd,env=environment,stdout=output,stderr=subprocess.STDOUT)
    elapsed = (datetime.datetime.now(datetime.timezone.utc)-started).total_seconds()
    report = {'cwd':str(cwd),'command':command,'PDK_ROOT':str(PDK.parent),'PDK':PDK.name,
              'entrada_sha256':sha(cwd/command[-1]),'utc':started.isoformat(),'duracion_s':elapsed,'codigo':res.returncode}
    (cwd/'comando.json').write_text(json.dumps(report,indent=2)+'\n')
    log = (cwd/'ngspice.log').read_text(errors='replace')
    assert res.returncode == 0 and not re.search(r'^Error|aborted|timestep too small',log,re.I|re.M),str(cwd)
    assert 'No. of Data Rows' in log, str(cwd)
    return report


def mirror():
    folder = UNIT/'Espejo'
    canonical = folder/'Espejo_Corriente_NMOS_1a1_historico'
    outer_path = ROOT/'04_Documentacion/Auditorias_Work/Auditoria_SKY130A_20261123.zip'
    catalog = json.loads((ROOT/'06_Visor_Circuitos/catalogo.json').read_text())
    active = Path(next(a for a in catalog['actividades'] if a['numero']==30)['variantes'][0]['carpeta'])
    outer = zipfile.ZipFile(outer_path)
    payload = outer.read('Espejo_Corriente_NMOS.zip')
    h = lambda data: hashlib.sha256(data).hexdigest()
    assert h(payload)==MIRROR_ZIP
    (folder/'Espejo_Corriente_NMOS.zip').write_bytes(payload)
    with zipfile.ZipFile(io.BytesIO(payload)) as zip_archive:
        prefix = 'Espejo_Corriente_NMOS/'
        manifest_name = 'MANIFIESTO_SHA256.json'
        manifest = zip_archive.read(prefix+manifest_name)
        assert h(manifest)==MIRROR_MANIFEST==sha(active/manifest_name)
        entries = json.loads(manifest)
        assert len(entries)==136 and sorted(zip_archive.namelist())==sorted(prefix+n for n in (*entries,manifest_name))
        assert zip_archive.testzip() is None
        registry = []
        differences = []
        historical_rows = {row['archivo']:row for row in csv.DictReader((AUDIT/'COTEJO_ESPEJO_136.csv').open())}
        for name, expected in sorted({**entries,manifest_name:MIRROR_MANIFEST}.items()):
            assert not Path(name).is_absolute() and '..' not in Path(name).parts
            data = zip_archive.read(prefix+name)
            assert h(data)==expected
            target = canonical/name
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes(data)
            assert sha(target)==expected
            active_sha = sha(active/name)
            derived = ''
            if active_sha!=expected:
                assert active_sha==historical_rows[name]['activo']==h(outer.read(prefix+name))
                derived = f'Derivados_activos/{name}'
                copy(active/name, folder/derived)
                differences.append(name)
            registry.append([name,expected,sha(target),active_sha,derived,historical_rows.get(name,{}).get('comparacion','')])
        assert sha(canonical/'espejo_corriente.gds')==MIRROR_GDS==sha(active/'espejo_corriente.gds')
        assert len(differences)==16 and sum(x.endswith('.log') for x in differences)==12 and sum(x.endswith('.svg') for x in differences)==4
        table(folder/'COTEJO_RECUPERACION.csv',['miembro','sha256_historico','sha256_recuperado','sha256_activo','derivado','explicacion_etapa24'],registry)
        (folder/'SHA256SUMS_REVISION_CANONICA.txt').write_text(''.join(f'{row[1]}  Espejo_Corriente_NMOS_1a1_historico/{row[0]}\n' for row in registry))
    (folder/'procedencia.json').write_text(json.dumps({
        'revision_oficial':'NMOS 1:1, snapshot histórico Work 2026-11-23','zip_exterior':str(outer_path.resolve()),
        'sha256_zip_exterior':sha(outer_path),'miembro_zip':'Espejo_Corriente_NMOS.zip',
        'sha256_zip_interno':MIRROR_ZIP,'sha256_manifiesto':MIRROR_MANIFEST,'sha256_gds':MIRROR_GDS,
        'copia_activa':str(active),'revisiones_didacticas':['1:2 W=8 µm','1:2 por dedos'],'extraido':'C concentrada',
    },indent=2,ensure_ascii=False)+'\n')


def main():
    jobs = gate('NOR2','NOR2_COMPACT') + gate('AND2','AND2_COMPACT_2026-10-19') + ring()
    mirror()
    for src in [ROOT/'04_Documentacion/Actividades_diseno_electronico.pdf',
                ROOT/'04_Documentacion/REQUISITOS_PDF.md',AUDIT/'Registros/PDF_TEXTO.txt',
                AUDIT/'COTEJO_ESPEJO_136.csv',AUDIT/'RING5_TENSIONES_TERMINALES.csv']:
        name = ('ETAPA24_' if AUDIT in src.parents else '')+src.name
        copy(src,UNIT/'Fuentes'/name)
    table(UNIT/'Registros/ARCHIVOS_PRESERVADOS.csv',['origen','sha256','copia_etapa25a'],PRESERVED)
    for reference in [MODEL, Path(SPICE), PDK/'.config/nodeinfo.json']:
        PRESERVED.append([str(reference), sha(reference), ''])
    table(UNIT/'Registros/SHA256_ENTRADAS.csv',['origen','sha256','copia_etapa25a'],PRESERVED)
    with (UNIT/'Registros/ngspice_version.txt').open('x') as output:
        subprocess.run([SPICE,'--version'],stdout=output,check=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        for result in pool.map(simulate,jobs):
            print(result['codigo'],result['cwd'],round(result['duracion_s'],2),flush=True)


if __name__=='__main__':
    main()
