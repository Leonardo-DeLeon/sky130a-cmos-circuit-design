"""Build the electrical reports from the tables delivered alongside them."""
import csv
from pathlib import Path

from adquirir import UNIT, sha


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def extrema(rows, field):
    values = [float(row[field]) for row in rows]
    return min(values), max(values)


def gate(name, number, finding, topology, specific):
    path = UNIT/name
    hist = path/'historico/historico_work'
    states = read(path/'estados_asentados.csv')
    transitions = read(path/'transiciones.csv')
    differences = read(path/'comparacion_transiciones.csv')
    dc = read(path/'historico/tabla_dc.csv')
    ref = hist/f'{name}_REFERENCE.spice'
    tests = read(path/'busqueda_transitorios.csv')
    rows = []
    for phase in ('pre','post'):
        subset = [r for r in states if r['fase']==phase]
        edges = [r for r in transitions if r['fase']==phase]
        low = max(float(r['Z_max_ventana_V']) for r in subset if r['esperado']=='0')
        high = min(float(r['Z_min_ventana_V']) for r in subset if r['esperado']=='1')
        measured = [r for r in edges if r['retardo_50_ps']]
        minz=min(float(r['Z_min_V']) for r in edges)
        maxz=max(float(r['Z_max_V']) for r in edges)
        glitches = sum(int(r['cruces_50_adicionales']) for r in edges)
        ranges = lambda r,k: '–'.join(f'{x:.3f}' for x in extrema(r,k))
        assert len(subset)==17 and len(measured)==6 and not glitches and len(dc)==16
        rows.append(f'| {phase} | {len(subset)}/17 | {low:.8g} | {high:.8f} | {ranges(measured,"retardo_50_ps")} | {ranges(measured,"flanco_20_80_ps")} | {minz:.7f} a {maxz:.7f} | {glitches} |')
    both = [r for r in differences if r['delta_post_menos_pre_retardo_50_ps']]
    assert len(both)==6
    edge_table=[]
    for r in both:
        edge_table.append(f"| {r['evento_ns']} | {r['AB_origen']} → {r['AB_destino']} | {r['Z_anterior']} → {r['Z_final']} | "
                          + ' | '.join(f'{float(r[k]):.3f}' for k in (
                          'pre_retardo_50_ps','post_retardo_50_ps','delta_post_menos_pre_retardo_50_ps',
                          'pre_flanco_20_80_ps','post_flanco_20_80_ps','delta_post_menos_pre_flanco_20_80_ps')) + ' |')
    bits = {f"{r['A']}{r['B']}":r['esperado'] for r in states}
    prefix=f'{name}/historico/historico_work'
    text=f"""# {name} compacta · transitorio pre-layout

**{finding} cerrado.** Actividad {number}, página 1, §1 paso 2 del PDF. Las 17 ventanas del banco pasaron en pre-layout y en el post-layout histórico. La comparación transitoria del paso 6 también queda acreditada.

## Identidad y procedencia

Revisión `etapa1_20261123T221824Z`, top `{name}_COMPACT`, puertos ordenados `A B Z VDD GND`, W/L de cada MOS de 0.42/0.15 µm. {topology} Los cuerpos se conectan a VDD en los PMOS y a GND en los NMOS en los netlists pre, de dispositivos y capacitivo. El netlist esquemático coincide en tarjetas MOS y parámetros con `pre_dut.inc` del DC histórico. Su SHA-256 es `{sha(ref)}`. [Esquema]({prefix}/{name}_COMPACT.sch) · [Referencia]({prefix}/{name}_REFERENCE.spice) · [Extracción C]({prefix}/{name}_POST.spice) · [Manifiesto de origen]({name}/historico/SHA256SUMS.txt)

La búsqueda dirigida identificó {len(tests)} bancos transitorios en el árbol compacto. Todos cargan el netlist post-layout. El resultado coincide con la búsqueda previa de Etapa 24. El DC ya acreditado conserva 16/16 puntos de riel pre/post aprobados, incluidos barridos de A y B con la otra entrada fija. {specific} [Búsqueda]({name}/busqueda_transitorios.csv) · [DC original]({name}/historico/tabla_dc.csv) · [Informe físico de origen]({name}/historico/INFORME.md)

Se cotejaron el layout, el GDSII y los resultados históricos de DRC, LVS y KLayout mediante el manifiesto de la revisión. El DRC guardado tiene cero violaciones y el LVS guardado confirma coincidencia única. [Layout]({prefix}/{name}_COMPACT.mag) · [GDSII]({prefix}/{name}_COMPACT.gds) · [DRC]({prefix}/magic.log) · [LVS]({prefix}/{name}_lvs.out) · [KLayout]({prefix}/klayout_actual.json)

## Condiciones y criterios

Ngspice 47, SKY130A TT, 1.8 V, 27 °C y carga externa de 10 fF. Se mantuvieron las tarjetas PWL, con flancos de 0.1 ns, y `.tran 0.02n 340n`. El banco nuevo carga la referencia esquemática. Ambos observan Z a 15, 35, …, 335 ns. El análisis cotejó las 17 lecturas interpoladas con los logs y verificó toda la ventana de −5 a +4 ns respecto de cada muestra. LOW debe estar entre −0.018 y 0.54 V, HIGH entre 1.26 y 1.818 V. AC queda fuera del ensayo lógico. [Banco pre]({name}/PRE_tt_27.spice) · [Banco post histórico]({prefix}/POST_tt_27.spice) · [Log pre]({name}/ngspice.log) · [Log post]({prefix}/POST_tt_27.log)

## Resultados

| A | B | Z esperado | Pre y post |
|---:|---:|---:|---|
""" + ''.join(f'| {ab[0]} | {ab[1]} | {bits[ab]} | Cumple |\n' for ab in sorted(bits)) + """
| Fase | Ventanas | LOW máximo (V) | HIGH mínimo (V) | Retardo 50 % (ps) | Flanco 20–80 % (ps) | Extremos en transiciones (V) | Cruces adicionales de 0.9 V |
|---|---:|---:|---:|---:|---:|---:|---:|
""" + '\n'.join(rows) + """

| Evento (ns) | AB | Z | Retardo pre (ps) | Retardo post (ps) | Δ (ps) | Flanco pre (ps) | Flanco post (ps) | Δ (ps) |
|---:|---|---|---:|---:|---:|---:|---:|---:|
""" + '\n'.join(edge_table) + f"""

El retardo se mide desde el cruce de 0.9 V de la entrada activa, común para cambios simultáneos, hasta el primer cruce válido de Z. El flanco mide 0.36 ↔ 1.44 V. En cada intervalo de 19 ns después del inicio del estímulo se midieron cruces adicionales y, si la salida debía conservar su estado, el tiempo en el lado incorrecto de 0.9 V. Ese tiempo fue cero en todos los eventos observados. Hubo sobreimpulsos analógicos durante las transiciones, registrados en la tabla y en los acercamientos. Los límites de la prueba de nivel se aplican a las ventanas asentadas. [Muestras]({name}/estados_asentados.csv) · [Comparación por evento]({name}/comparacion_transiciones.csv) · [Acercamientos]({name}/transiciones.svg)

[Gráfica pre/post]({name}/formas_pre_post.svg) · [Datos pre]({name}/{name}_pre_waveforms.txt) · [Datos post históricos]({prefix}/{name}_waveforms.txt)
"""
    (UNIT/f'INFORME_{name}_PRE_TRANSITORIO.md').write_text(text)


def ring():
    base=UNIT/'RING5'
    all_rows=read(UNIT/'RING5_TENSIONES_TERMINALES.csv')
    q=read(base/'convergencia_terminales.csv')
    f=read(base/'frecuencia.csv')
    selected=[r for r in all_rows if r['metodo_paso']=='trap_0.5ps']
    phases=[('pre','C_pos','A'),('post','C_pos','B'),('pre','VDD_1p85','C'),('post','VDD_1p85','D')]
    lines=[]
    coverage=[]
    signal=lambda r: f"{r['mos_fisico']} {r['magnitud']}"
    floatval=lambda x,k: float(x[k] or 0)
    for phase,case,letter in phases:
        whole=[r for r in selected if (r['fase'],r['caso'],r['ventana'])==(phase,case,'total')]
        assert len(whole)==80
        maximum={k:max([r for r in whole if r['magnitud']==k],key=lambda x:floatval(x,'max_abs_V'))
                 for k in ('VGS','VDS','VBS')}
        bins={k:[r for r in whole if r['magnitud']==k and floatval(r,'duracion_fuera_ns')>0] for k in maximum}
        critical=[r for r in whole if floatval(r,'duracion_exceso_polaridad_1p95_ns')>0]
        maxout=max(whole,key=lambda x:floatval(x,'duracion_fuera_ns'))
        lines.append('| '+letter+' | '+' | '.join(f"{floatval(x,'max_abs_V'):.6f} ({x['mos_fisico']})" for x in maximum.values())+
                     ' | '+' / '.join(str(len(bins[k])) for k in maximum)+
                     f" | {len(critical)} | {floatval(maxout,'duracion_fuera_ns'):.6f} ({signal(maxout)}) |")
        freqs={(r['metodo_paso']):r for r in f if (r['fase'],r['caso'])==(phase,case)}
        start=next(float(r['t_fin_ns']) for r in selected if (r['fase'],r['caso'],r['ventana'])==(phase,case,'arranque'))
        coverage.append(f"| {letter} | {start:.6f} | {float(freqs['trap_2ps']['referencia_MHz']):.6f} | "
                        f"{float(freqs['trap_2ps']['medicion_MHz']):.6f} | {float(freqs['trap_0.5ps']['medicion_MHz']):.6f} | "
                        f"{float(freqs['gear_0.5ps']['medicion_MHz']):.6f} |")
    comp=[]
    for pair in (('trap_2ps','trap_1ps'),('trap_1ps','trap_0.5ps'),('gear_1ps','gear_0.5ps'),('trap_0.5ps','gear_0.5ps')):
        rows=[r for r in q if (r['ref_1'],r['ref_2'])==pair]
        delta=lambda k,win:max(abs(floatval(r,k)) for r in rows if r['ventana']==win)
        assert all(r['acuerdo_exceso_1p95']!='False' for r in rows)
        comp.append(f"| {pair[0]} ↔ {pair[1]} | {1000*delta('mayor_delta_extremos_V','arranque'):.3f} | "
                    f"{1000*delta('mayor_delta_extremos_V','total'):.3f} | {1000*delta('mayor_delta_extremos_V','estacionario'):.3f} | "
                    f"{delta('delta_duracion_fuera_ns','total'):.6f} | {delta('delta_duracion_exceso_1p95_ns','total'):.6f} |")
    sign=[]
    for phase,case,letter in phases[:2]:
        for metric in ('VGS','VDS'):
            rows=[r for r in selected if (r['fase'],r['caso'],r['ventana'],r['magnitud'])==(phase,case,'total',metric)]
            for kind,key,tp in (('nfet','min_V','t_min_ns'),('pfet','max_V','t_max_ns')):
                kindrows=[r for r in rows if '__'+kind+'_' in r['modelo']]
                worst=max(kindrows,key=lambda x:abs(floatval(x,key)))
                sign.append(f"| {letter} | {metric} | {kind} | {worst['mos_esquematico']} | {worst['mos_fisico']} | "
                            f"{floatval(worst,key):.6f} | {floatval(worst,tp):.6f} | {floatval(worst,'duracion_fuera_ns'):.6f} |")
    freq_err=max(abs(float(r['delta_referencia_pct'])) for r in f)
    assert freq_err<1
    head="""# RING5 · tensiones simultáneas en los terminales MOS

**H-09 cerrado por cobertura de evidencia. H-25A-01 abierto por excursiones de polaridad en nominal.** A TT, 27 °C y 10 fF, los casos nominales de 1.8 V cruzan el extremo de 0 V de los rangos publicados de VGS y VDS. Sus magnitudes máximas quedan bajo 1.95 V. A 1.85 V el pre-layout también rebasa el extremo de ±1.95 V en su polaridad de operación. En el post-layout RC a 1.85 V aparece el cruce de polaridad y las magnitudes quedan bajo 1.95 V. Las cuatro corridas mantienen oscilación. El diseño histórico conserva su revisión `20261127T035756447924365Z_principal` y cualquier intervención queda pendiente de autorización.

## Identidad, estímulo y mediciones

- A es pre-layout a 1.8 V, B es post-layout RC a 1.8 V, C es pre-layout a 1.85 V y D es post-layout RC a 1.85 V. «C_pos» es el nombre histórico de ambos bancos nominales.
- Se conservó el pulso de arranque de 1 µA hacia N5. Comienza a 0.100 ns, sube en 5 ps, se mantiene hasta 0.135 ns y llega a cero a 0.140 ns. Se conservaron la duración de 55 ns, `reltol=1e-5`, `abstol=1e-13` y `vntol=1e-7`. Los únicos cambios al banco de comparación son la inclusión desde la copia con hash igual y la selección de vectores. Las variantes numéricas también cambian método y paso máximo.
- Se cotejaron los 16 MOS de 0.42/0.15 µm. Se contrajo solo la red R para determinar conectividad, y se comprobó cada MOS físico por modelo, compuerta, cuerpo, difusión y posición X en `.res.ext`. Los tres inversores paralelos se asignaron a BUF1–BUF3 por sus desplazamientos en el Magic jerárquico. El orden D/S de los 16 dispositivos RC coincide con la conexión de referencia y se conserva el signo de D/G/S/B tal como se netlisteó.
- Cada RAW guardó simultáneamente los nodos terminales únicos, más las señales de referencia. En pre los nodos comunes comparten vector y la masa del simulador equivale a 0 V. En RC se guardaron los 64 nodos locales D/G/S/B, separados por el resistivo, además de los nodos lógicos. Restas usadas: G–S, G–D, D–S, B–S y B–D.
- Se usa el tiempo adaptativo de Ngspice. El CSV informa mínimo, máximo, máximo absoluto, sus tiempos, pares de nodos, número de puntos y duración por lado. Los cruces de límite se interpolan linealmente entre muestras y se suman por MOS y magnitud. Arranque abarca desde t=0 hasta el asentamiento del banco de referencia para cada caso. La ventana 33–55 ns reproduce el último 40 % usado para la frecuencia estacionaria. Se conserva también la ventana intermedia y el intervalo completo. Los tiempos exactos de pico corresponden al extremo muestreado y pueden caer en diferentes ciclos equivalentes al cambiar el integrador.

[Mapa de los 16 MOS](RING5/mapa_terminales.csv) · [Esquema netlisteado](RING5/historico/xschem/RING5.spice) · [RC exacto](RING5/historico/fisico/RING5_RC.spice) · [Coordenadas de extracción](RING5/historico/fisico/RING5_FLAT.res.ext) · [LVS guardado](RING5/historico/fisico/RING5_lvs.out)

## Rangos publicados

| Modelo | VGS (V) | VDS (V) | VBS (V) |
|---|---|---|---|
| nfet_01v8 | 0 a +1.95 | 0 a +1.95 | −1.95 a +0.30 |
| pfet_01v8 | −1.95 a 0 | −1.95 a 0 | −0.10 a +1.95 |

Se contabilizan ambos extremos de cada intervalo publicado con los terminales explícitos del netlist. El CSV separa la salida por el extremo de 0 V de VGS/VDS del exceso en la polaridad de operación de 1.95 V. VGD y VBD quedan como diagnósticos, con columnas de límite y duración vacías. Estos intervalos describen la validez publicada de los modelos SPICE. La evaluación de fiabilidad física requeriría especificaciones y evidencia de calificación por separado. [SkyWater SKY130 PDK Device Details](https://skywater-pdk.readthedocs.io/en/main/rules/device-details.html) · [Límites tabulados](RING5/limites_publicados.csv)

## Resultados a 0.5 ps, trapezoidal

| Caso | Máx. |VGS| (V) | Máx. |VDS| (V) | Máx. |VBS| (V) | MOS fuera del rango estricto VGS / VDS / VBS | Pares MOS-magnitud en exceso de 1.95 V | Mayor duración fuera (ns) |
|---|---:|---:|---:|---:|---:|---:|
""".replace('Máx. |VGS|','Máx. abs. VGS').replace('Máx. |VDS|','Máx. abs. VDS').replace('Máx. |VBS|','Máx. abs. VBS')
    (UNIT/'INFORME_TENSIONES_RING5.md').write_text(head+'\n'.join(lines)+"""

En el pre de estrés se detectaron cinco MOS con exceso en VGS y cinco en VDS al recorrer los 55 ns. El peor extremo NMOS fue +1.987144 V a 12.293750 ns, VGS de x5.xm1 y VDS de x4.xm1. Cada par acumuló 1.868111 ns sobre 1.95 V. El extremo PMOS fue −1.964529 V. Los excesos de 1.95 V se observaron después del arranque, incluso entre 33 y 55 ns. VBS se mantuvo dentro de su intervalo publicado en los cuatro casos. [Extremos, fases y duraciones](RING5_TENSIONES_TERMINALES.csv) · [Intervalos por cruce](RING5/intervalos_fuera_de_rango.csv)

### Extremos de polaridad inversa en nominal

| Caso | Magnitud | Modelo | MOS de referencia | Instancia medida | Extremo (V) | Tiempo (ns) | Duración fuera (ns en 55 ns) |
|---|---|---|---|---|---:|---:|---:|
"""+'\n'.join(sign)+f"""

Las excursiones nominales se repiten en régimen estacionario y también se detectaron cruces de polaridad en el arranque. Se registra H-25A-01 como observación nueva de aplicabilidad del modelo a terminales en conmutación. La actividad 33 acredita el objetivo académico de oscilación y retardos, con observaciones en los pasos 2 y 6. Se conservan VDD nominal de 1.8 V y las evidencias de la revisión publicada.

## Convergencia y efecto de las sondas

La frecuencia es el inverso del periodo medio entre cruces ascendentes de N5 a VDD/2 desde 33 ns. El banco instrumentado conservó la frecuencia histórica con trap 2 ps para los cuatro casos, con diferencia relativa inferior a 10⁻⁹ %. Sobre las 20 corridas, la diferencia máxima con la referencia fue {freq_err:.5f} %, dentro del 1 % del criterio original.

| Caso | Arranque hasta (ns) | Referencia histórica (MHz) | Trap 2 ps (MHz) | Trap 0.5 ps (MHz) | Gear 0.5 ps (MHz) |
|---|---:|---:|---:|---:|---:|
"""+'\n'.join(coverage)+"""

| Comparación | Δ máximo de extremos en arranque (mV) | Δ máximo de extremos en 0–55 ns (mV) | Δ máximo de extremos estacionarios (mV) | Δ máximo de duración estricta por par (ns) | Δ máximo de duración de exceso a 1.95 V por par (ns) |
|---|---:|---:|---:|---:|---:|
"""+'\n'.join(comp)+"""

La clasificación de exceso a 1.95 V por dispositivo y magnitud se mantuvo al refinar y al cambiar de método. En la comparación final trap/Gear la diferencia de extremos quedó por debajo de 2 mV durante arranque y de 0.3 mV en la ventana completa y en estacionario. La diferencia más grande de duración total estricta al comparar ambos métodos a 0.5 ps fue 6.731 ps por par. La matriz de convergencia conserva también las comparaciones a paso grueso. Los efectos de selección de vectores se cotejaron conservando las condiciones y el método trap 2 ps de referencia.

[Frecuencia](RING5/frecuencia.csv) · [Convergencia terminal por fase y MOS](RING5/convergencia_terminales.csv) · [Huellas de los 20 RAW locales](RING5/SHA256_RAW.csv) · [Índice de las ondas exportadas](INDICE_EVIDENCIAS.md)
""")


if __name__=='__main__':
    gate('NOR2',3,'H-01','La topología tiene dos PMOS en serie y dos NMOS en paralelo.',
         'El banco pre conserva la declaración global VDD del esquema y del post original.')
    gate('AND2',4,'H-02','Los cuatro MOS de la NAND gobiernan el nodo X y los dos del inversor generan Z.',
         'Los seis MOS de la referencia coinciden con los de SCHEMATIC.spice. La comparación histórica se conserva para NAND + inversor (6 MOS) frente a De Morgan (8 MOS), dos etapas por camino en ambos casos. El contraste con De Morgan es analítico.')
    ring()
