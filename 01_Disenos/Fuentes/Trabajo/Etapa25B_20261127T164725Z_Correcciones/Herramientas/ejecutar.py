#!/usr/bin/env python3
"""Netlistea y simula un banco editable en una corrida nueva."""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
from itertools import product
from pathlib import Path
import os
import shlex
import shutil
import subprocess

UNIDAD = Path(__file__).resolve().parents[1]
ENV = dict(os.environ, PDK_ROOT='/usr/local/share/pdk', PDK='sky130A')
ENV.pop('DISPLAY', None)
EDA = Path('/usr/local/bin')


def ejecutar(args, corrida, registro, log):
    with log.open('xb') as salida:
        salida.write(f'cwd={corrida}\n$ {shlex.join(map(str,args))}\n'.encode())
        salida.flush()
        resultado = subprocess.run(args, cwd=corrida, env=ENV, stdout=salida, stderr=subprocess.STDOUT)
        salida.write(f'\nCódigo de salida: {resultado.returncode}\n'.encode())
    with registro.open('a') as traza:
        traza.write(f'{shlex.join(map(str, args))}\ncódigo={resultado.returncode}, log={log.name}\n')
    resultado.check_returncode()


def preparar_dc(corrida, netlist, top):
    entradas = dict(MUX4='D0 D1 D2 D3 S0 S1', DEC38='A B C')[top].split()
    salidas = ['Y'] if top == 'MUX4' else [f'Y{i}' for i in range(8)]
    senales = ' '.join(f'v({n})' for n in entradas+salidas)
    control = ['Ngspice DC exhaustivo desde el netlist Xschem', '.control',
               'set num_threads=1', f'source {netlist}', 'set wr_singlescale', 'set numdgt=14']
    for i, estado in enumerate(product((0,1), repeat=len(entradas))):
        control.extend(f'alter V{n} {1.8*bit:g}' for n,bit in zip(entradas, estado))
        control.extend(['op', f'let indice = {i}', 'setscale indice',
                        f'wrdata estados_dc.tsv {senales}', 'set appendwrite', 'destroy $curplot'])
    control.extend(['quit', '.endc', '.end'])
    (corrida/'control_dc.spice').write_text('\n'.join(control)+'\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('actividad', type=int, choices=(3,4,5,7,8,9,10,11))
    args = parser.parse_args()
    banco, = (UNIDAD/'Bancos').glob(f'{args.actividad:02d}_*/TB_*.sch')
    top = banco.stem[3:]
    fecha = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    corrida = UNIDAD/'Corridas'/f'{banco.parent.name}_{fecha}'
    corrida.mkdir(parents=True)
    print(corrida, flush=True)
    trazas = corrida/'comandos.log'
    trazas.write_text(f'cwd={corrida}\nPDK_ROOT={ENV["PDK_ROOT"]}\nPDK={ENV["PDK"]}\n')
    entradas = sorted(banco.parent.glob('*.sch')) + sorted(banco.parent.glob('*.sym'))
    entradas.append(UNIDAD/'Herramientas/xschemrc')
    with (corrida/'SHA256_ENTRADAS.txt').open('x') as manifiesto:
        for origen in entradas:
            copia = corrida/origen.name
            shutil.copyfile(origen, copia)
            h = sha256(origen.read_bytes()).hexdigest()
            if h != sha256(copia.read_bytes()).hexdigest():
                raise ValueError(f'Copia diferente: {origen}')
            manifiesto.write(f'{h}  {copia.name}\n')
    netlist = f'{banco.stem}.spice'
    ejecutar([EDA/'xschem', '--rcfile', 'xschemrc', '-x', '-q', '-n', '-s',
              '-o', str(corrida), '-N', netlist, banco.name], corrida, trazas, corrida/'xschem.log')
    (corrida/'control_tran.spice').write_text(
        f'Ngspice transitorio desde Xschem\n.control\nset num_threads=1\n'
        f'source {netlist}\nrun\nset filetype=binary\n'
        'write ondas.raw\nquit\n.endc\n.end\n')
    ejecutar([EDA/'ngspice', '-n', '-b', 'control_tran.spice'],
              corrida, trazas, corrida/'ngspice.log')
    if top in ('MUX4','DEC38'):
        preparar_dc(corrida, netlist, top)
        ejecutar([EDA/'ngspice', '-n', '-b', 'control_dc.spice'],
                  corrida, trazas, corrida/'ngspice_dc.log')


if __name__ == '__main__':
    main()
