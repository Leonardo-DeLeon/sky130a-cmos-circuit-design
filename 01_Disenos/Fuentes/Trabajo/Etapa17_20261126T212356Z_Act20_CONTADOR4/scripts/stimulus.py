"""Bancos a TT, 1.8 V, 27 °C. Tiempos en ns y cruces PWL de 100 ps."""
from dataclasses import asdict, dataclass

LIB = "/usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice"
OPTIONS = ".options klu reltol=1e-5 abstol=1e-13 vntol=1e-7"
SLEW = 0.1
NOMINAL_PERIOD = 26.0
NOMINAL_HIGH = 13.0


@dataclass
class Case:
    rises: list
    falls: list
    reset: list
    initial_rst: int
    ramp: bool
    stop: float
    verify_from: int
    deadline: float

    def source(self, name):
        if name == "VDD":
            return "PWL(0 0 5n 1.8)" if self.ramp else "1.8"
        if name == "RST":
            return pwl(self.initial_rst, self.reset)
        return pwl(0, [(t, 1) for t in self.rises] + [(t, 0) for t in self.falls])

    def metadata(self):
        return asdict(self)


def pwl(initial, events):
    pairs = ["0", f"{initial*1.8:.1f}"]
    old = initial
    for time, level in sorted(events):
        if old == level:
            continue
        pairs.extend((f"{time-SLEW/2:.9g}n", f"{old*1.8:.1f}",
                      f"{time+SLEW/2:.9g}n", f"{level*1.8:.1f}"))
        old = level
    return "PWL(" + " ".join(pairs) + ")"


def functional():
    period, high = NOMINAL_PERIOD, NOMINAL_HIGH
    rises = [24 + period*i for i in range(35)]
    # Dos vueltas completas (32 flancos de conteo tras dos flancos de reset).
    # Se reinicia desde 0001 en LOW y desde 1001 tras detener el reloj en HIGH.
    resets = [(rises[2]-8, 0), (rises[34]+high+4, 1)]
    rises.append(rises[-1]+period)
    resets.append((rises[-1]+high+4, 0))
    next_count = rises[-1]
    rises.extend(next_count+period*i for i in range(1,10))
    fall_high = rises[-1]+high+40
    resets.append((rises[-1]+high+4, 1))
    falls = [t+high for t in rises[:-1]] + [fall_high]
    rises.extend((fall_high+period, fall_high+2*period+55))
    resets.append((rises[-1]-8, 0))
    falls.extend(t+high for t in rises[-2:])
    return Case(rises, falls, resets, 1, False, falls[-1]+16, 1, 10)


def startup(ramp, initial_rst):
    return Case([24, 50, 76, 102], [37, 63, 89, 115],
                [(16, 1), (94, 0)], initial_rst, ramp, 125, 1, 10)


def timing(high, low):
    period = high+low
    # La inicialización se hace a velocidad nominal. La malla cubre un acarreo
    # largo y el desbordamiento, con los flancos de prueba en régimen.
    rises = [24, 50] + [76 + i*period for i in range(17)]
    falls = [37, 63] + [t+high for t in rises[2:]]
    return Case(rises, falls, [(68, 0)], 1, False, falls[-1]+15, 1,
                min(10, period-0.12))


def reset_aperture(offset, release):
    # Aserción desde 0001 o liberación desde 0000. Los flancos siguientes
    # permiten verificar si el RESET tardío se aplicó en la captura posterior.
    rises = [24, 50, 76, 102, 128]
    resets = [(76+offset, 0)] if release else [(42, 0), (76+offset, 1)]
    case = Case(rises, [t+13 for t in rises], resets, 1, False, 149, 1, 10)
    return case
