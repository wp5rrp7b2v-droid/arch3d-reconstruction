"""Shared prism and curve primitives from A04. Distances in fen."""
from pathlib import Path
from math import *
import json, itertools
import numpy as np
import manifold3d as m
from shapely import Polygon
from shapely.geometry.polygon import orient
M=m.Manifold
F=15.3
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
