"""Visibility boundaries for figures only. Never modify stock.json, reopen.json or the submitted .blend."""
from common import *
from form import box
widths={'X_F01':52.5,'X_F02':5,'X_F03':52.5,'X_F05':29,'X_F06':29}
levels={'X_F03':0,'I_D4LW':1,'I_D4C':1,'I_D4LE':1,'X_F06':2,'I_D5W':3,'I_D5C':3,'I_D5E':3,'X_F08':4}
def show(b,k,kind):
 if kind=='plate':
  if k in widths:r=widths[k]
  elif k.startswith('I_') and k!='I_P':return b
  else:return None
 elif kind=='stack' and k not in levels:return None
 elif k in rails:r=62
 elif k.startswith('I_'):return b
 else:return None
 return b^box(-r,r,-80,80,-60,200)
def display(d,typ):
 objs={}
 for k,v in d.items():
  if not local(k):continue
  p=show(solid(v),k,typ)
  if p is None:continue
  t=p.to_mesh64();objs[k]=dict(v=t.vert_properties[:,:3].tolist(),f=t.tri_verts.tolist(),lift=levels.get(k,0),new=k in add,rail=k in edits)
 return objs
if __name__=='__main__':
 d=read('reopen')
 bundle={typ:display(d,typ) for typ in ('stack','assembly','plate')}
 bundle['previous']=display(read('A04_back'),'plate')
 output('display',bundle,True)
