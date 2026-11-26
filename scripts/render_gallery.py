import sys
from pathlib import Path
sys.path[:0]=["/tmp/algebra",str(Path.cwd())]
from special_points_of_mandelbrot_set import g
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
import csv
out=Path("render-output");out.mkdir(exist_ok=True)
preview=Path("docs/generated");preview.mkdir(parents=True,exist_ok=True)
x=np.linspace(-2.1,.8,900);y=np.linspace(-1.3,1.3,800)
c=x[None,:]+1j*y[:,None];z=np.zeros_like(c)
active=np.ones(c.shape,bool);counts=np.zeros(c.shape)
for i in range(150):
    z[active]=z[active]**2+c[active]
    e=active&(abs(z)>2);counts[e]=i+1;active[e]=False
fig,ax=plt.subplots(figsize=(9,8))
ax.imshow(np.log1p(counts),extent=[x[0],x[-1],y[0],y[-1]],origin="lower",cmap="bone")
with (out/"roots.csv").open("w") as f:
    w=csv.writer(f);w.writerow(["t0","t1","real","imag","residual"])
    for a,b in [(0,1),(0,2),(0,3),(0,4),(1,2),(2,1),(3,1),(4,1)]:
        coeff=np.array(g(a,b).coefficients,dtype=complex)
        roots=np.roots(coeff)
        roots=[r for r in roots if np.isfinite(r) and abs(np.polyval(coeff,r))<1e-4]
        if roots:
            ax.scatter([r.real for r in roots],[r.imag for r in roots],s=23,label=f"g({a},{b})")
            for r in roots:w.writerow([a,b,r.real,r.imag,abs(np.polyval(coeff,r))])
ax.set(xlim=(-2.1,.8),ylim=(-1.3,1.3),xlabel="Re(c)",ylabel="Im(c)",title="Roots of historical special-point polynomials")
ax.legend(loc="upper left",fontsize=8)
fig.tight_layout();fig.savefig(out/"roots.png",dpi=150)
im=Image.open(out/"roots.png");im.thumbnail((900,900));im.save(preview/"preview.webp",quality=90)
