import numpy as np,json,sys,pathlib
from scipy.ndimage import map_coordinates
from scipy.optimize import minimize
sys.path.insert(0,'check')
from geom import M
def detect(im,x0,y0,r0):
    th=np.linspace(0,2*np.pi,176,endpoint=False)
    sn=np.sin(th);cs=np.cos(th)
    def residual(q):
        x,y,r=q
        def ring(ra):
            return map_coordinates(im,(y+ra*sn,x+ra*cs),order=1)
        return np.mean(ring(r)-.4*ring(r-4)-.15*ring(r+4))
    starts=[(x0+i,y0+j,r0+k) for i in range(-9,10,3) for j in range(-9,10,3) for k in [-2,0,2]]
    best=min(starts,key=residual)
    res=minimize(residual,best,method='Nelder-Mead',options=dict(xatol=.005,fatol=.005))
    return [*res.x,-res.fun]
# Locations manually seeded from visible circles. Detection does not take the reconstructed geometry as input.
S=3226/1650
R={}
for page,lr,pts,r in [
(11,[[695,1314],[2536,1310]],[(227,524),(510,405),(665,324),(827,213),(988,323),(1143,405),(1426,523)],12.),
(12,[[540,1429],[2542,1429]],[(139,572),(446,444),(614,355),(790,235),(965,355),(1132,444),(1444,572)],13.1)]:
    im=np.load('pilot/sheet%d.npy'%page).astype(float)
    c=np.array([detect(im,x*S,y*S,r*S) for x,y in pts]);print('sheet',page, c.round(2))
    R[page]=dict(c=c.tolist(),lr=lr)
pathlib.Path('pilot/observations.json').write_text(json.dumps(R))
