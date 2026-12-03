"""Verifica el cumplimiento de cada candidato al VBIAS del barrido inicial."""
import csv
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
from medicion import csv_write, run_spice, read_data

source = Path(sys.argv[1]).resolve(strict=True)
with source.open() as f:
    candidates = list(csv.DictReader(f))
lib = Path(os.environ["PDK_ROOT"],os.environ["PDK"],"libs.tech/ngspice/sky130.lib.spice")
assert lib.is_file()
deck = ["Dimensionamiento de fuentes y sumidero",
        f'.lib "{lib}" tt',".temp 27",".options klu reltol=1e-7 abstol=1e-15 vntol=1e-9",
        "VDD vdd 0 1.8","VDRIVE drive 0 .9"]
vectors = ["v(drive)"]
for row in candidates:
    tag=row["caso"]
    w,l,vb=(float(row[k]) for k in ("W_um","L_um","VBIAS_V"))
    nmos=tag=="n"
    model="nfet_01v8" if nmos else "pfet_01v8"
    bulk="0" if nmos else "vdd"
    deck += [f"VB{tag} b{tag} 0 {vb}", f"E{tag} out{tag} 0 drive 0 1",
             f"X{tag} out{tag} b{tag} {bulk} {bulk} sky130_fd_pr__{model} w={w} l={l} nf=1 mult=1 m=1 "
             f"ad={w*.5} as={w*.5} pd={2*(w+.5)} ps={2*(w+.5)} nrd={.5/w} nrs={.5/w}"]
    mos=f"@m.x{tag}.msky130_fd_pr__{model}"
    vectors += [f"v(out{tag})", f"i(e{tag})", *(f"{mos}[{key}]" for key in ("vds","vdsat","gm","gds"))]
commands=["dc VDRIVE 0 1.8 .001", "wrdata longitudes.tsv " + " ".join(vectors),
          "set filetype=binary", "write longitudes.raw"]
run_spice("longitudes","\n".join(deck), commands,vectors,Path("comandos.log"))
samples=read_data("longitudes.tsv",1+len(vectors),1801)
summary=[]
for j,row in enumerate(candidates):
    offsets=[r[2+6*j:8+6*j] for r in samples]
    mos_type=row["caso"]
    nmos=mos_type=="n"
    data=[]
    for i,(vout,iout,vsd,vdsat,gm,gds) in enumerate(offsets):
        assert max(abs(samples[i][0]-i*.001),abs(vout-i*.001))<1e-8
        data.append(dict(VOUT_V=vout, IOUT_A=-iout if nmos else iout, vds_mag_V=vsd, vdsat_mag_V=vdsat,
                         gm_S=gm, gds_S=gds, margen_V=vsd-vdsat))
    assert data[900]["IOUT_A"]>0
    a,b = [(x,y) for x,y in zip(data,data[1:]) if x["margen_V"]*y["margen_V"] <= 0][0]
    boundary=a["VOUT_V"]-(b["VOUT_V"]-a["VOUT_V"])*a["margen_V"]/(b["margen_V"]-a["margen_V"])
    summary.append(dict(caso=mos_type, W_um=row["W_um"],L_um=row["L_um"],area_canal_um2=row["area_canal_um2"],
                        VBIAS_V=row["VBIAS_V"], IOUT_A=data[900]["IOUT_A"], ro_ohm=1/data[900]["gds_S"],
                        VOUT_frontera_sat_V=boundary, headroom_sat_V=boundary if nmos else 1.8-boundary))
    csv_write(Path(mos_type+"_vout.csv"), data)
csv_write(Path("longitudes_medidas.csv"),summary)
