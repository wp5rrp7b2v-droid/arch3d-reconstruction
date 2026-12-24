import json, pathlib, math,sys
from copy import deepcopy
P=pathlib.Path
B=json.load(open('../../prior/A14/actual.json'))
old=json.load(open('../../prior/A15R01/pair.json'))
assert len(B)==1695 and all(old[k]==B[k] for k in B)
F=15.3
def clip(poly,x):
    out=[]
    for a,b in zip(poly,poly[1:]+poly[:1]):
        ai=a[0]<=x;bi=b[0]<=x
        if ai:out.append(a)
        if ai!=bi:
            t=(x-a[0])/(b[0]-a[0])
            out.append([x,a[1]+(b[1]-a[1])*t])
    return out
def gauge(k,core=False,cut=False):
    d=deepcopy(old[k]);p=[v[:2] for v in d['v'][:4]];z0=d['v'][0][2];z1=d['v'][4][2]
    if cut:p=clip(p,-159.5)
    if core:z0+=3.7/F;z1-=3.7/F
    # polygon orientation from R01 unchanged: CCW
    assert sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(p,p[1:]+p[:1]))>0
    n=len(p);v=[[x,y,z] for z in (z0,z1) for x,y in p]
    f=[[0,i+1,i] for i in range(1,n-1)]+[[n,n+i,n+i+1] for i in range(1,n-1)]
    for i in range(n):
        j=(i+1)%n;f.extend([[i,j,n+j],[i,n+j,n+i]])
    d.update(v=v,f=f,z_bottom=z0,height_mm=(z1-z0)*F,name=('下' if 'LOWER' in k else '上')+'斜乳栿·'+('双面缩减诊断' if core else '端界诊断'),
        ref='A1 PDF p83/84/290/300/301/343；A2 PDF p24。投影仅支持内侧梁外侧边界。',
        note='仅诊断，不是历史榫口。'+('相对R01两平面各移3.7mm，过量删去以检验小差值能否消干涉；不声称真实槽深。' if core else '')+('X≤-159.5仅为固定旧梁外界截断；非真实连接面。' if cut else ''))
    return d
tag=sys.argv[1];D=dict(B)
D['A15R02_LOWER_GAUGE']=gauge('A15R01_LOWER_GAUGE',core=tag=='core',cut=True)
if tag=='core':D['A15R02_UPPER_GAUGE']=gauge('A15R01_UPPER_GAUGE',core=True)
P(tag+'.json').write_text(json.dumps(D,ensure_ascii=False))
print('SHAPE_GENERATED',tag,len(D))
