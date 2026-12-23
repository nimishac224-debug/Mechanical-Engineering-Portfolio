from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
p=Path(__file__).parent
Ch,Cc=.2*4180,.3*4180
Cmin,Cmax=min(Ch,Cc),max(Ch,Cc)
Cr=Cmin/Cmax
ua=np.arange(100,2501,10);n=ua/Cmin
ep=(1-np.exp(-n*(1+Cr)))/(1+Cr)
ec=(1-np.exp(-n*(1-Cr)))/(1-Cr*np.exp(-n*(1-Cr)))
rows=[]
for name,e in [('Parallel',ep),('Counterflow',ec)]:
 q=e*Cmin*60;th=80-q/Ch;tc=20+q/Cc
 assert np.allclose(Ch*(80-th),Cc*(tc-20))
 assert np.all((e>=0)&(e<=1))
 hit=np.flatnonzero(tc>=45)
 print(name,'minimum sampled UA',ua[hit[0]] if len(hit) else 'target not reached')
 plt.plot(ua,e,label=name)
 rows.extend(zip([name]*len(ua),ua,e,q,th,tc))
import csv
with (p/'results.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['arrangement','UA_W_K','effectiveness','heat_W','hot_out_C','cold_out_C']);w.writerows(rows)
plt.xlabel('UA (W/K)');plt.ylabel('Effectiveness');plt.legend();plt.tight_layout();plt.savefig(p/'effectiveness.png')
