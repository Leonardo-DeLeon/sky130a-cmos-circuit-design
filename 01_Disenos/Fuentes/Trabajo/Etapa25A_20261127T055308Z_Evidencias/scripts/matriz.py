"""Update only the Etapa 24 criteria touched by the approved findings."""
import csv
from collections import Counter

from adquirir import AUDIT, UNIT

M = 'Espejo/Espejo_Corriente_NMOS_1a1_historico/'
R = 'RING5/'
OK = 'CUMPLE'
OBS = 'CUMPLE CON OBSERVACIONES'
SOURCE = AUDIT/'MATRIZ_CUMPLIMIENTO_27_ACTIVIDADES.csv'


def main():
    update={}
    for number,name,finding in (('3','NOR2','H-01'),('4','AND2','H-02')):
        report=f'INFORME_{name}_PRE_TRANSITORIO.md'
        for n in ('2','6'):
            paths=[report,f'{name}/estados_asentados.csv']
            if n=='2':
                paths.extend((f'{name}/PRE_tt_27.spice',f'{name}/ngspice.log',f'{name}/historico/tabla_dc.csv'))
            else:
                paths.extend((f'{name}/comparacion_transiciones.csv',f'{name}/formas_pre_post.svg',
                              f'{name}/historico/historico_work/POST_tt_27.spice'))
            update[number,n]=(finding,OK,'17/17 ventanas por modelo y cuatro combinaciones verificadas. Seis eventos con medidas pre/post y cero cruces lógicos adicionales.',
                              'TT, 1.8 V, 27 °C, 10 fF. Comparación con post-layout capacitivo histórico.',paths)
    mirror=[
        (OK,'Esquema y banco Xschem 1:1, dos NMOS de 4/2 µm y puertos IREF ID2 GND.','',
         ['espejo_corriente.sch','tb_espejo_corriente.sch','espejo_corriente.spice']),
        (OK,'OP, DC y transitorio pre recuperados con los logs históricos.','TT 27 °C, VDD 1.8 V y banco de polarización.',
         ['simulaciones/pre_20u.spice','logs/pre_20u.log','resultados/pre_20u_dc.txt','resultados/pre_20u_tran.txt']),
        (OK,'Layout Magic de espejo 1:1 cotejado con las huellas históricas.','',
         ['espejo_corriente.mag','espejo_corriente.ext']),
        (OK,'DRC completo con cero infracciones en Magic y en GDS reimportado.','',
         ['logs/magic.log','logs/gds_drc.log','scripts/verificar.tcl']),
        (OBS,'Extracciones de dispositivos y capacitiva cotejadas con el manifiesto histórico.','Alcance C concentrada. El paso 5 del PDF admite esta extracción.',
         ['espejo_corriente_extraido.spice','espejo_corriente_post.spice','scripts/verificar.tcl']),
        (OK,'Post-layout 1:1 recuperado. Δ DC máximo 0.102400 nA y asentamiento 2.530 → 2.570 ns.','Salida fijada en 0.9 V y escalón 10 → 20 µA.',
         ['simulaciones/post_20u.spice','logs/post_20u.log','resultados/metricas.json','resultados/post_20u_tran.txt']),
        (OK,'LVS de Netgen con coincidencia única, incluido el GDSII reimportado.','',
         ['logs/lvs.out','logs/netgen.log','logs/gds_lvs.out']),
        (OK,'GDSII idéntico y verificado en KLayout, top espejo_corriente y dos canales de 4 × 2 µm.','',
         ['espejo_corriente.gds','resultados/klayout.json']),
        (OK,'Polarización 1:1 acreditada. IOUT 20.05502 µA post para IREF de 20 µA. Matriz de nueve criterios completa.',
         'TT, 27 °C, 1.8 V y VOUT 0.9 V. Las variantes 1:2 tienen evidencias didácticas propias.',
         ['resultados/op.csv','resultados/metricas.json','INFORME.md']),
    ]
    for step,(state,evidence,note,paths) in enumerate(mirror,1):
        local_paths=['MATRIZ_ESPEJO_CORRIENTE.md']+[M+p for p in paths]
        if step==8:
            local_paths.append('Espejo/KLAYOUT_GDS_VERIFICACION.json')
        update['30',str(step)]=('H-03 | H-15',state,evidence,note,local_paths)
    update['33','2']=('H-09 | H-25A-01',OBS,'Adquisición simultánea de terminales de los 16 MOS de la revisión pre. Los casos nominal y estrés conservan la oscilación.',
                      'A 1.8 V hay excursiones de polaridad. A 1.85 V hay además excesos del extremo de 1.95 V de VGS y VDS en pre.',
                      ['INFORME_TENSIONES_RING5.md','RING5_TENSIONES_TERMINALES.csv',R+'frecuencia.csv'])
    update['33','6']=('H-09 | H-25A-01',OBS,'Terminales locales D/G/S/B de 16 MOS medidos en RC y resultados convergentes. Oscilación conservada.',
                      'Con 10 fF, 1.8 V y 1.85 V hay excursiones de polaridad de VGS/VDS. Las magnitudes quedan bajo 1.95 V en RC. En la Etapa 24 se observó pérdida de umbrales 10–90 % de OUT a 50/100 fF.',
                      ['INFORME_TENSIONES_RING5.md','RING5_TENSIONES_TERMINALES.csv',R+'mapa_terminales.csv',R+'convergencia_terminales.csv'])

    with SOURCE.open() as source:
        reader=csv.DictReader(source)
        rows=list(reader)
        original=list(reader.fieldnames)
    assert len(rows)==243
    changed=set()
    for row in rows:
        key=(row['actividad'],row['criterio'])
        if key not in update:
            continue
        finding,state,evidence,note,paths=update[key]
        assert all((UNIT/path).is_file() for path in paths)
        row['clasificacion_etapa24']=row['clasificacion']
        row['clasificacion']=state
        row['hallazgo_etapa25a']=finding
        row['evidencia_etapa25a']=evidence
        row['observaciones_etapa25a']=note
        row['ruta_evidencia_etapa25a']=' | '.join(paths)
        if key[0]=='30':
            row['revision_canonica_etapa25a']='1:1 · Work 2026-11-23 recuperado'
        changed.add(key)
    assert changed==update.keys()
    counts=Counter(row['clasificacion'] for row in rows)
    assert counts=={OK:201,OBS:42},counts
    with (UNIT/'MATRIZ_CUMPLIMIENTO_ACTUALIZADA.csv').open('w',newline='') as destination:
        columns=original+['clasificacion_etapa24','hallazgo_etapa25a','evidencia_etapa25a','observaciones_etapa25a',
                          'ruta_evidencia_etapa25a','revision_canonica_etapa25a']
        writer=csv.DictWriter(destination,fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)
    print(dict(counts))


if __name__=='__main__':
    main()
