"""A03. One transverse frame, units in fen. Based on the user's supplied survey, plates 10 and 11."""
from form import prism,ringblock,opening,bracket,box,M,F,curve
from math import *
import numpy as np, manifold3d as m
from pathlib import Path
import json
def snap(v):return round(v*65536)/65536
def out(r):return snap(-48-r/F) if r==703 else round((-48-r/F)*8192)/8192
X0=out(703);X1=out(731)
def slope(b):return 88/(115-b)
def level(y,b):return 120+(y-b)*slope(b)
def notch(a,y0,y1,h0,h1,t=0):
 return a-prism([(y0,h0),(y1,h1),(y1,402),(y0,402)],8,'y',t)
def pole(y,z,pre,post):
 # The rafter extends to both sides of the eave purlin. Inner axes change pitch.
 a=M.cylinder(152,9,9,72).rotate((0,90,0)).translate((-76,y,z))
 a=a-box(-57.5,57.5,y-5,y+5,z-19,z-7)
 for x in range(-64,65,16):
  if pre==post:
   a=notch(a,y-11,y+11,z+7-pre*11,z+7+post*11,x)
  else:
   a=a-prism([(y-11,z+7-pre*11),(y,z+7),(y+11,z+7+post*11),(y+11,z+34),(y-11,z+34)],8,'y',x)
 return a
def rafter(x,y0,y1,z0,k):
 # 8-fen round with two shallow dressed flats. Coordinates in the normal plane.
 h=3.2
 angle=asin(h/4)
 q=[(4*cos(a),4*sin(a))for a in np.linspace(-angle,angle,12)]
 prof=[(X,(Z+h)*hypot(1,k))for X,Z in q+[(-X,Z)for X,Z in q[::-1]]]
 a=prism(prof,y1-y0,'x',(y1+y0)/2)
 return a.transform(((1,0,0,x),(0,1,0,0),(0,k,1,z0-k*y0)))
def flying(x,y,z,s):
 # Southern profile from plate 11. No claim of original fasteners.
 top=z+6.4*hypot(1,s)
 return prism([(y-33,top-7.0),(y,top),(y+32,top+32*s),(y+4,top+7.9),(y-33,top+.3)],6.6,'y',x)
def site(b):return [(b,113),(115,201),(230,262),(350,344)]
def validate_sample():
 # independent one-side layout before going on to frame production
 for b in (X0,X1):
  k=slope(b)
  a=rafter(0,-161,115,level(-161,b),k)
  high=pole(115,201,k,61/115)
  low=pole(b,113,k,k)
  def bearing(y):return prism([(y-5,139 if not y else 110),(y+5,139 if not y else 110),(y+5,level(y+5,b)),(y-5,level(y-5,b))],120)
  errs=[]
  for d in [low,bearing(-48),bearing(0),high]:
   err=(a^d).volume()*F**3
   near=(a.translate((0,0,-.01))^d).volume()/.01*F**2
   assert abs(err)<.002 and near>=100,(err,near)
   errs.append([round(err,7),round(near,1)])
  print('local jigs',b,errs)
if __name__=='__main__':validate_sample()
