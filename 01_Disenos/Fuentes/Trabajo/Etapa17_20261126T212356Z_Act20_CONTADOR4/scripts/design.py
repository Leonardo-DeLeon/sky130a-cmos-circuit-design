"""Genera el esquemático, el símbolo y el banco nominal de Xschem."""
from topology import JK_PINS, PORTS, TOP, stages
from stimulus import LIB, OPTIONS, functional
from xschem_sheet import AND, HEADER, INV, PINS5, DESIGN, Sheet

JK = ((-120,-40),(-120,0),(-120,40),(120,-20),(120,20),(0,-100),(0,100))
GATES = {"INV": ("inver", INV), "AND2_COMPACT": ("AND2_COMPACT", AND), "OR2": ("OR2", PINS5)}
PINS = ((-120,-30),(-120,30),(120,-60),(120,-20),(120,20),(120,60),(0,-110),(0,110))


def symbol():
    lines = [HEADER.replace("K {}", 'K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=x1"}'),
             "B 4 -80 -80 80 80 {}", "T {CONTADOR4} -46 -6 0 0 0.28 0.28 {}",
             "T {@name} 39 -103 0 0 0.19 0.19 {}"]
    for index, (name, (x, y)) in enumerate(zip(PORTS, PINS)):
        direction = "in" if index < 2 else "out" if index < 6 else "inout"
        end = 80 if x > 0 else -80 if x < 0 else 0
        finish_y = y if x else (80 if y > 0 else -80)
        lines.append(f"L 4 {x} {y} {end} {finish_y} {{}}")
        lines.append(f"B 5 {x-2.5} {y-2.5} {x+2.5} {y+2.5} {{name={name} dir={direction}}}")
        label_x = -72 if x < 0 else 56 if x > 0 else 7
        label_y = y-12 if x else (59 if y > 0 else -79)
        lines.append(f"T {{{name}}} {label_x} {label_y} 0 0 0.22 0.22 {{}}")
    lines.extend(("L 4 -80 -37 -69 -30 {}", "L 4 -80 -23 -69 -30 {}"))
    (DESIGN/f"{TOP}.sym").write_text("\n".join(lines)+"\n")


def generate():
    symbol()
    sheet = Sheet("Contador ascendente síncrono módulo 16")
    sheet.declare(PORTS)
    sheet.note(20, 12, "CLK común por flanco ascendente. RST síncrono activo en HIGH. Q0 LSB, Q3 MSB.")
    sheet.note(20, 43, "T0 = 1    T1 = Q0    T2 = Q0 AND Q1    T3 = T2 AND Q2")
    sheet.note(20, 74, "J = NRST AND T    K = RST OR T")
    for bit, gates, pins in stages():
        y = 300 + bit*390
        sheet.note(15, y-14, f"Bit {bit}")
        for pos, (gate, name, nets) in enumerate(gates, start=3-len(gates)):
            sym, offsets = GATES[gate]
            sheet.block(sym, name, 330+510*pos, y, offsets, nets)
        assert len(pins) == len(JK_PINS)
        sheet.block("JK_FF", f"Bit{bit}", 1910, y, JK, pins)
    sheet.write(TOP)

    case = functional()
    tb = Sheet("Banco nominal · Contador síncrono de 4 bits")
    tb.note(0, -80, "SKY130A TT · 1.8 V · 27 °C · 10 fF/salida · PWL 100 ps")
    tb.note(0, -50, "Dos vueltas, reset desde varios códigos y retención con reloj detenido.")
    tb.block(TOP, "DUT", 580, 230, PINS, (*PORTS[:-1], "0"))
    for i, net in enumerate(("CLK", "RST", "VDD")):
        y = 45+120*i
        tb.component("vsource", 135, y, f'name=V{net} value="{case.source(net)}" hide_texts=true')
        tb.pin(135, y-30, net)
        tb.component("gnd", 135, y+30, f"name=gs{i} lab=0")
    for i in range(4):
        x = 900+155*i
        tb.component("capa", x, 230, f"name=CQ{i} value=10f m=1")
        tb.pin(x, 200, f"Q{i}")
        tb.component("gnd", x, 260, f"name=gc{i} lab=0")
    tb.component("code_shown", 0, 460,
                 f'name=SIM only_toplevel=true value=".lib {LIB} tt\n.temp 27\n{OPTIONS}\n'
                 f'.save v(clk) v(rst) v(q0) v(q1) v(q2) v(q3)\n.tran 50p {case.stop}n 0 50p"')
    tb.write(f"TB_{TOP}")


if __name__ == "__main__":
    generate()
