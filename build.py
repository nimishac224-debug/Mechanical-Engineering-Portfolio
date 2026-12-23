from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import ConfusionMatrixDisplay, accuracy_score
from sklearn.model_selection import train_test_split
import itertools
root=Path(__file__).parent
rng=np.random.default_rng(42)
p=root/'predictive-maintenance';p.mkdir(exist_ok=True)
t=np.arange(1024)/1024; X=[];y=[]
for c in range(4):
 for i in range(200):
  s=rng.uniform(.7,1.3)*np.sin(2*np.pi*30*t+rng.uniform(0,6.28))+rng.normal(0,.25,len(t))
  if c==1:s+=rng.uniform(.4,1.2)*np.sin(2*np.pi*30*t)
  if c==2:s+=rng.uniform(.4,1.2)*np.sin(2*np.pi*60*t)
  if c==3:s[::rng.integers(35,60)]+=rng.uniform(2,5)
  f=np.abs(np.fft.rfft(s))/len(s);X.append([np.sqrt(np.mean(s*s)),np.max(abs(s)),np.mean(s**4)/np.mean(s*s)**2,f[30],f[60],np.sum(f[100:]**2)]);y.append(c)
a,b,c,d=train_test_split(X,y,test_size=.25,random_state=42,stratify=y);m=RandomForestClassifier(n_estimators=100,random_state=42).fit(a,c);pred=m.predict(b);ConfusionMatrixDisplay.from_predictions(d,pred,display_labels=['Healthy','Imbalance','Misalign','Impulse'],xticks_rotation=30);plt.tight_layout();plt.savefig(p/'confusion.png');plt.close();(p/'results.txt').write_text(f'Held-out synthetic accuracy: {accuracy_score(d,pred):.3f}\n')
p=root/'ev-battery-thermal';p.mkdir(exist_ok=True)
for h in [5,15,40,80]:
 time=np.arange(3601);T=np.full(len(time),25.);k=h*.025
 for i in range(1,len(T)):T[i]=T[i-1]+(8-k*(T[i-1]-25))/450
 exact=25+8/k*(1-np.exp(-k*time/450));assert max(abs(T-exact))<.1
 plt.plot(time/60,T,label=f'h={h} W/m²K')
 with (p/'results.csv').open('a' if h!=5 else 'w') as f:
  if h==5:f.write('h,final_temperature_C,max_numerical_error_C\n')
  f.write(f'{h},{T[-1]:.3f},{max(abs(T-exact)):.5f}\n')
plt.xlabel('Time (min)');plt.ylabel('Temperature (°C)');plt.legend();plt.tight_layout();plt.savefig(p/'temperature.png');plt.close()
p=root/'q-learning-scheduling';p.mkdir(exist_ok=True)
pt=np.array([3,7,2,5]);due=np.array([5,10,4,12]);q=np.zeros((16,4))
def avail(s):return [i for i in range(4) if not s>>i&1]
def cost(order):return int(sum(np.maximum(np.cumsum(pt[list(order)])-due[list(order)],0)))
for ep in range(5000):
 s=0;elapsed=0
 while s!=15:
  aa=avail(s);a=rng.choice(aa) if rng.random()<.2 else max(aa,key=lambda i:q[s,i]);elapsed+=pt[a];r=-max(0,elapsed-due[a]);n=s|1<<a;q[s,a]+=.15*(r+(max(q[n,i] for i in avail(n)) if n!=15 else 0)-q[s,a]);s=n
s=0;order=[]
while s!=15:
 a=max(avail(s),key=lambda i:q[s,i]);order.append(a);s|=1<<a
edd=np.argsort(due);opt=min(cost(o) for o in itertools.permutations(range(4)));assert cost(order)==opt
vals=[cost(range(4)),cost(edd),cost(order),opt];plt.bar(['Input order','EDD','Q-learning','Optimal'],vals);plt.ylabel('Total tardiness');plt.tight_layout();plt.savefig(p/'comparison.png');plt.close();(p/'results.txt').write_text(f'Learned order (zero-based): {order}\nTotal tardiness: {vals}\n')
