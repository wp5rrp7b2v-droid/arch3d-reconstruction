import json, math, glob, fitz,shapely as s
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
D=Path('W01/data');P=Path('W01/fig')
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
 rect(50,1258,1700,2,line);txt(52,1283,f,23,mut);im.save(P/('Wanfo_W01_0'+str(num)+'.png'))
def key(x,y,c,t):
 rect(x,y,28,28,c);txt(x+40,y,t,26)
def source(n,box,x,y,w,h):
 page=pdf[n-1];W,H=page.rect.width,page.rect.height
 clip=fitz.Rect(box[0]*W,box[1]*H,box[2]*W,box[3]*H);z=min(w/clip.width,h/clip.height)
 pix=page.get_pixmap(matrix=fitz.Matrix(z,z),clip=clip);a=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
 rect(x,y,w,h);im.paste(a,(x+(w-a.width)//2,y+(h-a.height)//2))
def polys(g):
 if g.geom_type=='Polygon' and not g.is_empty:yield g
 elif hasattr(g,'geoms'):
  for q in g.geoms:yield from polys(q)
def draw(g,fn,col,edge=ink,width=2):
 for p in polys(g):
  xy=[fn(*v)for v in p.exterior.coords];d.polygon(xy,fill=col);d.line(xy,fill=edge,width=width)
  for r in p.interiors:d.polygon([fn(*v)for v in r.coords],fill='white')
def lookup(n):return {k:s.from_geojson(v)for k,v in json.load(open(D/(n+'.json'))).items()}
G=lookup('profiles');K=['NW_BA1','NW_BA2'];L='A15R01_LOWER_GAUGE';U='A15R01_UPPER_GAUGE'
pdf=fitz.open(glob.glob('recovered/*/山*pdf')[0])
new('万佛殿   /   W01     西北角斜昂的形制依据','实测资料支持外挑与斜率的核对。内尾长度来自早期试配，仍缺西北角实测端点。')
txt(52,200,'测绘图中的斜度推算',32,ink,True);txt(928,200,'西北角左侧点云剖面',32,ink,True)
source(78,(.15,.492,.83,.78),50,255,825,406)
source(341,(.143,.637,.94,.949),925,255,825,406)
txt(52,689,'图 2-35   斜向平出约 66.5 分，升高 21 分。',26,mut);txt(926,689,'附件 1-5   西北角-L，图中未标出斜昂内端。',26,mut)
rect(50,751,1700,402)
for x,t in [(80,'原模型实切'),(470,'昂身斜角'),(805,'指定处截高'),(1240,'柱心向内水平投影')]:txt(x,781,t,27,mut,True)
for i,k in enumerate(K):
 a=json.load(open(D/'tails.json'))[k];y=849+93*i
 rect(80,y-16,1630,2,line)
 for x,t in [(80,['斜头昂  BA1','斜二昂  BA2'][i]),(470,'%.2f°'%a['angle_deg']),(805,'%.1f 分'%a['h32']),(1240,'%.1f mm'%a['run_in_mm'])]:txt(x,y,t,32,[teal,navy][i],True)
txt(80,1042,'截高在柱心向外单轴投影 32 分处量取，与表 2-37 推定值相符。内伸沿 45° 平面轴量取。',26)
txt(80,1096,'A06 东南角模板与西北角两昂归一后，顶点位置最大偏差小于 0.001 mm。',26,mut)
txt(50,1189,'两昂内端最高均为 Z = 120 分，来自模板限高。外部轮廓吻合不能验证内尾。',30,red,True)
save(1,'《精细测绘报告》PDF 第 78、79、341 页  |  A06 upper.py、A13 build.py  |  A14 实际网格  |  1 分 = 15.3 mm')
new('万佛殿   /   W01     沿西北角 45° 轴剖开','左侧通往殿内，右侧朝向檐外。A14 原网格与 R01 试件共用原坐标，图中仅显示相关构件。')
for x,c,t in [(55,teal,'头昂'),(262,navy,'二昂'),(470,gray,'其余旧件'),(772,pale,'斜乳栿试件'),(1150,red,'试件与旧件重叠')]:key(x,202,c,t)
rect(50,260,1700,706)
# Same scale for horizontal diagonal run and vertical
def pos(x,z):return 810+x*5.65,919-(z-35)*5.65
box=s.box(-118,32,164,137)
for z in [40,60,80,100,120]:
 y=pos(0,z)[1];d.line((111,y,1729,y),fill='#E4EAE7',width=2);txt(119,y,str(z),20,mut,False,'rm')
for k in [L,U]:draw(G[k].intersection(box),pos,pale,amb,3)
for k in list(G):
 if k in [L,U,'NW_BY','W_B01']:continue
 a=G[k].intersection(box);draw(a,pos,teal if k==K[0] else navy if k==K[1] else gray,'#344F54')
 for j in [L,U]:draw(a.intersection(G[j]),pos,red,'#742923')
for t,tag in [(-48,'A'),(-24,'B'),(0,'柱心')]:
 x=pos(t*math.sqrt(2),0)[0]
 for yy in range(337,929,18):d.line((x,yy,x,yy+9),fill=ink,width=3)
 txt(x,281,tag,30,ink,True,'mt')
for k,t in [(L,'下斜乳栿'),(U,'上斜乳栿')]:txt(200,pos(0,G[k].centroid.y)[1],t,26,ink,True,'mm')
txt(160,919,'← 殿内',26,mut,True);txt(1507,919,'檐外 →',26,mut,True)
txt(53,1008,'A   距柱心 1,039 mm',32,ink,True);txt(935,1008,'B   距柱心 519 mm',32,ink,True)
txt(54,1070,'下材试件与里转栱、斗占用同一空间。',28)
txt(935,1070,'上材试件与两根斜昂内尾同时重叠。',28)
txt(54,1120,'此处下材的冲突与双昂无关。',28,red,True)
txt(935,1120,'上材还有 9 对涉及其他旧件的穿透。',28,red,True)
txt(52,1192,'纵剖只显示轴线上的重叠，完整宽度见横剖图。剖面左侧截短，竖向刻度为模型标高（分）。',25,mut)
save(2,'A14 与 A15-R01 重开网格的等比例局部纵剖  |  试件标高、端形、槽口未获实证  |  A、B 距离沿水平斜轴量取')
new('万佛殿   /   W01     两处横剖揭示不同的阻挡','从檐外向殿内看，截取与斜乳栿垂直的平面。框内只画落在 R01 试件截面内的旧件。')
for x,t,sub in [(50,'A   下斜乳栿截面','距角柱中心 1,039 mm  ·  188 × 325 mm'),(927,'B   上斜乳栿截面','距角柱中心 519 mm  ·  186 × 325 mm')]:
 rect(x,208,823,801);txt(x+33,246,t,33,ink,True);txt(x+33,312,sub,26,mut)
for i,(f,x) in enumerate([('LOWER-48',94),('UPPER-24',968)]):
 q=lookup(f);g=q['stock'];x1,y1,x2,y2=g.bounds
 def pos(u,z):return x+(u-x1)*25,940-(z-y1)*25
 draw(g,pos,pale)
 cols={'NW_R1X':'#A24A37','NW_R1Y':'#CA7951','NW_I3B':'#6A596E','NW_R2X':'#42596F','NW_BA1':teal,'NW_BA2':navy}
 for k in cols:
  if k not in q:continue
  p=q[k];draw(p,pos,cols[k],ink)
  yy=pos(0,p.centroid.y)[1];xx=pos(x2,0)[0]
  d.line((xx-20,yy,xx+40,yy),fill=ink,width=2)
  label={'NW_R1X':'北檐里转瓜子栱','NW_R1Y':'西山里转瓜子栱','NW_I3B':'交互斗','NW_R2X':'北檐里转慢栱','NW_BA1':'斜头昂内尾','NW_BA2':'斜二昂内尾'}[k]
  txt(xx+55,yy-30,label,26,ink,True);txt(xx+55,yy+8,k,23,mut)
 if i:txt(x+345,423,'浅色为剩余空间',23,amb,True)
txt(55,1044,'剩余截面积  0 mm²',36,red,True);txt(928,1044,'剩余截面积约  14,198 mm²',35,ink,True)
txt(55,1112,'扣除旧件后，下材分成两块，无法贯通。',28)
txt(928,1112,'两昂占约 76.5%，余量分散于顶面和两侧。',27)
txt(55,1187,'不能靠削薄下材或只改昂尾解决两处问题。截面积只反映几何占用，无法据此确认榫卯或承载能力。',27,red,True)
save(3,'A14 原网格 × A15-R01 试件  |  三角面切线与 Manifold3D 切片分别复核  |  两图同尺度  |  仅供接口诊断')
