"""Wanfo Hall · study of a single southern post bracket. Run with Python 3.12.
A02. R-calibrated local trial. Source script derived from A01 with local overrides.
All distances in fen, the report's interpreted design unit, 15.3 mm.
+X east (along facade), +Y north (into the hall), +Z up, origin post crown.
Reference numbers refer to Liu / Liao / Li: fine survey of Zhenguosi.
This is a testable reconstruction hypothesis, not a construction drawing.
No prior model, image tracing software or add-ons required.
"""
from pathlib import Path
from math import *
import json, itertools
import numpy as np
import manifold3d as m
from shapely import Polygon
from shapely.geometry.polygon import orient
M=m.Manifold
F=15.3
import os
# Physical working convention. A published span does not determine the original coordinate frame.
raw=float(os.environ.get("WANFO_R","703"))
grid=65536 if raw==703 else 8192
EXT=round((-48.0-raw/F)*grid)/grid
TRIAL=os.environ.get('WANFO_TRIAL','local')
assert TRIAL in ('local','pinched','retuned','head')
s=21.0/47 if TRIAL in ('local','head') else 21.0/(raw/F)
tip2=315.0 # scan R, projected on the upper face from its outboard reference. Hypothesis.
tip1=630.0 if TRIAL=='head' else (92.4-56.5)*F*hypot(1,21/47)
Ctip=1/hypot(1,s)
T1Y=-56.5-tip1*Ctip/F
T2Y=EXT-5-(tip2/F-(15-3.5*s)*Ctip*s)*Ctip

rake=1346/(1454+1760)
def box(a,b,c,d,e,f):
 assert (b>a and d>c and f>e)
 return M.cube((b-a,d-c,f-e)).translate((a,c,e))
def cross(pts):
 pp=orient(Polygon(pts),1)
 if not pp.is_valid: raise ValueError(pts)
 return m.CrossSection(np.array(pp.exterior.coords)[:-1])
def prism(p,w,ax='y',off=0):
 q=M.extrude(cross(p),w).translate((0,0,-w/2))
 if ax=='y':return q.transform(((0,0,1,off),(1,0,0,0),(0,1,0,0)))
 if ax=='x':return q.transform(((1,0,0,0),(0,0,-1,off),(0,1,0,0)))
 return q.translate((0,0,off))
def hullrect(x,y,z,X,Y,Z):
 return M.hull_points(np.array([(i*xx/2,j*yy/2,zz) for i in [-1,1] for j in [-1,1] for xx,yy,zz in [(x,y,z),(X,Y,Z)]],float))
def ringblock(w,d,w0,d0,p,q,h):
 # flared, concave dou waist with a straight foot and ears. Subdivision profile is inferred.
 a=box(-w0/2,w0/2,-d0/2,d0/2,0,p)
 for i in range(10):
  def profile(t):
   g=(1-cos(t*1.37))/(1-cos(1.37))
   return (w0+g*(w-w0),d0+g*(d-d0),p+q*t)
  a=a+hullrect(*profile(i/10),*profile((i+1)/10))
 return a+box(-w/2,w/2,-d/2,d/2,p+q,h)
def opening(a,x,y,z,ax='xy',w=10):
 if 'x' in ax:a=a-box(x-26,x+26,y-w/2,y+w/2,z,z+18)
 if 'y' in ax:a=a-box(x-w/2,x+w/2,y-26,y+26,z,z+18)
 return a
def scoop(y1,y2,z0,z1,x=6):
 return box(-x,x,y1,y2,z0,z1)
def top(a,y,z,span=8.5):return a-scoop(y-span,y+span,z,190,17)
def low(a,y,z,span=5):return a-scoop(y-span,y+span,-90,z,17)
def lapX(a,z,w=10,lower=True):
 return a-box(-w/2,w/2,-220,220,z if lower else -100,200 if lower else z)
def curve(p0,p1,p2,p3,n=12):
 return [tuple((1-t)**3*np.array(p0)+3*(1-t)**2*t*np.array(p1)+3*(1-t)*t**2*np.array(p2)+t**3*np.array(p3)) for t in np.linspace(0,1,n+1)]
def bracket(length,shape):
 # carved returns and recessed top fields. Not a measured point cloud.
 a=length/2
 reach={'H1':17,'H2':16.5,'G':20,'M':16.5,'L':19,'T':14}[shape]
 h=14 if shape!='T' else 10
 v=9.25 if h==14 else 6.15
 bottom=curve((a-reach,0),(a-reach*.34,0),(a-1.8,v*.31),(a,v))
 pts=[(-x,z) for x,z in bottom[::-1]]+bottom
 if shape.startswith('H'):
  # Full-depth hua-gong. Top shoulders receive single-opening dou. Relief between seats.
  l=a-14.5
  side=[(a,14),(l,14),(l,19.7),(l-1.1,21),(9.65,21),(8.55,19.7),(8.55,14)]
 elif shape in ['G','M','L']:
  outer=a-14.0
  inner=9.0
  side=[(a,h),(outer,h),(outer+0.7,h-1.2),(outer+0.68,h-1.91),(outer+0.1,h-2.44),(outer-1.6,h-2.76),(inner+1.5,h-2.76),(inner-.1,h-2.42),(inner-.68,h-1.9),(inner-.7,h-1.12),(inner,h)]
 else:side=[(a,h)]
 pts+=side+[(-x,z)for x,z in reversed(side)]
 return prism(pts,10,'y' if shape.startswith('H') else 'x')
