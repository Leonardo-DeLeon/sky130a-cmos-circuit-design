from pathlib import Path
import json, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parent
data=json.loads((R/'resultados/op.json').read_text()); by={r['name']:r for r in data}
o=by['pre_20u'];post=by['post_20u']
def read(name,kind='dc'): return np.loadtxt(R/f'resultados/{name}_{kind}.txt',skiprows=1)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.alpha':.22,'figure.facecolor':'#ffffff'})
def save(fig,name):
    fig.tight_layout();fig.savefig(R/f'resultados/{name}.png',dpi=180);fig.savefig(R/f'resultados/{name}.svg');plt.close(fig)
a=read('pre_20u');b=read('post_20u');err=100*(a[:,2]/20e-6-1)
good=np.where(abs(err)<=5)[0]; good1=np.where(abs(err)<=1)[0]
fig,axs=plt.subplots(2,1,figsize=(9,7),sharex=True)
axs[0].plot(a[:,0],a[:,2]*1e6,label='Esquemático',lw=2.2)
axs[0].plot(b[:,0],b[:,2]*1e6,'--',label='Post-layout',lw=1.5)
axs[0].axhline(20,color='#777777',ls=':',label='IREF = 20 µA')
axs[0].axvline(o['m1_vgs']-o['m1_vth'],color='#c27612',ls=':',label='VGS − VTH (OP)')
axs[0].set(ylabel='ID2 (µA)',title='Espejo NMOS 1:1 · SKY130A TT · 27 °C · W/L = 4/2 µm')
axs[0].legend(loc='lower right',fontsize=9)
axs[1].plot(a[:,0],err,color='#9a3b38');axs[1].axhspan(-5,5,color='#229b78',alpha=.12)
axs[1].set(xlabel='Voltaje de salida VOUT (V)',ylabel='Error respecto a IREF (%)',ylim=(-12,6),xlim=(0,1.8))
axs[1].annotate(f'Error ≤ ±5 % desde {a[good[0],0]:.3f} V',xy=(.6,-7),fontsize=11)
save(fig,'barrido_dc')
fig,ax=plt.subplots(figsize=(9,5))
for i in [5,10,20,40,80]:
    v=read(f'pre_{i}u');ax.plot(v[:,0],v[:,2]*1e6,label=f'IREF = {i} µA')
ax.set(xlabel='VOUT (V)',ylabel='ID2 (µA)',title='Barrido de salida para cinco corrientes de referencia',xlim=(0,1.8));ax.legend();save(fig,'corrientes_referencia')
fig,ax=plt.subplots(figsize=(9,5))
for name,label in [('pre_20u','1:1 · M2 = 4 µm, nf=1'),('ratio_1a2','1:2 · M2 = 8 µm, nf=1'),('ratio_1a2_dedos','1:2 · M2 = 8 µm, nf=2')]:
    v=read(name);ax.plot(v[:,0],v[:,2]*1e6,label=label)
ax.axhline(40,ls=':',color='#777777',label='Ideal 1:2: 40 µA');ax.set(xlabel='VOUT (V)',ylabel='ID2 (µA)',title='Relación geométrica y dependencia del modelo con la anchura',xlim=(0,1.8));ax.legend();save(fig,'relacion_1a2')
fig,axs=plt.subplots(2,1,figsize=(9,7),sharex=True)
for name,label in [('pre_20u','Esquemático'),('post_20u','Post-layout')]:
    v=read(name,'tran');axs[0].plot(v[:,0]*1e9,v[:,1],label=label);axs[1].plot(v[:,0]*1e9,v[:,2]*1e6,label=label)
axs[0].set(ylabel='VGS externo (V)',title='Escalón de IREF: 10 → 20 µA en 0.1 ns · VOUT = 0.9 V');axs[0].legend()
axs[1].set(xlabel='Tiempo (ns)',ylabel='Corriente de salida (µA)',xlim=(9.5,20));save(fig,'post_layout_transitorio')
def table(headers,rows): return '\n'.join(['| '+' | '.join(headers)+' |','|'+'|'.join(['---']*len(headers))+'|']+['| '+' | '.join(map(str,r))+' |' for r in rows])+'\n'
def settle(name):
    v=read(name,'tran');target=v[-1,2]; bad=np.where((v[:,0]>=10.1e-9)&(abs(v[:,2]/target-1)>.01))[0]
    return float((v[bad[-1]+1,0]-10.1e-9)*1e9) if len(bad) else 0.
metrics={'dc_error5_min_V':float(a[good[0],0]),'dc_error1_range_V':[float(a[good1[0],0]),float(a[good1[-1],0])],
         'post_dc_max_difference_A':float(max(abs(a[:,2]-b[:,2]))),
         'settling_1pct_after_edge_ns':{n:settle(n) for n in ['pre_20u','post_20u']},
         'rout_ohm':1/o['m2_gds'],'lambda_effective_per_V':o['m2_gds']/o['m2_id']}
(R/'resultados/metricas.json').write_text(json.dumps(metrics,indent=2))
report=r'''# Diseño y verificación de un espejo de corriente NMOS — SKY130A

Fecha: 10 de noviembre de 2026. Proyecto independiente `Espejo_Corriente_NMOS`.

## 1. Resultado y alcance

Se crearon esquemáticos editables con símbolos oficiales SKY130A, layout editable de Magic y GDSII. Se ejecutaron Ngspice, DRC completo de Magic y LVS de Netgen. También se abrió el GDS con KLayout y se reimportó en Magic para repetir DRC y LVS. Los proyectos digitales y `sources/` no fueron modificados.

No se recibieron imágenes del profesor y `sources/` estaba vacío; la referencia es la topología textual solicitada. El layout entregado corresponde al espejo **1:1**. Las variantes **1:2** son pruebas eléctricas con esquemáticos y bancos propios; no se entrega un segundo layout 1:2.

## 2. Entorno identificado

| Elemento | Instalación o configuración utilizada |
|---|---|
| Ubuntu | WSL2, usuario `leonardo` |
| Xschem | `/usr/local/bin/xschem`, 3.4.8RC |
| Ngspice | `/usr/local/bin/ngspice`, 47 |
| Magic | `/usr/local/bin/magic`, 8.3.681 |
| Netgen | `/usr/local/bin/netgen`, 1.5.323 |
| KLayout | Windows, `@WINDOWS_HISTORICO@/AppData/Roaming/KLayout/klayout_app.exe`, 0.30.12 |
| PDK | `/usr/local/share/pdk/sky130A` |
| Modelos | `libs.tech/ngspice/sky130.lib.spice`, TT nominal |
| Símbolos | `libs.tech/xschem/sky130_fd_pr/nfet_01v8.sym` |
| Magic | `libs.tech/magic/sky130A.magicrc` y `sky130A.tech` |
| LVS | `libs.tech/netgen/sky130A_setup.tcl` |
| KLayout | Copias de `sky130A.lyt` y `sky130A.lyp` del PDK en `tecnologia/` |

El inventario completo, revisiones del PDK, bibliotecas y hashes de configuración están en `resultados/entorno.json`. Están disponibles `sky130_fd_pr`, `sky130_fd_io` y las bibliotecas estándar hd, hdll, hs, hvl, lp, ls y ms, entre otras. El espejo usa únicamente los dispositivos primitivos, sin celdas digitales.

La configuración local de Ngspice activa `ngbehavior=hsa` y `no_auto_gnd`. Esta última conserva GND como puerto explícito del subcircuito; el banco conecta ese puerto al nodo 0. No se cambió la configuración personal de las herramientas.

## 3. Funcionamiento y dimensionamiento

Un espejo copia una corriente de referencia en otra rama. Este circuito es un **sumidero de corriente**: la carga debe suministrar corriente al drenador de M2. No genera por sí solo 1.8 V en la salida.

M1 tiene drenador y compuerta unidos. La fuente ideal IREF inyecta corriente desde VDD hacia ese nodo; su voltaje aumenta hasta que M1 conduce la corriente impuesta. Así se establece VGS. La conexión común lleva ese mismo voltaje a la compuerta de M2. Como las fuentes y cuerpos están a GND, ambos tienen el mismo VGS externo y VSB = 0.

Se eligieron **W1 = W2 = 4 µm, L1 = L2 = 2 µm, nf = 1**, con IREF = 20 µA y VDD = 1.8 V. La longitud superior al mínimo favorece una menor conductancia de salida; el área de canal relativamente grande también favorece el matching. Esto es una elección de diseño, no una caracterización estadística de desajuste. Las simulaciones siguientes validan el punto elegido. Nunca se aplican 5 V a estos dispositivos de 1.8 V.

En la aproximación de canal largo y saturación:

\[
I_D \simeq \frac{1}{2}\mu_n C_{ox}\frac{W}{L}(V_{GS}-V_{TH})^2(1+\lambda V_{DS}).
\]

Si movilidad, umbral y VGS son iguales:

\[
\frac{I_{D2}}{I_{REF}}\simeq
\frac{W_2/L_2}{W_1/L_1}
\frac{1+\lambda_2 V_{DS2}}{1+\lambda_1 V_{DS1}}.
\]

Al ignorar la modulación de canal, la relación queda 1:1. Para M1, VDS1 = VGS1: si conduce y VTH es positivo, se satisface VDS1 ≥ VGS1 − VTH. M2 necesita suficiente voltaje de salida: VOUT ≥ VGS − VTH en la aproximación cuadrática. En el modelo BSIM se comprueba además VDS ≥ VDSAT. Cumplir saturación no equivale a cumplir un error de corriente arbitrariamente pequeño.

## 4. Punto de operación nominal

Condiciones: TT, 27 °C, VOUT = 0.9 V. Las magnitudes internas del modelo pueden diferir unos µV de las tensiones en terminales por sus resistencias internas.

'''
report+=table(['Magnitud','M1','M2'],[[p,f"{o['m1_'+p]:.7g}",f"{o['m2_'+p]:.7g}"] for p in ['vgs','vds','vth','vdsat','id','gm','gds']])
report+=f'''
Voltajes en V, corrientes en A y conductancias en S. VGS externo = **{o['vg']:.7f} V**. ID2 = **{o['io']*1e6:.5f} µA**; error respecto a 20 µA = **{o['error_pct']:+.5f} %**.

Para M1, el margen VDS − (VGS − VTH) es **{o['m1_margin_square_V']:.6f} V**; para M2 es **{o['m2_margin_square_V']:.6f} V**. Los márgenes respecto a VDSAT son **{o['m1_margin_bsim_V']:.6f} V** y **{o['m2_margin_bsim_V']:.6f} V**. Ambos transistores están en saturación en este punto.

## 5. Barridos y reproducción de corriente

Se barrió VOUT de 0 a 1.8 V en pasos de 5 mV. A 0 V la corriente de M2 es prácticamente cero; no puede copiar IREF sin margen de salida. A 0.1 V conduce {a[20,2]*1e6:.3f} µA, a 0.3 V {a[60,2]*1e6:.3f} µA, a 0.9 V {a[180,2]*1e6:.3f} µA y a 1.8 V {a[-1,2]*1e6:.3f} µA.

En este barrido nominal el error es ≤ ±5 % entre **{a[good[0],0]:.3f} y 1.800 V**; es ≤ ±1 % entre **{a[good1[0],0]:.3f} y {a[good1[-1],0]:.3f} V**. Los límites tienen resolución de 5 mV y no son una garantía para cualquier corriente, temperatura o proceso.

![Barrido DC](resultados/barrido_dc.png)

Pruebas de corriente, todas a VOUT = 0.9 V:

'''
report+=table(['IREF (µA)','VGS externo (V)','ID2 (µA)','Error (%)'],[[r['iref_uA'],f"{r['vg']:.6f}",f"{r['io']*1e6:.6f}",f"{r['error_pct']:+.4f}"] for r in data if r['name'] in [f'pre_{i}u' for i in [5,10,20,40,80]]])
report+='\n![Corrientes de referencia](resultados/corrientes_referencia.png)\n\n'
report+=f'''La pendiente finita de ID2 frente a VOUT expresa los efectos no ideales del modelo, incluida la modulación de canal. En el punto nominal, gds2 = {o['m2_gds']*1e6:.4f} µS y rout ≈ **{metrics['rout_ohm']/1e6:.3f} MΩ**. El cociente local gds/ID = {metrics['lambda_effective_per_V']:.5f} V⁻¹ sirve como medida de sensibilidad; no identifica por separado un parámetro λ físico de BSIM. Igualar VDS2 a VDS1 reduce el error sistemático del espejo idealmente emparejado.

## 6. Variante 1:2 y anchura efectiva

M1 permanece en 4/2 µm. Se probaron dos opciones con Wtotal2/L2 = 8/2 µm:

'''
report+=table(['M2','ID2 (µA)','ID2/IREF','Error respecto a 40 µA'],[[label,f"{by[n]['io']*1e6:.5f}",f"{by[n]['io']/20e-6:.6f}",f"{by[n]['error_pct']:+.4f} %"] for n,label in [('ratio_1a2','Un dedo de 8 µm'),('ratio_1a2_dedos','Dos dedos de 4 µm')]])
report+='''
El primer caso demuestra que la ley cuadrática con parámetros constantes es aproximada: el PDK usa modelos que dependen de W y L. El VTH extraído de M2 cambia de aproximadamente 0.55043 V a 0.54798 V al pasar de 4 a 8 µm con un solo dedo; otros parámetros efectivos también cambian. No se atribuye toda la diferencia a modulación de canal.

Con `W=8, nf=2`, cada dedo tiene 4 µm y comparte la geometría unitaria de M1. La corriente se aproxima mucho mejor al doble. Esta es la opción recomendada de las dos ensayadas para la variante 1:2. Sus esquemáticos y bancos se incluyen; se verificó que los netlists generados por Xschem coincidan con los parámetros simulados.

![Comparación 1:2](resultados/relacion_1a2.png)

## 7. Layout y capas

Los dos NMOS tienen el mismo tamaño, orientación, número de contactos y geometría de difusión, separados horizontalmente. Los contactos de sustrato P+ quedan a ambos lados, conectados a la barra superior GND. Las fuentes también suben a esa barra. La barra inferior une ambas compuertas y el drenador de M1; el drenador de M2 queda independiente como ID2. Es una disposición emparejada simple, no un diseño common-centroid ni una estructura con dummies.

| Capa | Función | GDS principal |
|---|---|---|
| Difusión activa N+ | Fuentes y drenadores | diff 65/20; nsdm 93/44 |
| Polisilicio | Cruza la difusión para formar los dos canales | poly 66/20 |
| Contactos de sustrato P+ | Fijan el cuerpo a GND | tap 65/44; psdm 94/20 |
| Licon | Contacta difusión o poly con interconexión local | 66/44 |
| Interconexión local | Une contactos y vias hacia metal | li1 67/20 |
| Mcon | Contacta li1 con metal1 | 67/44 |
| Metal1 | Redes IREF, ID2 y GND | 68/20 |
| Pines y etiquetas | Identifican los tres puertos | 68/16 y 68/5 |
| NPC | Capa auxiliar del proceso para contactos de poly | 95/20 |

La exportación genera también las capas auxiliares e implantes definidos por el PDK. No se requiere n-well para estos NMOS en sustrato P común. Magic extrae dos dispositivos W=4, L=2; cada difusión externa tiene área 2 µm² y perímetro 9 µm. La caja total del GDS mide aproximadamente **11.25 × 6.10 µm**.

![Layout real leído por KLayout](resultados/layout_klayout.png)

## 8. Verificación física ejecutada

| Verificación | Resultado | Evidencia |
|---|---|---|
| Magic sobre `.mag`, estilo `drc(full)` | **DRC_COUNT=0** | `logs/magic.log` |
| Netgen, layout contra Xschem | **Circuits match uniquely**, sin errores de propiedades | `logs/lvs.out` |
| GDS reimportado en Magic | **DRC_GDS_COUNT=0** | `logs/gds_drc.log` |
| Netgen, GDS reextraído contra Xschem | **LVS MATCH**, sin errores de propiedades | `logs/gds_lvs.out` |
| KLayout 0.30.12 | Lectura correcta, 2 canales y capas esperadas | `resultados/klayout.json`, imagen PNG |

LVS compara dos dispositivos, tres redes y los puertos IREF, ID2 y GND, usando las tolerancias y reglas del setup oficial. Las advertencias de primitivas tratadas como black boxes describen el mecanismo habitual de comparación de dispositivos PDK; la comparación de la celda superior sí se ejecutó. No hubo errores dimensionales o de conectividad.

El DRC aquí declarado es el del deck de Magic instalado, a nivel de celda. No se ejecutó un signoff completo de chip con densidad global, antena, pads o reglas adicionales de una lanzadera. No se afirma que esta celda aislada sea un chip listo para fabricación.

## 9. Simulación post-layout

Se usó `extract all`, `ext2spice lvs` y posteriormente `ext2spice cthresh 0`. El netlist post-layout contiene las áreas/perímetros extraídos y dos capacitancias de interconexión: **0.1552 fF entre ID2 e IREF** y **1.42591 fF entre ID2 y GND**. Las capacitancias intrínsecas del transistor siguen dentro del modelo BSIM. No se extrajo una red distribuida de resistencias de metal; por tanto esta es extracción capacitiva, no una PEX RC completa.

'''
report+=f'''En DC, la diferencia máxima entre las curvas pre y post-layout fue **{metrics['post_dc_max_difference_A']*1e9:.6f} nA**. Los condensadores no conducen en régimen permanente; las pequeñas diferencias se deben a la geometría parasitaria y a los valores predeterminados de los modelos extraídos.

También se aplicó un escalón de IREF de 10 a 20 µA, con subida de 0.1 ns en t=10 ns y VOUT fijado a 0.9 V. El tiempo para entrar y permanecer a ±1 % del valor final, medido después del final del escalón, es **{settle('pre_20u'):.3f} ns** antes del layout y **{settle('post_20u'):.3f} ns** después. Se trata de este banco con salida fijada por fuente ideal; la respuesta con una carga real será diferente.

![Transitorio pre y post-layout](resultados/post_layout_transitorio.png)

## 10. Comprobaciones adicionales y límites

Además de TT, se ensayaron SS, FF, SF y FS a 27 °C, 20 µA y VOUT=0.9 V:

'''
report+=table(['Esquina','VGS (V)','ID2 (µA)','Error (%)'],[[r['corner'].upper(),f"{r['vg']:.6f}",f"{r['io']*1e6:.5f}",f"{r['error_pct']:+.4f}"] for r in data if r['name'] in ['pre_20u','pre_ss','pre_ff','pre_sf','pre_fs']])
report+='''
En todos los puntos OP ensayados se verificaron márgenes de saturación positivos y VGS internos iguales dentro de 1 µV. No se hizo Monte Carlo de mismatch, barrido térmico ni medición en silicio; estos resultados no sustituyen esas verificaciones.

Durante la preparación se corrigieron dos errores del banco: una sintaxis no admitida para cambiar una fuente PWL y una expresión de exportación que combinaba dos columnas. Se repitieron las simulaciones después de corregirlos. Los archivos finales de datos tienen tres columnas: variable barrida/tiempo, V(IREF) e IOUT. Las gráficas se obtienen de estos datos, no de curvas ilustrativas.

## 11. Fuentes y reproducibilidad

- [Documentación oficial de los dispositivos SKY130](https://skywater-pdk.readthedocs.io/en/main/rules/device-details.html).
- [Capas SKY130](https://skywater-pdk.readthedocs.io/en/main/rules/layers.html).
- Modelos, reglas y setup de la instalación local identificados en `resultados/entorno.json`.
- `resultados/op.csv` y `op.json`: valores OP, márgenes y errores.
- `simulaciones/`: bancos ejecutados; `logs/`: salidas de las herramientas.
- `LEEME.md`: comandos para abrir, simular y repetir verificaciones.
'''
(R/'INFORME.md').write_text(report,encoding='utf-8')
print(json.dumps(metrics,indent=2))
