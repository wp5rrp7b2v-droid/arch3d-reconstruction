"""Infer a common smooth lower return from the visible edge of plate 19, with the horizontal seat intact."""
from common import *
from PIL import Image
from form import prism
def fit():
 a=np.array(Image.open('../refs/front.png').convert('L'))
 s=4.09375;h=9.25
 def trace(t0,rows):
  axis=np.array([[ix[0],ix[-1]+1]if len(ix) else [0,0] for ix in [np.where(row<160)[0]for row in a]])
  upright=np.median(axis[t0-9:t0],axis=0)
  w=(axis[rows]-upright)/s*np.array([1,-1])
  t=(rows+.5-t0)/(h*s)
  q=np.sqrt(1-np.clip(t,0,1))
  mat=np.column_stack([(1-q)**3,3*q*(1-q)**2])
  return w,mat
 observed,matrix=trace(259,np.arange(259,297))
 # Projected x loss in fen. Calibrate on the right end of the broad field only.
 fit=np.linalg.lstsq(matrix,observed[:,1],rcond=None)[0]
 held,other=trace(174,np.arange(174,193))
 def score(delta):return dict(mean_abs_fen=round(float(np.mean(abs(delta))),4),max_abs_fen=round(float(abs(delta).max()),4))
 results=dict(fit=fit.round(6).tolist(),broad_right=score(matrix@fit-observed[:,1]),broad_left=score(matrix@fit-observed[:,0]),short_both_visible_only=score((other@fit)[:,None]-held))
 print(results);output('return_profile',results)
def upper(l,z):
 u,v=read('return_profile')['fit']
 r=l/2
 assert 0<v<u<r-6
 # Cubic Bezier x with end tangents, parabolic z. One short return is obscured toward its center.
 arc=[(r-u*(1-q)**3-3*v*q*(1-q)**2,9.25*q*q) for q in np.linspace(0,1,25)]
 return prism([(-x,y) for x,y in arc[::-1]]+arc+[(r,14),(-r,14)],10,'x').translate((0,0,z))
if __name__=='__main__':fit()
