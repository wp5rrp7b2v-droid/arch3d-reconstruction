"""Visibility boundaries for figures only. Never modify stock.json, reopen.json or the submitted .blend."""
from common import *
from form import box
widths={'X_NF01':52.5,'X_NF02':5,'X_NF03':52.5,'X_NF05':29,'X_NF06':29}
levels={'X_NF03':0,'NI_D4LW':1,'NI_D4C':1,'NI_D4LE':1,'X_NF06':2,'NI_D5W':3,'NI_D5C':3,'NI_D5E':3,'X_NF08':4}
# Working exterior view only. Viewed from the north: east is at image left.
def orient(b):return b.rotate((0,0,180)).translate((0,700,0))
def show(b,k,kind):
 if kind=='plate':
  if k in widths:r=widths[k]
  elif k.startswith('NI_') and k!='NI_P':return b
  else:return None
 elif kind=='stack' and k not in levels:return None
 elif k in rails:r=62
 elif k.startswith('NI_'):return b
 else:return None
 return b^box(-r,r,-80,80,-60,200)
def display(d,typ):
 objs={}
 for k,v in d.items():
  if not local(k):continue
  p=show(orient(solid(v)),k,typ)
  if p is None:continue
  t=p.to_mesh64();objs[k]=dict(v=t.vert_properties[:,:3].tolist(),f=t.tri_verts.tolist(),lift=levels.get(k,0),new=k in add,rail=k in edits)
 return objs
if __name__=='__main__':
 d=read('reopen')
 bundle={typ:display(d,typ) for typ in ('stack','assembly','plate')}
 bundle['previous']=display(read('R01_back'),'plate')
 output('display',bundle,True)
