"""Fit the outlines of 7 rings on two existing survey illustrations from hand seeds.
Two independently picked column crowns locate an unwarped scaled projection. No fit to the roof."""
import numpy as np,json
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter1d
from scipy.optimize import least_squares
from pathlib import Path
d=json.load(open('verified.json'))
figs={10:([[952.5,1284],[2526,1283]],[[740,1031],[1213,833],[1471,698],[1741,512],[2010,697],[2268,833],[2739,1030]]),11:(d['plate11']['column_picks'],d['plate11']['picks'])}
res={}
for fi,(heads,guess) in figs.items():
 im=np.array(Image.open('../refs/rot%d.png'%(281+fi)).convert('L'))
 h1,h2=np.array(heads);dx,dy=h2-h1
 sc=np.hypot(dx,dy)/700
 pred=np.array(list(d['purlin_centres_fen'].values()))@np.array([[dx,dy],[dy,-dx]])/700+h1
 rings=[]
 for x0,y0 in guess:
  a=np.arange(0,2*np.pi,.026)
  r0=9*sc
  r=np.arange(r0-7.5,r0+7.5,.125)
  z=map_coordinates(im.astype(np.float32),[y0+np.sin(a[:,None])*r,x0+np.cos(a[:,None])*r],order=1)
  z=gaussian_filter1d(z,10,axis=1)
  minima=z.argmin(1)
  ok=(z.min(1)<170)&(minima>5)&(minima<len(r)-6)
  x=x0+np.cos(a[ok])*r[minima[ok]]
  y=y0+np.sin(a[ok])*r[minima[ok]]
  sol=least_squares(lambda p:np.hypot(x-p[0],y-p[1])-p[2],[x0,y0,r0],loss='soft_l1',f_scale=.45)
  assert abs(sol.x[2]-r0)<2.0 and len(x)>135,(sol.x,len(x))
  rings.append(sol.x.tolist())
 dw=pred-np.array(rings)[:,:2]
 res[fi]=dict(pillar_pixels=heads,seed_pixels=guess,measured_circles=rings,projected_centres=pred.tolist(),model_minus_drawing_px=dw.tolist(),max_horizontal=float(max(abs(dw[:,0]))),mean_dy=float(dw[:,1].mean()),max_vertical=float(max(abs(dw[:,1]))))
 print(fi,np.round(rings,2),np.round(dw,1))
Path('drawing_check.json').write_text(json.dumps(res,indent=1))
