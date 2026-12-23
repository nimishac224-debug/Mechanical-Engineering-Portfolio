from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
p=Path(__file__).parent
F,L,b=1000,.12,.04
materials=[('Steel',7850,200e9,250e6),('Aluminium 6061-T6',2700,69e9,276e6)]
rows=[]
fig,ax=plt.subplots(3,1,figsize=(7,9))
for name,rho,E,sy in materials:
 t=np.arange(5,30.01,.25)/1000
 I=b*t**3/12
 stress=F*L*t/(2*I)
 delta=F*L**3/(3*E*I)
 mass=rho*L*b*t
 ok=(stress<=sy/2)&(delta<=.0005)
 for i in range(len(t)):rows.append([name,t[i]*1000,mass[i],stress[i]/1e6,delta[i]*1000,int(ok[i])])
 for a,v in zip(ax,[mass,stress/1e6,delta*1000]):a.plot(t*1000,v,label=name)
 if ok.any():
  i=np.flatnonzero(ok)[0];print(name,'thickness mm',t[i]*1000,'mass kg',mass[i])
import csv
with (p/'candidates.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['material','thickness_mm','mass_kg','stress_MPa','deflection_mm','feasible']);w.writerows(rows)
for a,y in zip(ax,['Mass (kg)','Stress (MPa)','Deflection (mm)']):a.set(xlabel='Thickness (mm)',ylabel=y);a.legend()
fig.tight_layout();fig.savefig(p/'tradeoffs.png')
