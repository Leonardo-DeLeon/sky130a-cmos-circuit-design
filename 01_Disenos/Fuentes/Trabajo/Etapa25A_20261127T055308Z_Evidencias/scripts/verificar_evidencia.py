"""Recheck the source manifests, copies, and independent data exports."""
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess

import numpy as np
from adquirir import AUDIT, ROOT, RING, UNIT, copy, sha, table, PRESERVED
from analizar import LIMITS, PAIRS, intervals, raw


def catalog_rows(path):
    with path.open() as handle:
        return list(csv.DictReader(handle))


def check_manifests():
    destinations = [
        (Path('@MAGIC_HISTORICO@/NOR2_COMPACT/etapa1_20261123T221824Z'),85),
        (Path('@MAGIC_HISTORICO@/AND2_COMPACT_2026-10-19/etapa1_20261123T221824Z'),94),
        (RING,401),
        (RING.parent,None),
        (AUDIT,116),
        (UNIT/'Espejo',137),
    ]
    for folder,count in destinations:
        name = 'SHA256SUMS_AUDITORIA.txt' if folder==AUDIT else (
               'SHA256SUMS_REVISION_CANONICA.txt' if folder==UNIT/'Espejo' else 'SHA256SUMS.txt')
        manifest = folder/name
        found=len(manifest.read_text().splitlines())
        assert count is None or count==found
        subprocess.run(['sha256sum','--quiet','-c',name],cwd=folder,check=True)
        print(f'OK sha256sum --quiet -c {name} · {found} entradas · cwd {folder}',flush=True)
    previous=catalog_rows(UNIT/'Registros/ARCHIVOS_PRESERVADOS.csv')
    for name,folder in zip(('NOR2','AND2'),(x[0] for x in destinations)):
        canonical=UNIT/name/'historico'
        for file in sorted(folder.rglob('*')):
            if file.is_file() and not (canonical/file.relative_to(folder)).exists():
                copy(file,canonical/file.relative_to(folder))
        subprocess.run(['sha256sum','--quiet','-c','SHA256SUMS.txt'],cwd=canonical,check=True)
        print(f'OK réplica íntegra de {name} · {canonical}')
    for mode in ('pre','post'):
        for case in ('C_pos','VDD_1p85'):
            original=RING/mode/case/'ondas.raw'
            target=UNIT/'RING5/historico'/mode/case/'ondas.raw'
            copy(original,target)
            new=UNIT/'RING5'/mode/case/'trap_2ps/ondas.raw'
            t,old=raw(original)
            nt,instrumented=raw(new)
            assert np.array_equal(t,nt)
            assert all(np.array_equal(v,instrumented[k]) for k,v in old.items())
            print(f'OK datos idénticos para los {len(old)} vectores comunes de {mode}/{case} en trap 2 ps')
    previous += [dict(zip(('origen','sha256','copia_etapa25a'),row)) for row in PRESERVED]
    for row in previous:
        assert sha(Path(row['origen']))==row['sha256']==sha(UNIT/row['copia_etapa25a']),row
    cols=['origen','sha256','copia_etapa25a']
    table(UNIT/'Registros/ARCHIVOS_PRESERVADOS.csv',cols,([r[c] for c in cols] for r in previous))
    print(f'OK {len(previous)} copias de fuentes originales verificadas')
    hashes=[]; active=0
    for row in catalog_rows(UNIT/'Registros/RESPALDO_SHA256.csv'):
        src,dst=Path(row['original']),Path(row['respaldo'])
        if row['tipo']=='archivo':
            assert sha(src)==row['sha256']==sha(dst),row
            if '/Espejo_Corriente_NMOS/' in str(src):
                active+=1
        else:
            assert src.is_symlink() and dst.is_symlink()
            assert str(src.readlink()) == str(dst.readlink()) == row['destino_enlace']
            assert hashlib.sha256(row['destino_enlace'].encode()).hexdigest()==row['sha256']
        hashes.append(row['sha256'])
    assert len(hashes)==156
    print(f'OK {len(hashes)} copias de respaldo verificadas antes de la integración, {active} archivos de la copia activa')
    assert all(r['coincide']=='True' for r in catalog_rows(UNIT/'Registros/MODELOS_TT_SHA256.csv'))
    compuertas=Path('@PERFIL_HISTORICO@/.local/bin/compuertas')
    assert sha(compuertas)=='0b0e56942148b252b3dca0e55f63e39fca03e067c6a0cc116692214b389f7962'
    print('OK compuertas y huellas de las 170 dependencias TT')


def check_ring_exports():
    records=catalog_rows(UNIT/'RING5_TENSIONES_TERMINALES.csv')
    assert len(records)==6400
    data=UNIT/'RING5'
    idx=catalog_rows(data/'SHA256_RAW.csv')
    assert len(idx)==20
    results=[]
    for report in idx:
        path=UNIT/report['archivo_raw']
        assert sha(path)==report['sha256']
        if path.parent.name!='trap_0.5ps':
            continue
        side,case=path.parents[2].name,path.parents[1].name
        export=path.with_name('nodos_terminales.csv')
        time,vectors=raw(path)
        with export.open() as lines:
            names=lines.readline().strip().split(',')
            wave=np.loadtxt(lines,delimiter=',')
        assert np.array_equal(wave[:,0],time)
        assert all(np.array_equal(wave[:,i],vectors[n]) for i,n in enumerate(names[1:],start=1))
        count=0
        for item in records:
            if (item['fase'],item['caso'],item['ventana'],item['metodo_paso'])!=(side,case,'total','trap_0.5ps'):
                continue
            def column(node):
                return wave[:,names.index(f'v({node})')] if node!='0' else np.zeros_like(time)
            trace=column(item['nodo_positivo'])-column(item['nodo_negativo'])
            assert np.isclose(np.min(trace),float(item['min_V']),rtol=0,atol=1e-14)
            assert np.isclose(np.max(trace),float(item['max_V']),rtol=0,atol=1e-14)
            if item['limite_inferior_V']:
                for limit,field,greater in (('limite_inferior_V','duracion_bajo_ns',False),
                                            ('limite_superior_V','duracion_sobre_ns',True)):
                    starts,ends=intervals(time,trace,float(item[limit]),above=greater)
                    assert abs(float(np.sum(ends-starts))-float(item[field]))<1e-9
            count+=1
        assert count==80
        results.append([export.relative_to(UNIT),sha(export),len(wave),len(names),count,report['sha256']])
        print(f'OK identidad numérica RAW/CSV y recálculo terminal de {side}/{case} · {len(wave)} muestras')
    table(data/'COTEJO_CSV_RAW.csv',['csv','sha256_csv','muestras','columnas','pares_recalculados','sha256_raw'],results)


if __name__=='__main__':
    check_manifests()
    check_ring_exports()
