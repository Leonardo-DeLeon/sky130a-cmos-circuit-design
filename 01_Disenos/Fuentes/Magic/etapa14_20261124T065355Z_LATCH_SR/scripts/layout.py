"""Genera el ruteo de la celda superior en la cuadrícula de Magic de 5 nm."""
from collections import defaultdict
from pathlib import Path

shapes = defaultdict(list)


def rect(layer, x0, y0, x1, y1):
    assert x0 < x1 and y0 < y1
    shapes[layer].append(f"rect {x0} {y0} {x1} {y1}")


def pad(layer, x, y, half):
    rect(layer, x - half, y - half, x + half, y + half)


def tracks(layer, points, half):
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        assert x0 == x1 or y0 == y1
        rect(layer, min(x0, x1) - half, min(y0, y1) - half,
             max(x0, x1) + half, max(y0, y1) + half)


def contact_li(x, y):
    pad("viali", x, y, 17)


def contact_12(x, y):
    pad("metal1", x, y, 34)
    pad("m2contact", x, y, 26)


def contact_23(x, y):
    pad("metal2", x, y, 38)
    pad("m3contact", x, y, 28)


# La izquierda produce Q y recibe R. La derecha produce Qbar y recibe S.
offset = 800
for x in (0, offset):
    tracks("metal1", [(x + 73, -58), (x + 73, -150)], 27)
    contact_12(x + 169, -58)  # B recibe la realimentación.
    contact_li(x + 145, 143)  # Z sale desde LI.
    contact_12(x + 145, 143)
    contact_23(x + 145, 143)
    contact_li(x - 43, 214)   # VDD une fuente y cuerpo en la subcelda.
    contact_12(x - 43, 214)
    contact_12(x + 29, 42)    # GND une fuentes y cuerpos en la subcelda.

# Rieles sobre M2. Las ramas Q y Qbar recorren los bordes opuestos en M3.
tracks("metal2", [(29, 42), (offset + 29, 42)], 32)
tracks("metal2", [(-43, 214), (-43, 280), (offset - 43, 280), (offset - 43, 214)], 32)
tracks("metal2", [(169, -58), (169, -160)], 32)
tracks("metal2", [(offset + 169, -58), (1120, -58)], 32)
contact_23(169, -160)
contact_23(1120, -58)

tracks("metal3", [(145, 143), (145, 420), (1120, 420), (1120, -58)], 36)
tracks("metal3", [(offset + 145, 143), (offset + 145, -250), (169, -250), (169, -160)], 36)

lines = ["magic", "tech sky130A", "magscale 1 2", "timestamp 1795500000"]
for layer, rectangles in shapes.items():
    lines.extend([f"<< {layer} >>", *rectangles])
for instance, x in [("nor_q", 0), ("nor_qbar", offset)]:
    lines.extend([f"use NOR2_COMPACT {instance}", "timestamp 1790800640",
                  f"transform 1 0 {x} 0 1 0", "box -148 -91 278 320"])
lines.append("<< labels >>")
ports = [("S", "metal1", 873, -150, "signal input"),
         ("R", "metal1", 73, -150, "signal input"),
         ("Q", "metal3", 600, 420, "signal output"),
         ("Qbar", "metal3", 600, -250, "signal output"),
         ("VDD", "metal2", 350, 280, "power bidirectional"),
         ("GND", "metal2", 350, 42, "ground bidirectional")]
for index, (name, layer, x, y, role) in enumerate(ports, 1):
    lines.extend([f"rlabel {layer} {x-20} {y-20} {x+20} {y+20} 0 {name}",
                  f"port {index} nsew {role}"])
lines.append("<< end >>")
Path("LATCH_SR.mag").write_text("\n".join(lines) + "\n")
