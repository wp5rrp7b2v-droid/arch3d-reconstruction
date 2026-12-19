"""Branch tests are generated in temporary directories. Do not overwrite the chosen meshes."""
from pathlib import Path
import os, sys, subprocess, tempfile, json
import numpy as np, manifold3d as m
from math import sin,cos,hypot,atan,degrees
from scipy.optimize import brentq
from camera import project,marks
F=15.3
here=Path(__file__).resolve().parent
load=lambda name: json.loads((here/(name+'.json')).read_text())
Q=load('camera');done=load('reopen');A=load('baseline')
control=load('traces')['result']
labs=['头昂','二昂','耍头']
def mesh(a,k):return np.array(a[k]['v'])
def measurements(a,sl):
 lower,upper=mesh(a,'A01'),mesh(a,'A02')
 lo=lower[lower[:,2].argmin(),1:];hi=upper[upper[:,2].argmin(),1:]
 o=mesh(a,'L01')[:,1].min()
 n=np.array([1,sl])/hypot(1,sl)
 ar=np.dot(np.array([-56.5,54])-lo,n)*F
 br=np.dot(np.array([o,89+(o+53)*sl])-hi,n)*F
 def base(k):
  y=mesh(a,k)[:,1];return (y.max()+y.min())/2
 return dict(tips=[ar,br],diff_L=[ar-control['L']['along1'],br-control['L']['along2']],diff_R=[ar-control['R']['along1'],br-control['R']['along2']],outer_mm=(base('G02S')-base('L01'))*F,ledge_mm=(mesh(a,'G02S')[:,1].min()-mesh(a,'D20S')[:,1].min())*F,tip_end_minY=[float(v[:,1].min()*F) for v in (lower,upper)])
def record(a,j,sl):
 d=measurements(a,sl);d.update({k:j[k] for k in ['blocked','missing','requested','contact_count_ge100','reachable','vol_mm3']})
 d['D40O_to_ang2_mm2']=sum(x[2]for x in j['contacts'] if x[:2]==['D40O','A02'])
 d['largest_min_gap_mm']=min([0.]+[max(x[2][0],x[3][0]) for x in j['blocked']])
 return d
out={}
out['A01']=record(A,load('baseline_check'),21/47)
out['A02']=record(done,load('reopen_check'),21/47)
for key in ['pinched','retuned','head']:
 with tempfile.TemporaryDirectory()as tmp:
  for step in [['prepare.py'],['order.py','stock.json']]:
   subprocess.run([sys.executable,str(here/step[0])]+step[1:],cwd=tmp,env=dict(os.environ,WANFO_TRIAL=key),check=True,stdout=subprocess.PIPE)
  out[key]=record(json.loads((Path(tmp)/'stock.json').read_text()),json.loads((Path(tmp)/'stock_check.json').read_text()),21/47 if key=='head' else 21*F/703)
def solid(k,pts=None):
 a=m.Manifold(m.Mesh64(np.array(pts if pts is not None else done[k]['v'],float,order='C'),np.array(done[k]['f'],np.uint64,order='C')))
 assert a.status()==m.Error.NoError
 return a
o=mesh(done,'L01')[:,1].min()
origin=np.array([0,o,68.])
C=np.array([0.,-53,89.])
base={k:solid(k) for k in done if k!='A02'}
tests=[]
for k in [0.,.5,1.]:
 x=brentq(lambda t:(C[1]-o)*sin(t)+21*cos(t)-21-k,0,.1)
 M=np.array([[1,0,0],[0,cos(x),-sin(x)],[0,sin(x),cos(x)]])
 b=solid('A02',(mesh(done,'A02')-origin)@M.T+origin)
 v={key:float((b^a).volume()*F**3)for key,a in base.items()}
 delta=((C-origin)@M.T+origin-C)*F
 assert abs(delta[2]-k*F)<1.e-6
 tests.append(dict(C_mm=delta.tolist(),angle_deg=degrees(x),clashes_mm3={key:round(e,3) for key,e in v.items() if e>10},max_mm3=max(v.values())))
q=project([r[1]for r in marks],Q['params']);targets=np.array([r[2]for r in marks])
rms=lambda a:np.mean((a*a).sum(axis=-1))**.5
camera={'fit_landmarks':[dict(name=r[0],xy=t.tolist(),pred=p.tolist(),px=np.linalg.norm(t-p))for r,t,p in zip(marks,targets,q)],'rms_px':rms(q-targets)}
# Distinct, unused in fitting. Use near-side, lowest tip on all three objects.
for j,a in [('A01',A),('A02',done)]:
 items=[]
 for idx,(key,observed) in enumerate(zip(['A01','A02','Y01'],[[354,614],[151,561],[104,349]])):
  v=mesh(a,key);v=v[(v[:,1]<v[:,1].min()+1.1)&(v[:,0]>0)];point=v[v[:,2].argmin()]
  uv=project(point,Q['params'])
  items.append(dict(part=labs[idx],feature=point.tolist(),target=observed,pred=uv.tolist(),px=np.linalg.norm(uv-observed)))
 camera[j]=dict(other_landmarks=items,rms_px=np.mean([r['px']**2 for r in items])**.5)
result=dict(branch=out,C_axis_YZ_fen=origin[1:].tolist(),C_tests=tests,camera=camera)
Path('trials.json').write_text(json.dumps(result,indent=1,ensure_ascii=False))
for k,d in out.items():
 print(k,d['tips'],d['diff_L'],d['ledge_mm'],d['contact_count_ge100'],d['largest_min_gap_mm'],d['vol_mm3'])
print(tests)
print(camera['rms_px'],camera['A01']['rms_px'],camera['A02']['rms_px'])
assert len(tests[0]['clashes_mm3'])==0 and all(t['clashes_mm3'] for t in tests[1:])
assert abs(out['A02']['diff_L'][1]) < abs(out['A01']['diff_L'][1]) and abs(out['head']['diff_L'][0]) > abs(out['A01']['diff_L'][0])
