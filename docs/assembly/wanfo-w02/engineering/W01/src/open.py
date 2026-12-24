import bpy,json,hashlib
from pathlib import Path
s=bpy.context.scene;bpy.context.window.view_layer=s.view_layers[0];s.view_layers[0].update()
B=json.load(open("prior/A14/actual.json")); S=json.load(open("R02/work/base_fingerprints.json"));obs={o['ID']:o for o in s.objects if o.type=='MESH'}
assert len(obs)==1695 and set(obs)==set(B)==set(S)
out={}
for k,o in obs.items():
 a={'mesh':[[float(v) for v in q.co]for q in o.data.vertices],'faces':[list(p.vertices)for p in o.data.polygons],'matrix':[list(r)for r in o.matrix_world],'properties':{k:str(o[k])for k in o.keys()},'materials':[m.name for m in o.data.materials]}
 assert hashlib.sha256(json.dumps(a,sort_keys=True).encode()).hexdigest()==S[k]
 assert [list(o.matrix_world@v.co) for v in o.data.vertices]==B[k]['v'] and a['faces']==B[k]['f']
 if k.startswith('NW_') or k.endswith(('_BA1','_BA2')):out[k]=a['properties']
Path('W01/data/properties.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
print('1695 ORIGINAL MESHES AND SIGNATURES VERIFIED',out['NW_BA1'],out['NW_BA2'])
