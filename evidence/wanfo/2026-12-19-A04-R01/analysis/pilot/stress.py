import numpy as np, json
from itertools import product
obs=json.load(open('pilot/observations.json'));results=json.load(open('pilot/results.json'))
for p,v in obs.items():
 c=np.array(v['c']);lr0=np.array(v['lr'])
 vals=[]
 for perturb in product([-1.,0.,1.], repeat=4):
  lr=lr0+np.array(perturb).reshape(2,2)
  a=lr[1]-lr[0];e=a/np.linalg.norm(a)
  R=np.array([e,[-e[1],e[0]]]).T; s=np.linalg.norm(a)/10710
  pos=(c[:,:2]-lr.mean(0))@R;pos[:,1]-=c[:,2];pos[:,1]-=pos[3,1]
  vals.append([np.delete(np.linalg.norm(pos/s-results[p][k],axis=1),3) for k in ['new','C02']])
 vals=np.array(vals)
 print(p,'One pixel anchor sensitivity across 81 tests. max sketch',vals[:,0,:].max(), 'min C02',vals[:,1,:].min())
