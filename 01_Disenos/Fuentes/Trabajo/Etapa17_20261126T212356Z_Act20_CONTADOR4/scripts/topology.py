"""Conectividad común al esquemático y al ruteo superior."""
TOP = "CONTADOR4"
PORTS = ("CLK", "RST", "Q0", "Q1", "Q2", "Q3", "VDD", "GND")
JK_PINS = ("J", "K", "CLK", "Q", "Qbar", "VDD", "GND")
SUPPLY = ("VDD", "GND")


def stages():
    for bit in range(4):
        j, k = ("NRST", "VDD") if bit == 0 else (f"J{bit}", f"K{bit}")
        gates = []
        if bit == 0:
            gates.append(("INV", "NotReset", ("RST", "VDD", "GND", "NRST")))
        if bit >= 2:
            a, b = ("Q0", "Q1") if bit == 2 else ("T2", "Q2")
            gates.append(("AND2_COMPACT", f"T{bit}", (a, b, f"T{bit}", *SUPPLY)))
        if bit:
            toggle = "Q0" if bit == 1 else f"T{bit}"
            gates.extend((
                ("AND2_COMPACT", f"Set{bit}", ("NRST", toggle, j, *SUPPLY)),
                ("OR2", f"Reset{bit}", ("RST", toggle, k, *SUPPLY)),
            ))
        yield bit, gates, (j, k, "CLK", f"Q{bit}", f"QB{bit}", *SUPPLY)
