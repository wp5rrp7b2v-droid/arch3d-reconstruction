"""Approximate photographic view in the same crop as fig. 2-27. Fits a virtual pinhole, no image warp."""
from pathlib import Path
from math import *
import json,numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
F=15.3;e=-48-703/F
target=np.array([5.,-53.,72.])
W,H=1357,780
# blue A B C (a few pixel radius) and three timber face approximations
marks=[
 ('A', [5,-56.5,54], [650,466],1.),
 ('B', [5,e-5,68], [264,388],1.),
 ('C', [5,-53,89], [658,174],1.),
 ('G02S',[29,-48,64],[740,435],.5),
 ('M02S',[52.5,-48,85],[735,259],.5),
 ('L01',[29,e,85],[294,276],.5)]
def matrix(par):
 y,p,r,dist,scale,xoff,yoff=par
 a,b,g=np.radians([y,p,r])
 v=np.array([cos(a)*cos(b),-sin(a)*cos(b),sin(b)])
 h=np.array([sin(a),cos(a),0])
 k=np.cross(v,h)
 R=np.stack([cos(g)*h-sin(g)*k,sin(g)*h+cos(g)*k,v],axis=1)
 return target+v*dist,R,dist*scale,np.array([xoff,yoff])
def project(x,par):
 loc,R,f,o=matrix(par);a=(np.array(x)-loc)@R
 return a[...,:2]/(-a[...,2:])*np.array([f,-f])+o
def residual(par):
 xy=project([r[1]for r in marks],par)
 return (((xy-np.array([r[2]for r in marks]))*np.array([r[3]for r in marks])[:,None]).ravel()).tolist()+[(par[0]-6)*.75,(par[1]-3)*.6,(par[3]-210)*.062,(par[5]-678)*.04,(par[6]-390)*.04]
def generate():
 x=least_squares(residual,[6,3,2,200,8,650,328],bounds=([-12,-18,-8,108,5,455,190],[28,25,15,620,12,905,527]))
 loc,R,f,o=matrix(x.x);print(x.x,'error',residual(x.x));print(project([r[1]for r in marks],x.x))
 q=dict(pos=loc.tolist(),rot=R.tolist(),f=float(f),center=o.tolist(),native_size=[W,H],params=x.x.tolist(),marks=marks)
 Path('camera.json').write_text(json.dumps(q,indent=1))
if __name__=='__main__':generate()
