"""Compare like-for-like side silhouettes on plate 19. Schematic reference, not physical truth."""
import numpy as np,json,shapely as sh
from PIL import Image
from pathlib import Path
from scipy.ndimage import distance_transform_edt,binary_erosion
from shapely.geometry import box
T=json.load(open('reopen.json'))
source=np.array(Image.open('../refs/side19.png').convert('L'))
# Scale from two opposing axis centers x=119,512 at ±48 fen. Center at the bottom cap y=516.5.
s=(512-119)/96;ox=(119+512)/2;oy=516.5+26*s
def points(k):
 p=T[k];v=np.array(p['v']);v[:,1]=700-v[:,1];t=v[np.array(p['f'],int)]
 poly=sh.polygons(t[:,:,1:])
 return sh.union_all(poly[sh.area(poly)>1.e-7],grid_size=.0001)
# Keep infill parts only. Trim continuous rails to local continuation shown on plate 19.
# X_NF01, X_NF05 have end notches but a full-height field in this side projection.
ids=[k for k in T if k.startswith('NI_') and k!='NI_P']+['X_NF%02d'%i for i in range(1,7)]
g=sh.union_all([points(k) for k in ids],grid_size=.0001)
assert g.is_valid
ref=source<198
Y,X=np.indices(source.shape)
def mask(dx,dy):return sh.contains_xy(g,(X+.5-ox-dx)/s,(oy+dy-Y-.5)/s)
def ratio(x,y):return float((x&y).sum()/(x|y).sum())
a=mask(0,0)
def edge(q):return q & ~binary_erosion(q)
u,v=edge(a),edge(ref)
q=np.r_[distance_transform_edt(~u)[v],distance_transform_edt(~v)[u]]
paths=[list(w.coords) for w in sh.get_parts(sh.boundary(g))]
out=dict(input=ids,origin=[ox,oy],scale=s,threshold=198,intersection_over_union=ratio(a,ref),p95_border_px=float(np.quantile(q,.95)),max_border_px=float(q.max()),mask_count=int(a.sum()),ref_count=int(ref.sum()),threshold_sensitivity={t:ratio(source<t,a)for t in [150,175,220]},paths=paths)
print({k:v for k,v in out.items() if k not in ['paths','input']})
Path('outline_check.json').write_text(json.dumps(out,indent=1))
