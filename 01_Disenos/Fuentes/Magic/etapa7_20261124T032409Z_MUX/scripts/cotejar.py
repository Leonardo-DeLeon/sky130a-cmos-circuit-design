"""Compare this deliverable with a reproduction in a separate run directory."""
from collections import Counter
from itertools import zip_longest
import json
from pathlib import Path
import re
import struct
import sys


def gds_without_dates(path):
    stream = path.read_bytes()
    pos = 0
    while pos < len(stream):
        size, kind, data_type = struct.unpack_from('>HBB', stream, pos)
        assert size >= 4 and pos + size <= len(stream), path
        value = b'' if kind in {1, 5} else stream[pos+4:pos+size]
        yield size, kind, data_type, value
        pos += size


def normalized_spice(path):
    fixed, caps = [], Counter()
    for line in path.read_text().splitlines():
        if re.match(r'^C\d+\s', line):
            _, a, b, value = line.split()
            caps[tuple(sorted([a, b])) + (value,)] += 1
        else:
            fixed.append(line)
    return fixed, caps


def compare_waveforms(a, b):
    count = 0
    max_delta_y = max_delta_i = 0.0
    with a.open() as fa, b.open() as fb:
        assert next(fa).split() == next(fb).split()
        for xa, xb in zip_longest(fa, fb, fillvalue=''):
            va, vb = list(map(float, xa.split())), list(map(float, xb.split()))
            assert va and vb and va[:-2] == vb[:-2], (a,b,xa,xb)
            max_delta_y = max(max_delta_y, abs(va[-2]-vb[-2]))
            max_delta_i = max(max_delta_i, abs(va[-1]-vb[-1]))
            count += 1
    assert max_delta_y < 1e-8 and max_delta_i < 1e-10, (max_delta_y, max_delta_i)
    return {'filas': count, 'max_delta_Y_V': max_delta_y, 'max_delta_I_A': max_delta_i}


first, second = map(Path, sys.argv[1:3])
report = {}
for cell in ('MUX2', 'MUX4'):
    paths = [first/'fisico_rev02'/f'{cell}.gds', second/'fisico'/f'{cell}.gds']
    records = [list(gds_without_dates(path)) for path in paths]
    assert records[0] == records[1], cell
    for name in ('spice','pre_dc.tsv','pre_tran.tsv','post_dc.tsv','lvs.out'):
        filename = f'{cell}{("." if name == "spice" else "_")}{name}'
        assert (first/filename).read_bytes() == (second/filename).read_bytes(), filename
    rc = f'{cell}_parasitos.spice'
    assert normalized_spice(first/rc) == normalized_spice(second/rc), rc
    waves = compare_waveforms(first/f'{cell}_post_tran.tsv', second/f'{cell}_post_tran.tsv')
    report[cell] = {'registros_GDS': len(records[0]), 'GDS_identidad_excepto_fechas': True,
                    'referencia_DC_pre_tran_LVS_identicos': True,
                    'RC_equivalente': True, 'transitorio_post': waves}
metrics = 'resultados_pre_post.json'
assert (first/metrics).read_bytes() == (second/metrics).read_bytes()
report['metricas_identicas'] = True
print(json.dumps(report, indent=2))
