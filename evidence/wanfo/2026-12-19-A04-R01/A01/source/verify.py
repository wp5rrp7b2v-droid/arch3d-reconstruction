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
v=get('Wanfo_A01_View.html').read_text().split('const data=',1)[1]
d,cut=json.JSONDecoder().raw_decode(v)
for i,(q,k) in enumerate(zip(d,J['order'],strict=True)):
 assert q.pop('id')==k
 assert q==T[k]
def rows(f):return list(csv.reader(get(f+'.csv').read_text(encoding='utf-8-sig').splitlines()))[1:]
assert [x[1] for x in rows('components')]==J['order']
assert len(rows('interfaces'))==J['contact_count_ge100']
assert all(J['order'].index(u)<J['order'].index(v) for u,v,*_ in rows('interfaces'))
assert len(rows('comparison'))==31 and len([z for z in rows('comparison') if z[-1]=='超限'])==2
assert len(rows('anchors'))==10
print('Objects',len(T),'faces',nf,'largest vertex drift (mm)',max(diff))
print('Contact pairs',len(rows('interfaces')),'intentional',J['requested'])
print('Identity, order, dimensions, mesh topology and viewer payload verified.')
