"""Sample scan bands, no model fit. Fixed center and scales throughout; fen are design stations."""
from common import *
from PIL import Image
from itertools import product
assert checksum('R01.json')=='ab8510fef8b39cf1a3815c9f2cf886554a76c96a4afc54cd1824d9dfc4941d9c'
base=locs(read('R01'));H=list(base)
def strips(n,rows,c,s,rev=False,t=160):
 a=np.asarray(Image.open('../refs/'+n+'.png').convert('L'))
 if rev:a=a.T
 out=[]
 for y in rows:
  pix=a[y-1:y+2,:].mean(0)<t
  blocks=np.flatnonzero(np.diff(np.r_[0,pix*1,0])).reshape(-1,2)
  blocks=blocks[blocks[:,1]-blocks[:,0]>9]
  runs=[]
  for lo,hi in blocks:
   if runs and lo-runs[-1][0]<58 and hi-runs[-1][0]<79 and lo-runs[-1][1]>27: runs[-1][1]=int(hi)
   else:runs.append([int(lo),int(hi)])
  ix=[round(((lo+hi)/2-c)/s,3)for lo,hi in runs if hi-lo>30]
  out.append(dict(band=y,bounds_px=runs,fen=ix))
 return out
def sample(t):
 return dict(front=strips('front',[554,471,390,302,220,120],312.5,4.09375,t=t),side=strips('side19',[505,415,330,245,157,64],315.5,4.09375,t=t),
  top=strips('plan',[185,372,558],241,373/96,True,t),bottom=strips('plan2',[199,385,571],270,373/96,True,t))
scans=sample(160)
def stations(v):return sorted(set(round(z/23)*23 for z in v))
def test(t):
 g=sample(t)
 f={h:stations(row['fen']) for h,row in zip(H,g['front'])}
 y={h:sorted(set(round(i/48)*48 for i in row['fen']))for h,row in zip(H,g['side']) if h>=89}
 assert [len(r)for r in f.values()]==[1,3,3,3,5,3] and y[131]==[0] and y[110]==[-48,0,48]
 def plan(v):
  return sorted((x,y)for y,row in zip([-48,0,48],g[v])for x in stations(row['fen']))
 pl=plan('top');assert pl==plan('bottom') and len(pl)==11
 cand={};need={}
 for h in [110,131]:
  cand[h]=[p for p in product(f[h],y[h]) if p in pl]
  need[h]=[]
  for x in sorted(set(f[h])-{a for a,b in base[h]}):
   matches=[p for p in cand[h] if p[0]==x]
   assert len(matches)==1
   need[h]+=matches
 assert need=={110:[(-46,0),(46,0)],131:[(-23,0),(23,0)]}
 # A depth shift to either projecting arm preserves front but conflicts with plan or side.
 wrong=[]
 for h in [110,131]:
  for x,b in need[h]:
   for a in [-48,48]:
    assert (x,a) not in cand[h]
    wrong.append(dict(z=h,x=x,wrong_y=a,rejected_by='side' if a not in y[h] else 'plan'))
 return dict(front=f,side_upper=y,plan=pl,possible=cand,needed_if_preserving_R01=need,alternatives_rejected=wrong)
logic=test(160)
for q in [130,190]: assert test(q)==logic
output('measurements',dict(samples=scans,thresholds=[130,160,190],inference=logic,original=base))
print(logic['needed_if_preserving_R01'])
