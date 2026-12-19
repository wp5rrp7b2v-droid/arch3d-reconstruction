from summary import *
from indep import span
from evidence import cat
m=json.loads(Path('follow/mesh.json').read_text())
rows=rr+json.loads(Path('follow/added.json').read_text())+json.loads(Path('follow/edges.json').read_text())
assert len(rows)==len(set(tuple(sorted(x[:2])) for x in rows))==765
tally=[]
for a,b,x,y,z,e,f in rows:
 for n,s in [(a,e),(b,f)]:
    t=span(n,x,y)
    u=zcuts(n,x,y)
    assert len(t)==len(u) and len(t)%2==0 and np.allclose(t,u,atol=.003,rtol=0)
    assert any(np.allclose(t[k:k+2],s,atol=.003,rtol=0) for k in range(0,len(t),2))
 assert min(e[1],f[1])-max(e[0],f[0])>1
 tally.append([cat(a,b),a,b,round(x,7),round(y,7),e,f,round(z,4)])
print(Counter(r[0] for r in tally));assert sum(t[0]=='保留局部与整殿临时梁' for t in tally)==62
m['明细']=tally
m['取样分类']=dict(Counter(z[0]for z in tally))
m['方法']='首轮 11×11 测线 713 对。对剩余候选使用 61×61 测线，允许多个进出区间，增加 36 对。用凸包约束寻找狭窄重叠区，再用两种算法检验原网格，增加 16 对。每对取一条竖向重叠大于 1 毫米的测线。总数为检出下限，不是独立错误数。'
for item in m['补查']['临时短木']:
 n=item['名称'];c=item['唯一相交或接触网格']
 dx,dy=map(int,n.split('_')[-2:]);x,y,z=center(n)
 for t in [0.,90.]:
    xx=x+t*dx;yy=y+t*dy
    p=span(n,xx,yy);q=span(c,xx,yy)
    assert len(p)==len(q)==2
    assert np.allclose(p,zcuts(n,xx,yy),atol=.002,rtol=0) and np.allclose(q,zcuts(c,xx,yy),atol=.002,rtol=0)
    assert abs(p[0]-q[-1]-(36.364 if t==0 else -3.849))<.002
    if t==90:item['向外90毫米处取样']={'x':float(xx),'y':float(yy),'竖向重叠':round(q[-1]-p[0],4)}
Path('follow/mesh.json').write_text(json.dumps(m,ensure_ascii=False,indent=1))
