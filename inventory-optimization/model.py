from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
p=Path(__file__).parent
rng=np.random.default_rng(42);t=np.arange(104)
d=np.maximum(0,np.round(100+.3*t+15*np.sin(2*np.pi*t/13)+rng.normal(0,8,len(t))))
ma=np.full(len(d),np.nan);es=ma.copy();level=d[0]
for i in range(1,len(d)):
 es[i]=level;level=.3*d[i]+.7*level
 if i>=4:ma[i]=np.mean(d[i-4:i])
validation=52
split=78
validation_scores=[np.mean(abs(d[validation:split]-x[validation:split])) for x in [ma,es]]
best=[ma,es][int(np.argmin(validation_scores))]
scores=[np.mean(abs(d[split:]-x[split:])) for x in [ma,es]]
D=np.mean(d[:split])*52;S,H=500,40
eoq=np.sqrt(2*D*S/H)
sigma=np.std((d-best)[4:split],ddof=1)
rop=np.ceil(2*best[split]+1.645*sigma*np.sqrt(2))
assert np.isclose(D*S/eoq,eoq*H/2)
(p/'results.txt').write_text(f'MA holdout MAE: {scores[0]:.2f}\nES holdout MAE: {scores[1]:.2f}\nEOQ: {eoq:.2f}\nReorder point: {rop:.0f}\n')
np.savetxt(p/'forecast.csv',np.column_stack([t,d,ma,es]),delimiter=',',header='week,demand,moving_average,exponential_smoothing',comments='')
plt.plot(t,d,label='Demand');plt.plot(t,ma,label='MA');plt.plot(t,es,label='ES');plt.axvline(split,color='gray',linestyle='--');plt.legend();plt.xlabel('Week');plt.tight_layout();plt.savefig(p/'forecast.png')
