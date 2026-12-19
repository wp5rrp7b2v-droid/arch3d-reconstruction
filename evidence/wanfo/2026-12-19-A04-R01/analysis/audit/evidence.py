from summary import *
from collections import Counter
import json
rt=[]
def cat(a,b):
 k=set([kind(a),kind(b)])
 if any(D[n].get('approval')=='D-285' for n in [a,b]):return '保留局部与整殿临时梁'
 if k=={'PURLIN','rafter'}:return '七条临时槫与椽段'
 if any(n.startswith('TMP_')for n in [a,b]): return '门窗、墙板与柱'
 if k.intersection({'PURLIN','rafter','hip','hip decoration','edge'}):return '其余椽段、斜脊与屋面邻件'
 if any(n.startswith('V003_INFILL_')for n in [a,b]):return '补间铺作与邻件'
 if any(n.startswith(('C02_CORNER','V003_TOU_ANG','V003_ER_ANG','V003_HUA')) for n in [a,b]):return '柱头及转角铺作与邻件'
 return '其余梁架与支托'
for a,b,x,y,z,z1,z2 in rr:
    rt.append([cat(a,b),a,b,round(x,6),round(y,6),z1,z2,round(z,3)])
group=Counter(q[0] for q in rt)
print(group);assert sum(group.values())==713
e={'模型':'WANFO_V003_C02_FULL.glb','SHA256':hashlib.sha256(data).hexdigest(),'单位':'毫米，Blender 世界坐标，Z 轴向上。','用途':'只读筛查。连通统计包括相交和接触，不等于有效装配。屋面薄壳参与连通检查，不参与实体重叠取样。','组号说明':'1 柱架组，2 屋顶组，3 至 8 南北补间下部，9 至 12 孤立的平梁支托。','网格分组':{n:int(U[i])+1 for i,n in enumerate(names)},'重叠列名':['归类','网格甲','网格乙','X','Y','甲的Z范围','乙的Z范围','测线竖向重叠'],'说明':'每对保留一个经另一算法复核的取样点，竖直重叠大于 1 mm。坐标作展示舍入。非最大穿透深度，亦非独立错误数。','取样分类':dict(group),'明细':rt}
Path('audit/mesh.json').write_text(json.dumps(e,ensure_ascii=False,indent=1))
