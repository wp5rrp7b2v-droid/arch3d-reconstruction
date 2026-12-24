import json, math, shapely as s
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
D=Path('W02/data');P=Path('W02/fig')
bg='#F6F3EC';ink='#152F36';mut='#52676B';line='#C7D0CC';teal='#16786D';navy='#295981';amb='#B66424';red='#B12F2D';gray='#B7C4C6';pale='#F6DEB7';light='#DAEDE8'
@lru_cache(None)
def font(n,b):return ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-'+('Bold' if b else 'Regular')+'.ttc',n,index=2)
def txt(x,y,t,n=28,c=ink,b=False,anc='lt'):
 d.text((x,y),t,font=font(n,b),anchor=anc,fill=c)
def rect(x,y,w,h,c='white'):d.rectangle((x,y,x+w,y+h),fill=c)
def new(title,sub):
 global im,d
 im=Image.new('RGB',(1800,1340),bg);d=ImageDraw.Draw(im)
 txt(50,36,title,48,ink,True);txt(52,111,sub,28,mut)
 rect(50,166,1700,3,ink)
def save(num,f):
 rect(50,1258,1700,2,line);txt(52,1283,f,23,mut);im.save(P/('Wanfo_W02_0'+str(num)+'.png'))
def key(x,y,c,t):
 rect(x,y,28,28,c);txt(x+40,y,t,26)
def polys(g):
 if g.geom_type=='Polygon' and not g.is_empty:yield g
 elif hasattr(g,'geoms'):
  for q in g.geoms:yield from polys(q)
def draw(g,fn,col,edge=ink,width=2):
 for p in polys(g):
  xy=[fn(*v)for v in p.exterior.coords];d.polygon(xy,fill=col);d.line(xy,fill=edge,width=width)
  for r in p.interiors:d.polygon([fn(*v)for v in r.coords],fill='white')
def lookup(n):return {k:s.from_geojson(v)for k,v in json.load(open(D/(n+'.json'))).items()}
def crop(n,x,y,w,h):
 a=Image.open('W02/ref/'+n+'.png');r=min(w/a.width,h/a.height);a=a.resize((round(r*a.width),round(r*a.height)),Image.Resampling.LANCZOS)
 x+=(w-a.width)//2;y+=(h-a.height)//2;im.paste(a,(x,y));return lambda u,v:(round(x+r*u),round(y+r*v))
new('万佛殿   /   W02     测绘能确定下斜乳栿的哪些位置？','原图可核对走向、截面和槽口迹象。西北角入斗处的底标高、梁端和槽深仍无直接尺寸。')
txt(52,201,'01    仰视平面中的斜材',32,ink,True);txt(933,201,'02    斜乳栿入斗栱处',32,ink,True)
f=crop('plan09',50,262,833,695)
x,y=f(320,335);d.ellipse((x-49,y-49,x+49,y+49),outline=red,width=5)
d.line([(x+34,y-34),(x+104,y-104),(x+225,y-104)],fill=red,width=4)
rect(x+94,y-148,176,39,'white');txt(x+103,y-143,'里转交会区',27,red,True)
crop('photo42',930,262,822,553)
txt(933,842,'图 2-42 原图蓝圈可辨局部槽口。',28,ink,True)
txt(933,893,'图注未标西北角，不能按照片比例反算暗口。',26,mut)
txt(53,977,'图纸 09  ·  红圈为模型交会区的近似投影',26,mut)
rect(50,1046,1700,180,'white');crop('table',62,1050,770,172)
txt(862,1068,'03    内西北缝实测表    /    高 × 宽',28,ink,True)
txt(862,1123,'下材 325 × 188 mm      上材 325 × 186 mm',30,teal,True)
txt(862,1180,'最大厚分别为 204、200 mm，表中没有梁底标高。',25,mut)
save(1,'资料  /  刘畅等《山西平遥镇国寺万佛殿与天王殿精细测绘报告》PDF 第 290、84、343 页局部。仰视图沿用项目方位解释。')
G=lookup('profiles');H=lookup('station');L='A15R01_LOWER_GAUGE';r=math.sqrt(2)
new('万佛殿   /   W02     交会处没有容纳整根下斜乳栿的空间','西北角柱心向殿内约 1,039 mm 处，原模型有 9 件木构件连续叠合。红色表示与试装梁重叠的部分。')
txt(52,202,'沿下斜乳栿中心线纵剖',33,ink,True);txt(1110,202,'A 处横剖    /    梁宽 188 mm',32,ink,True)
rect(50,270,1015,733);rect(1108,270,642,733)
fn=lambda x,z:(round(944+x*7.78),round(941-(z-31)*7.78))
clip=s.box(-104,31,12,111)
names=['三向交斗','北檐瓜子栱','西山瓜子栱','交互斗','北檐慢栱','西山慢栱','交互斗','北檐里转枋','西山里转枋']
palette=['#A1B6C1','#90ABBE','#6A91A8','#BAC8D1','#90ABBE','#6A91A8','#BAC8D1','#9AAEB6','#778E9B']
for z in [37,51,58,79,96,105]:
 x,y=fn(-104,z);txt(110,y,str(z),22,mut,False,'rm');d.line((x,y,1040,y),fill=line,width=2)
txt(80,317,'Z',24,mut,True)
draw(G[L].intersection(clip),fn,pale,amb,3)
old=s.Polygon()
for k,g in G.items():
 if k in (L,'NW_BA1'):continue
 old=old.union(g);draw(g.intersection(clip),fn,teal if k=='NW_B2' else '#B4C6CF',ink,2)
draw(old.intersection(G[L]).intersection(clip),fn,'#D5634E',red,2)
for k,g in G.items():
 if k not in (L,'NW_BA1'):draw(g.intersection(clip),fn,None,ink,2)
for t,name,z in [(-48,'A',51),(-24,'B',58)]:
 x,y=fn(t*r,z)
 for a in range(331,924,16):d.line((x,a,x,a+8),fill=ink,width=2)
 d.ellipse((x-22,281,x+22,325),fill=ink);txt(x,302,name,26,'white',True,'mm')
 d.ellipse((x-7,y-7,x+7,y+7),fill='white',outline=ink,width=3)
 txt(x,949,'Z = '+str(z),25,teal,True,'mt')
txt(229,648,'试装梁',27,'#90491F',True,'mm');txt(660,813,'二跳斜华栱',25,'white',True,'mm')
txt(149,292,'← 殿内',24,mut);txt(1014,292,'角柱中心 →',23,mut,False,'rt')
hh=lambda u,z:(round(1305+u*11.65),round(949-(z-51)*11.65))
for i,(k,g) in enumerate(sorted(H.items(),key=lambda kv:kv[1].bounds[1])):
 draw(g,hh,palette[i]);l,b,w,t=g.bounds
 draw(g.intersection(s.box(-7,58,7,58+325/15.3)),hh,'#D5634E',red,2)
 txt(1214,hh(0,b)[1],('%g'%b),22,mut,False,'rm')
 txt(1410,hh(0,(b+t)/2)[1],names[i],24,ink,True,'lm')
 txt(1720,hh(0,(b+t)/2)[1],k.replace('NW_',''),22,mut,False,'rm')
txt(1214,hh(0,105)[1],'105',22,mut,False,'rm')
txt(1149,295,'Z',22,mut,True);txt(1719,293,'构件编号省略 NW_',20,mut,False,'rt')
key(54,1039,teal,'华栱');key(244,1039,'#B4C6CF','其他旧件');key(485,1039,pale,'下斜乳栿试装范围');key(818,1039,'#D5634E','穿透')
txt(1110,1032,'Z = 51 至 105    /    净空为零',31,red,True)
txt(53,1110,'A 处华栱顶为 51 分。B 处靠近角柱，华栱顶才达到 58 分。',32,ink,True)
txt(53,1181,'两处相差 107.1 mm。R01 取全件最高点作为梁底，不能据此确定交会处的实际承托关系。',28,mut)
save(2,'A14 实体网格局部剖切  /  仅显示相关构件，省略斜昂等。A、B 距柱心分别为 1038.6、519.3 mm。Z 为模型标高，1 分 = 15.3 mm。')
new('万佛殿   /   W02     梁端退到哪里才不碰？','保留西侧六椽栿的端界，令下材底为 Z = 58。从殿内向角柱推进，梁还未到华栱承面就先撞到里转铺作。')
txt(50,202,'梁底平面投影    /    只画靠近角柱的一段',33,ink,True)
rect(50,270,1700,445)
A=lookup('plan');clip=s.box(-114,-7,1,7)
fn=lambda x,y:(round(1670+x*13.32),round(475-y*13.32))
draw(A['full'].intersection(clip),fn,'#F8E3D2',amb,3)
draw(A['stop'].intersection(clip),fn,navy)
draw(A['seat'],fn,teal);draw(A['seat2'],fn,gray)
xp=fn(-56.25*r,0)[0];xq=fn(-39.33795166015625*r,0)[0]
for x,c in [(xp,red),(xq,teal)]:d.line((x,353,x,612),fill=c,width=4)
txt(xp-15,310,'距柱心 1,217 mm  ·  避碰止点',27,red,True,'rt')
txt(xq+12,310,'距柱心 851 mm  ·  华栱承面起点',27,teal,True)
txt(355,472,'保留的梁段',30,'white',True,'mm');txt(1241,472,'华栱顶面与梁底重合区',27,'white',True,'mm')
txt((xp+xq)//2,472,'相隔 366 mm',27,red,True,'mm')
txt(151,642,'← 朝殿内',27,mut);txt(1660,642,'角柱中心 →',27,mut,False,'rt')
txt(866,639,'绿、灰为原梁底与栱、斗的重合区，均在退让段内。',24,mut,False,'mt')
txt(53,761,'调整梁底后的实体检验',32,ink,True)
rows=[('梁底 Z（分）','穿透旧件','扣除交体后','梁底重合对象数'),('51','9 件','断为 2 段','3'),('54','13 件','断为 2 段','1'),('58','13 件','断为 2 段','2'),('64.758¹','12 件','断为 2 段','0'),('58 退至止点','0 件','保留 1 段','0')]
for i,row in enumerate(rows):
 yy=827+60*i;rect(50,yy,977,58,ink if not i else light if i==5 else 'white')
 for j,(x,st) in enumerate(zip((174,405,620,884),row)):txt(x,yy+28,st,25,'white' if not i else red if (i==5 and j==3) else ink,not i or i==5,'mm')
txt(1076,761,'为什么零穿透仍不合格？',32,red,True)
for i,st in enumerate(['退让后，整根梁底没有水平接触面。','朝角柱的端面也没有贴合旧件。','','另一端与六椽栿侧面贴合约 24,948 mm²，','仅凭竖直接触，无法证明下承或榫接。','','表中重合对象只计几何接触，','有穿透时不能据此认定承托成立。']):
 if st:txt(1078,830+46*i,st,27,ink if i<5 else mut,i<2)
save(3,'¹ 取六椽栿顶高 86 分减去 325 mm 梁高，作为齐顶对照。止点按原位首次发生体积相交的边界计算，未据此改变任何原件。')
