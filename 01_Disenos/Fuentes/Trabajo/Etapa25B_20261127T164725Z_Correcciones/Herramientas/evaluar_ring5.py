"""Lee los CSV ya publicados para contrastar las referencias D/S del canal."""
import csv
from hashlib import sha256
from pathlib import Path

UNIT = Path(__file__).resolve().parents[1]
ORIGEN = next(UNIT.parent.glob('Etapa25A_*'))


def main():
    with (ORIGEN/'RING5/mapa_terminales.csv').open() as f:
        mos = {r['mos_esquematico']:r for r in csv.DictReader(f)}
    with (ORIGEN/'RING5_TENSIONES_TERMINALES.csv').open() as f:
        summary = list(csv.DictReader(f))
    with (UNIT/'Registros/RING5_REFERENCIAS.sha256').open('w') as hashes, \
         (UNIT/'Registros/RING5_REFERENCIA_D_S.csv').open('w',newline='') as out:
        w = csv.writer(out)
        w.writerow(['fase','caso','MOS','modelo','t_ns','VDS_V','VGS_V','VBS_V',
                    'VGD_V_si_D_es_fuente_del_canal','VBD_V_si_D_es_fuente_del_canal'])
        inputs = [ORIGEN/'RING5_TENSIONES_TERMINALES.csv', ORIGEN/'RING5/mapa_terminales.csv',
                  ORIGEN/'INFORME_TENSIONES_RING5.md', ORIGEN/'RING5/COTEJO_CSV_RAW.csv']
        for phase in ('pre','post'):
            for case in ('C_pos','VDD_1p85'):
                p = ORIGEN/f'RING5/{phase}/{case}/trap_0.5ps/nodos_terminales.csv'
                inputs.append(p)
                cases = [r for r in summary if (r['fase'],r['caso'],r['metodo_paso'],r['ventana'],r['magnitud'])
                         == (phase,case,'trap_0.5ps','total','VDS')]
                extremes = (min(cases,key=lambda r: float(r['min_V']) if '__nfet' in r['modelo'] else 100),
                            max(cases,key=lambda r: float(r['max_V']) if '__pfet' in r['modelo'] else -100))
                times = [float(r[k]) for r,k in zip(extremes,('t_min_ns','t_max_ns'))]
                closest = [None, None]
                with p.open() as f:
                    for row in csv.DictReader(f):
                        t = float(row['tiempo_ns'])
                        for i,target in enumerate(times):
                            if abs(t-target) < 1e-8:
                                closest[i] = row
                        if all(closest):
                            break
                for r,row in zip(extremes,closest):
                    assert row is not None, (phase,case,times)
                    name=r['mos_esquematico']
                    nodes = [mos[name][f'{phase}_{term}'] for term in 'DGSB']
                    d,g,s,b = [0.0 if k=='0' else float(row[f'v({k})']) for k in nodes]
                    w.writerow([phase,case,name,r['modelo'],row['tiempo_ns'],
                                *[f'{v:.9f}' for v in (d-s,g-s,b-s,g-d,b-d)]])
        for p in inputs:
            hashes.write(f'{sha256(p.read_bytes()).hexdigest()}  {p}\n')


if __name__ == '__main__':
    main()
