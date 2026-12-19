"""Fit the outlines of 7 rings on two existing survey illustrations from hand seeds.
Two independently picked column crowns locate an unwarped scaled projection. No fit to the roof."""
import numpy as np,json
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter1d
from scipy.optimize import least_squares
from pathlib import Path
T=json.load(open('reopen.json'))
purlins=['T02','UQ','VQ','MQ','NVQ','NUQ','NT02']
figs=json.load(open('pick.json'))
centres=[]
for k in purlins:
 v=np.array(T['X_'+k]['v'])[:,1:]
 centres.append((v.min(axis=0)+v.max(axis=0))/2)
res={}
for fi,(heads,guess) in figs.items():
 fi=int(fi)
 h1,h2=np.array(heads);dx,dy=h2-h1
 sc=np.hypot(dx,dy)/700
 pred=np.array(centres)@np.array([[dx,dy],[dy,-dx]])/700+h1
 rings=[]
 for i,(x0,y0) in enumerate(guess):
  im=np.array(Image.open('../refs/p%02d_%d.png'%(fi,i)).convert('L'))
  x0,y0=round(x0),round(y0)
  a=np.arange(0,2*np.pi,.026)
  r0=9*sc
  r=np.arange(r0-7.5,r0+7.5,.125)
  z=map_coordinates(im.astype(np.float32),[44+np.sin(a[:,None])*r,44+np.cos(a[:,None])*r],order=1)
  z=gaussian_filter1d(z,10,axis=1)
  minima=z.argmin(1)
  ok=(z.min(1)<170)&(minima>5)&(minima<len(r)-6)
  x=x0+np.cos(a[ok])*r[minima[ok]]
  y=y0+np.sin(a[ok])*r[minima[ok]]
  sol=least_squares(lambda p:np.hypot(x-p[0],y-p[1])-p[2],[x0,y0,r0],loss='soft_l1',f_scale=.45)
  assert abs(sol.x[2]-r0)<2.0 and len(x)>135,(sol.x,len(x))
  rings.append(sol.x.tolist())
 dw=pred-np.array(rings)[:,:2]
 res[fi]=dict(pillar_pixels=heads,seed_pixels=guess,measured_circles=rings,projected_centres=pred.tolist(),model_minus_drawing_px=dw.tolist(),approx_mm=(dw*15.3/sc).round(2).tolist(),max_horizontal=float(max(abs(dw[:,0]))),mean_dy=float(dw[:,1].mean()),max_vertical=float(max(abs(dw[:,1]))))
 print(fi,np.round(rings,2),np.round(dw,1))
Path('drawing_check.json').write_text(json.dumps(res,indent=1))
