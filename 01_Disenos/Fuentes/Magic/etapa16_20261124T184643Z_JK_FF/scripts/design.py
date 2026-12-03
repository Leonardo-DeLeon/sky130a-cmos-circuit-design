"""Genera la integración jerárquica y el banco Xschem."""
from pathlib import Path

from bench import PORTS, STOP, controls, functional, pwl
from design_dff import Sheet, INV, AND, PINS5, PINS6

DESIGN = Path(__file__).resolve().parents[1] / "diseno"
PINS = ((-120,-40),(-120,0),(-120,40),(120,-20),(120,20),(0,-100),(0,100))


def generate():
    source = (DESIGN / "DFF_MS.sym").read_text().replace("Flip-Flop D","Flip-Flop JK")
    source = source.replace("T {D} -72 -30", "T {J} -72 -50\nT {K} -72 -10")
    source = source.replace("T {J} -72 -50\n", "T {J} -72 -50 0 0 0.22 0.22 {}\n")
    source = source.replace("T {CLK} -54 10","T {CLK} -54 30")
    source = source.replace("L 4 -120 -20 -80 -20 {}", "L 4 -120 -40 -80 -40 {}\nL 4 -120 0 -80 0 {}")
    source = source.replace("L 4 -120 20 -80 20 {}", "L 4 -120 40 -80 40 {}")
    source = source.replace("B 5 -122.5 -22.5 -117.5 -17.5 {name=D dir=in}",
                            "B 5 -122.5 -42.5 -117.5 -37.5 {name=J dir=in}\n"
                            "B 5 -122.5 -2.5 -117.5 2.5 {name=K dir=in}")
    source = source.replace("B 5 -122.5 17.5 -117.5 22.5", "B 5 -122.5 37.5 -117.5 42.5")
    source = source.replace("-80 12 -68 20", "-80 32 -68 40").replace("-80 28 -68 20", "-80 48 -68 40")
    (DESIGN / "JK_FF.sym").write_text(source)

    sheet = Sheet("Flip-Flop JK por flanco ascendente")
    sheet.declare(PORTS)
    sheet.note(20,30,"D_JK = (J AND Qbar) OR ((NOT K) AND Q)")
    sheet.block("inver","NotK",220,450,INV,("K","VDD","GND","KB"))
    sheet.block("AND2_COMPACT","SetTerm",640,215,AND,("J","Qbar","J_Qbar","VDD","GND"))
    sheet.block("AND2_COMPACT","HoldTerm",640,450,AND,("KB","Q","KB_Q","VDD","GND"))
    sheet.block("OR2","Next",1120,325,PINS5,("J_Qbar","KB_Q","D_JK","VDD","GND"))
    sheet.block("DFF_MS","State",1580,345,PINS6,("D_JK","CLK","Q","Qbar","VDD","GND"))
    sheet.write("JK_FF")

    tb = Sheet("Banco funcional del Flip-Flop JK")
    tb.block("JK_FF","DUT",690,255,PINS,("J","K","CLK","Q","Qbar","VDD","0"))
    signals = functional()
    for i,(net,value) in enumerate((("J",pwl(*signals["j"])),("K",pwl(*signals["k"])),
                                    ("CLK",pwl(*signals["clk"])),("VDD","1.8"))):
        y = 55 + 120*i
        tb.component("vsource",130,y,f'name=V{net} value="{value}" hide_texts=true')
        tb.pin(130,y-30,net)
        tb.component("gnd",130,y+30,f"name=g{i} lab=0")
    for i,net in enumerate(("Q","Qbar")):
        x = 975 + 185*i
        tb.component("capa",x,255,f"name=C{net} value=10f m=1")
        tb.pin(x,225,net)
        tb.component("gnd",x,285,f"name=gc{i} lab=0")
    tb.component("code_shown",10,560,'name=SIM only_toplevel=true value="' +
                 controls(STOP, ("j","k","clk","q","qbar")) + '"')
    tb.write("TB_JK_FF")


if __name__ == "__main__":
    generate()
