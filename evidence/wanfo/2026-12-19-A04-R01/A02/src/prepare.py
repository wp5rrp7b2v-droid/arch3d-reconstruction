# Run in a clean directory with form.py
from form import *
import hashlib
lay()
assert len(set(critical))==len(critical)
rows={}
for k,p in pieces.items():
 a=p.to_mesh64()
 v=a.vert_properties[:,:3]
 f=a.tri_verts
 assert len(v)==len(set(map(tuple,v)))
 rows[k]=dict(**db[k],v=v.tolist(),f=f.tolist())
rows['F04']['parents'].append('Y02')
Path('stock.json').write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':')))
print('frozen mesh',hashlib.sha256(Path('stock.json').read_bytes()).hexdigest(),len(rows),len(critical))
