import json,numpy as np
from pathlib import Path
from PIL import Image
D=json.load(open('Wanfo_A04/src/reopen.json'))
C=json.load(open('Wanfo_A04/src/reopen_check.json'))
assert len(D)==719 and not C['missing'] and not C['blocked']
def bounds(k):
 v=np.array(D[k]['v']);return np.array([v.min(0),v.max(0)])
def zlo(k):return float(bounds(k)[0,2])
def ctr(k):return bounds(k).mean(0)
def fn(k):return float(ctr(k)[2])
roofs=['X_'+k for k in ['T02','UQ','VQ','MQ','NVQ','NUQ','NT02']]
F=15.3
for n in ['','N']:
 for s in ['W_','E_']:
  assert np.allclose(ctr(s+n+'P01')[:2],[145 if s=='E_' else -145,700 if n else 0])
 assert np.allclose(ctr(n+'I_D0')[:2],[0,700 if n else 0])
 assert [zlo('X_'+n+'F%02d'%i) for i in [1,2,3,6]]==[54,75,96,117]
assert np.allclose(np.diff([fn(k) for k in roofs]),[88,61,82,-82,-61,-88])
figs=json.load(open('Wanfo_A04/src/pick.json'))
figs['10']=[[[952.5,1284],[2526,1283]],[[740,1031],[1213,833],[1471,698],[1741,512],[2010,697],[2268,833],[2739,1030]]]
code=Path('Wanfo_A04/src/drawings.py').read_text()
# Use full scan data rather than cropped images, keeping the original two-point reference.
code=code[code.index('centres=[]'):code.index(' print(fi')].replace("Image.open('../refs/p%02d_%d.png'%(fi,i)).convert('L')","Image.open(str(281+fi)+'.png').crop((round(x0)-44,round(y0)-44,round(x0)+44,round(y0)+44))")
from scipy.ndimage import map_coordinates,gaussian_filter1d
from scipy.optimize import least_squares
T=D;purlins=[k[2:]for k in roofs]
exec(code)
# Axis intersections picked on black drawing, not the gray point cloud. Input rows in native scan pixels, south then north.
marks={10:[[1257,1163,1116,1069,1021],[1256,1162,1115,1068,1020]],11:[[1282,1179,1124,1069,1014],[1279,1176,1121,1066,1011]],12:[[1396,1286,1226,1166,1106],[1395,1286,1226,1166,1107]]}
for fi,r in sorted(res.items()):
 h=np.array(r['pillar_pixels']);sc=np.linalg.norm(h[1]-h[0])/700
 zz=(h[:,1,None]-np.array(marks[fi]))/sc
 target=np.array([12,54,75,96,117]);err=(target-zz)*F
 raw=-np.array(r['model_minus_drawing_px'])[:,1]*F/sc
 # Unadjusted fit. Test the measured level of the southern lower beam, without refitting to roof.
 test=raw-err[0,1]
 r.update(scale=sc,rows=marks[fi],fen=zz.tolist(),diff_mm=err.tolist(),roof_mm=raw.tolist(),offset_test_mm=test.tolist(),span_mm=float(np.ptp(raw)))
 print(fi,'Z',zz.round(2),'delta',err.round(1),'roof',raw.round(1),'mean',raw.mean().round(2),'test',test.round(1),'worst',round(max(abs(test)),2))
# Width of visible dou rows. This is a projection, not a count of 3D members.
rows={}
for n in ['','N']:
 g={}
 for k in D:
  if k.startswith(n+'I_D'):
   g.setdefault(int(zlo(k)),set()).add(float(ctr(k)[0]))
 rows[n+'I']={h:sorted(xs)for h,xs in sorted(g.items())}
assert rows['I']==rows['NI']
print(rows['I'])
# Front crop starts at 490,440. Sample in the straight upper portions of each dou.
strip={}
for name,im,x,iy in [('19',Image.open('front.png'),312,[120,220,302,390,471,554]),('13',Image.open('294.png'),1732,[856])]:
 a=np.asarray(im.convert('L'))
 for y in iy:
  if name=='19':
   band=a[y-1:y+2,:].mean(0)<160
   pts=np.flatnonzero(np.diff(np.r_[0,band*1,0])).reshape(-1,2)
   print(y,pts[pts[:,1]-pts[:,0]>30].tolist())
   strip[y]=pts[pts[:,1]-pts[:,0]>30].tolist()
  else:
   col=np.min(a[y-5:y+8,x-85:x+86],axis=0)
   print(np.where(col<175)[0]-85)
Path('review.json').write_text(json.dumps(dict(profiles=res,model_rows=rows,front19=strip),indent=2))
