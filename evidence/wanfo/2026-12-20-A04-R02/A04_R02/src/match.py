"""Like-for-like isolated projection. This describes schematic shape, not a tolerance on the historic building."""
from geometry import *
import shapely as sh
from PIL import Image
views=[('front',(0,2),(312.5,580+26*4.09375),4.09375),('side19',(1,2),(315.5,516.5+26*4.09375),4.09375),('plan',(1,0),(347,241),373/96)]
def project(d,axes):
 p=np.array(d['v'])[np.array(d['f'])][:,:,axes]
 a=sh.polygons(p);return sh.union_all(a[sh.area(a)>1e-8],grid_size=.00001)
def ratio(a,b):return round(float((a&b).sum()/(a|b).sum()),6)
def measure(q):
 base=read('reopen' if q=='flat' else q)
 if q=='flat':
  old=read('R01_back')
  for k in ['X_NF03','X_NF06']:base[k]=old[k]
 d=display(base,'plate');masks={};out={}
 for nm,axes,(cx,cy),s in views:
  img=np.array(Image.open('../refs/'+nm+'.png').convert('L'))
  Y,X=np.indices(img.shape)
  a=sh.union_all([project(z,axes)for z in d.values()],grid_size=.0001)
  u=(X+.5-cx)/s;v=(cy-Y-.5)/s
  if nm=='plan':v=-v
  view=sh.contains_xy(a,u,v)
  masks[nm]=view
  out[nm]=dict(origin=[cx,cy],scale=s,score={t:ratio(img<t,view)for t in (155,180,198,215)})
  if nm=='front':
   out[nm]['upper']={t:ratio((img<t)&(v>=96),view&(v>=96))for t in (155,180,198,215)}
   out[nm]['lower']={t:ratio((img<t)&(v<96),view&(v<96))for t in (155,180,198,215)}
 return masks,out
if __name__=='__main__':
 a,b=measure('R01_back');c,d=measure('reopen')
 diff={k:int((a[k]!=c[k]).sum())for k in a}
 e,f=measure('flat')
 print('Upper scores', b['front']['upper'],f['front']['upper'],d['front']['upper'],diff)
 assert b['front']['lower']==d['front']['lower'] and all(v>b['front']['upper'][q]for q,v in d['front']['upper'].items())
 assert diff['side19']==diff['plan']==0
 output('projections',dict(R01=b,flat_counterfactual=f,R02=d,changed_pixels=diff,cut_half_widths=widths))
