"""Compare dimensions taken from Blender export with the original project's published field measurements."""
import json, numpy as np,csv,hashlib,math
from pathlib import Path
T=json.load(open('reopen.json'))
J=json.load(open('reopen_check.json'))
F=15.3
assert J['sha256']==hashlib.sha256(Path('reopen.json').read_bytes()).hexdigest()
assert set(T)==set(J['order']) and not J['missing'] and not J['blocked']
assert len(T)==J['reachable']
def vertices(k):return np.array(T[k]['v'])
def extent(k,j):return np.ptp(vertices(k)[:,j])
def center(k,j=1):
 a=vertices(k)[:,j];return (a.min()+a.max())/2
def csvout(fn,names,rows):
 with open(fn+'.csv','w',encoding='utf-8-sig',newline='') as f:
  c=csv.writer(f);c.writerow(names.split('|'));c.writerows(rows)
csvout('components','装配序号|ID|构件|组别|X包络毫米|Y包络毫米|Z包络毫米|设计接触下件|依据|限制及假设',[[i,k,T[k]['name'],T[k]['tier'],*(f'{a*F:.3f}' for a in np.ptp(vertices(k),axis=0)),','.join(T[k]['parents']),T[k]['ref'],T[k]['note']]for i,k in enumerate(J['order'],1)])
csvout('interfaces','在下|在上|接触面竖向投影mm²|最小有向间距mm|指定接口|达到100mm²',[[l,h,a,d,'是' if t=='design' else '否','是' if a>=100 else '否']for l,h,a,d,t in J['contacts']])
V=[]
def add(obs,key,name,v,target,source='附件1-2',limit=1):
 val=v*F;err=(v-target)*F;delta=val-obs
 assert abs(err)<=.1
 V.append([source,key,name,round(target*F,3),round(val,3),round(err,6),obs,round(delta,3),round(limit*F,2),'超限' if abs(delta)>limit*F else '限内'])
m0,m1,m2=[center(k)for k in ('D00','G02S','L01')]
for lab,a,b in [('R',733,703),('L',734,700)]:
 add(a,'D00 → G02S',lab+' 第一二总出跳',m0-m1,48,'附件1-4')
 add(b,'G02S → L01',lab+' 第三四总出跳',m1-m2,703/F,'附件1-4')
 add(a+b,'D00 → L01',lab+' 合计（两项之和）',m0-m2,48+703/F,'附件1-4 计算',2)
for k,f,w,h,dim in [('H01',21,313,154,0),('H02',21,321,157,0),('G01',14,221,None,1),('M01',14,212,None,1),('G02S',14,212,158,1),('M02S',14,212,158,1),('L01',14,210,157,1)]:
 add(w,k,T[k]['name']+' 广',extent(k,2),f)
 if h is not None:add(h,k,T[k]['name']+' 厚',extent(k,dim),10)
t=21/47;c=math.hypot(1,t)
for k,target,obs in [('A01',20,279),('A02',15-3.5*t,189)]:
 v=vertices(k);r=v[:,2]-t*v[:,1]
 add(obs,k,T[k]['name']+' 斜身全广（法向）',np.ptp(r)/c,target/c)
 add(154,k,T[k]['name']+' 厚',extent(k,0),10)
 if k=='A01':
  top=r[np.abs(v[:,1]+80.3)<.0001].max()
  add(179,k,'头昂薄段斜广（假设在 Y=-80.3 分处，法向）',(top-r.min())/c,13.4/c)
add(1757,'T01','檐槫下替木 长',extent('T01',0),115,'表2-47')
add(148,'T01','檐槫下替木 广',extent('T01',2),10,'表2-47')
add(151,'T01','檐槫下替木 厚',extent('T01',1),10,'表2-47')
for k,a,l,o in [('G01','H01',65,422),('M01','H02',107,741),('G02S','A01',58,377),('M02S','A02',105,732),('L01','Y01',58,378)]:
 add(o,k+' / '+a,T[k]['name']+' 半露长（起算面假设）',(extent(k,0)-extent(a,0))/2,(l-10)/2,'附件1-3 换算')
csvout('comparison','原测绘报告|取样件|项目|目标mm|读回模型mm|建模误差mm|表列或换算值mm|模型减对照值mm|试验筛查限mm|结果',V)
print('Rows',len(V),'extreme differences',[k for k in V if k[-1]=='超限'],'Max design error',max(abs(k[5]) for k in V))
print(V[-6:])
print('Assembly order frozen vs readback',J['order']==json.load(open('stock_check.json'))['order'])
print('Min intended contact',min(r[2]for r in J['contacts'] if r[-1]=='design'))
# Independent graphical cross-check of a few landmarks on the book's ideal linework.
rows=[]
for desc,key,tag,field,observed in [('侧·檐槫轴','T02','y',1,394),('侧·第二跳外','G02S','y',1,523),('侧·第二跳里','G02N','y',1,789),('侧·头昂最外缘','A01','min',1,400),('侧·二昂最外缘','A02','min',1,334),('正·泥道瓜子栱左端','G01','min',0,320),('正·泥道慢栱左端','M01','min',0,200),('正·替木左端','T01','min',0,176),('正·栌斗左缘','D00','min',0,422),('正·栌斗右缘','D00','max',0,596)]:
 origin,scale=(656.3,149/54) if field==1 else (508,190/33)
 a=vertices(key)[:,field]
 x=({'min':a.min(),'max':a.max(),'y':center(key)})[tag]
 px=origin+scale*x
 rows.append([desc,key,round(x,3),round(px,2),observed,round((px-observed)/scale,3),'图2-83' if field else '图2-92'])
csvout('anchors','观察点|ID|模型坐标分|投影横坐标px|理想线近似读数px|模型减图读数分|来源',rows)
