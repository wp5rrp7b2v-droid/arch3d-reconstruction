"""Countertests: equal dou positions, compare constant-section, inherited profiled and continuous-seat members to plate 19."""
from match import *
from form import bracket,prism,curve,F
def field(l,shape,z,version):
 if version=='sampled':
  from shape19 import upper
  return upper(l,z)
 edge=l/2;u=bracket(l,shape).translate((0,0,z))
 if version=='plain':return box(-edge,edge,-5,5,z,z+14)
 if version=='notched':return u
 if version=='level':return u+box(-edge,edge,-5,5,z+10,z+14)
 if version=='round':
  e=12 if shape=='M' else 13
  arc=curve((edge-e,0),(edge-4.9,0),(edge-.75,2.2),(edge,9.25))
  return prism([(-x,y) for x,y in arc[::-1]]+arc+[(edge,14),(-edge,14)],10,'x').translate((0,0,z))
 raise ValueError
def compare():
 a=read('R01_back');d=read('stock');q=display(d,'plate')
 nm,axes,(cx,cy),s=views[0];img=np.array(Image.open('../refs/front.png').convert('L'))
 Y,X=np.indices(img.shape);u=(X+.5-cx)/s;v=(cy-Y-.5)/s
 fixed=sh.union_all([project(z,axes)for k,z in q.items()if k not in edits],grid_size=.0001)
 result={}
 for vers in ['plain','notched','level','round','sampled']:
  gs=[fixed]
  for k,l,shape,z in [('X_NF03',105,'M',96),('X_NF06',58,'G',117)]:
   pp={};save(pp,field(l,shape,z,vers));gs.append(project(pp,axes))
  g=sh.union_all(gs,grid_size=.0001);view=sh.contains_xy(g,u,v)
  result[vers]={t:ratio((img<t)&(v>=96),view&(v>=96)) for t in (155,180,198,215)}
 sections={}
 for y in [159,164,168,180,185,190,245,250,255,263,270,280,286,290]:
  mask=img[y-1:y+2].mean(0)<160
  blocks=np.flatnonzero(np.diff(np.r_[0,mask*1,0])).reshape(-1,2)
  sections[y]=((blocks[blocks[:,1]-blocks[:,0]>5]-312.5)/s).round(3).tolist()
 output('countertests',dict(scores=result,flat_bands=sections))
 print(result)
if __name__=='__main__':compare()
