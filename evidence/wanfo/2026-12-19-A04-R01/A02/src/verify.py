"""Integrity tests for read-back meshes, IDs, inspection file and audit tables."""
from pathlib import Path
import csv,json,hashlib,numpy as np
T=json.load(open('reopen.json'));J=json.load(open('reopen_check.json'))
a=json.load(open('stock.json'));r=json.load(open('stock_check.json'))
assert len(a)==len(T)==70
for result in J,r:
 assert not (result['blocked'] or result['missing'])
 assert result['sha256']==hashlib.sha256(Path(result['source']).read_bytes()).hexdigest()
 assert result['reachable']==len(a)
assert J['order']==r['order']
diff=[];nf=0
for k in T:
 assert T[k]['f']==a[k]['f']
 nf+=len(T[k]['f'])
 diff.append(np.max(np.linalg.norm(np.array(T[k]['v'])-np.array(a[k]['v']),axis=1))*15.3)
assert max(diff)<.1
def get(f):
 return next(p for p in (Path(f),Path('..')/f,Path('../audit')/f) if p.exists())
v=get('Wanfo_A02_View.html').read_text().split('let data=',1)[1]
d,cut=json.JSONDecoder().raw_decode(v)
for i,(q,k) in enumerate(zip(d,J['order'],strict=True)):
 assert q.pop('id')==k
 assert q==T[k]
def rows(f):return list(csv.reader(get(f+'.csv').read_text(encoding='utf-8-sig').splitlines()))[1:]
assert [x[1] for x in rows('components')]==J['order']
assert len(rows('interfaces'))==J['contact_count_ge100']
assert all(J['order'].index(u)<J['order'].index(v) for u,v,*_ in rows('interfaces'))
assert len(rows('comparison'))==31 and len([z for z in rows('comparison') if z[-1]=='超限'])==0
assert len(rows('anchors'))==10
print('Objects',len(T),'faces',nf,'largest vertex drift (mm)',max(diff))
print('Contact pairs',len(rows('interfaces')),'intentional',J['requested'])
print('Identity, order, dimensions, mesh topology and viewer payload verified.')
from PIL import Image
from io import BytesIO
import base64,re,fitz
v=get('Wanfo_A02_View.html').read_text()
old,_=json.JSONDecoder().raw_decode(v.split(',old=',1)[1])
hist=json.load(open('baseline.json'))
assert len(old)==len(hist)==70
for q,k in zip(old,J['order'],strict=True):
 assert q.pop('id')==k and q==hist[k]
assert {(x[0],x[1])for x in J['contacts'] if x[2]>=100}=={(x[0],x[1]) for x in json.load(open('baseline_check.json'))['contacts']if x[2]>=100}
assert sum(1 for k in T if T[k]['v']!=hist[k]['v'])==22
assert len(rows('shoulder'))==24
assert np.ptp(np.array(T['D20S']['v'])[:,1])==17
assert 3.5<=J['vol_mm3']<4 and r['vol_mm3']<.01
w=json.load(open('trials.json'))
assert [len(x['clashes_mm3']) for x in w['C_tests']]==[0,8,7]
assert abs(w['branch']['A02']['outer_mm']-703)<.001
assert w['branch']['pinched']['blocked'][0][:2]==['A02','Y02']
assert w['branch']['retuned']['contact_count_ge100']==136
assert w['branch']['A02']['contact_count_ge100']==137
assert w['branch']['A02']['ledge_mm']>53.54
assert all(0<=q['discrepancy_px']<.01 for q in json.load(open('projection_check.json')))
ims=re.findall('src="data:image/png;base64,([^"]+)"',v)
assert len(ims)==3
testpix=lambda f:Image.open(f).convert('RGB').tobytes()
for raw,fn in zip(ims[:2],['A01Matched','Matched']):
 assert testpix(BytesIO(base64.b64decode(raw)))==testpix('../renders/'+fn+'.png')
for k in ['Front','Side','Assembly','Upper','Exploded']:
 f=Image.open('../renders/'+k+'.png');f.verify()
with fitz.open('../Wanfo_A02_Check.pdf')as d:
 assert len(d)==7 and len(d.get_toc())==7
 assert all(len(p.get_text())>=180 for p in d)
 assert fitz.Pixmap(d,d[0].get_images()[0][0]).samples==testpix(BytesIO(base64.b64decode(ims[-1])))
 for i,kind in [(0,'Compare'),(1,'Profile')]:
  pg=d[i];im=pg.get_pixmap(matrix=fitz.Matrix(1440/pg.rect.width,1440/pg.rect.width))
  assert im.samples==testpix('../Wanfo_A02_'+kind+'.png')
print('Verified both datasets, photo and render pixels, 7 report pages, projections and collision trials.')
