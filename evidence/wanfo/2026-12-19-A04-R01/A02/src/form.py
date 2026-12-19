"""Wanfo Hall · study of a single southern post bracket. Run with Python 3.12.
A02. R-calibrated local trial. Source script derived from A01 with local overrides.
All distances in fen, the report's interpreted design unit, 15.3 mm.
+X east (along facade), +Y north (into the hall), +Z up, origin post crown.
Reference numbers refer to Liu / Liao / Li: fine survey of Zhenguosi.
This is a testable reconstruction hypothesis, not a construction drawing.
No prior model, image tracing software or add-ons required.
"""
from pathlib import Path
from math import *
import json, itertools
import numpy as np
import manifold3d as m
from shapely import Polygon
from shapely.geometry.polygon import orient
M=m.Manifold
F=15.3
import os
# Physical working convention. A published span does not determine the original coordinate frame.
raw=703.0 # index R only
EXT=round((-48.0-raw/F)*65536)/65536  # common binary datum, avoid opposing single-precision rounding of a notch wall
TRIAL=os.environ.get('WANFO_TRIAL','local')
assert TRIAL in ('local','pinched','retuned','head')
s=21.0/47 if TRIAL in ('local','head') else 21.0/(raw/F)
tip2=315.0 # scan R, projected on the upper face from its outboard reference. Hypothesis.
tip1=630.0 if TRIAL=='head' else (92.4-56.5)*F*hypot(1,21/47)
Ctip=1/hypot(1,s)
T1Y=-56.5-tip1*Ctip/F
T2Y=EXT-5-(tip2/F-(15-3.5*s)*Ctip*s)*Ctip

rake=1346/(1454+1760)
def box(a,b,c,d,e,f):
 assert (b>a and d>c and f>e)
 return M.cube((b-a,d-c,f-e)).translate((a,c,e))
def cross(pts):
 pp=orient(Polygon(pts),1)
 if not pp.is_valid: raise ValueError(pts)
 return m.CrossSection(np.array(pp.exterior.coords)[:-1])
def prism(p,w,ax='y',off=0):
 q=M.extrude(cross(p),w).translate((0,0,-w/2))
 if ax=='y':return q.transform(((0,0,1,off),(1,0,0,0),(0,1,0,0)))
 if ax=='x':return q.transform(((1,0,0,0),(0,0,-1,off),(0,1,0,0)))
 return q.translate((0,0,off))
def hullrect(x,y,z,X,Y,Z):
 return M.hull_points(np.array([(i*xx/2,j*yy/2,zz) for i in [-1,1] for j in [-1,1] for xx,yy,zz in [(x,y,z),(X,Y,Z)]],float))
def ringblock(w,d,w0,d0,p,q,h):
 # flared, concave dou waist with a straight foot and ears. Subdivision profile is inferred.
 a=box(-w0/2,w0/2,-d0/2,d0/2,0,p)
 for i in range(10):
  def profile(t):
   g=(1-cos(t*1.37))/(1-cos(1.37))
   return (w0+g*(w-w0),d0+g*(d-d0),p+q*t)
  a=a+hullrect(*profile(i/10),*profile((i+1)/10))
 return a+box(-w/2,w/2,-d/2,d/2,p+q,h)
def opening(a,x,y,z,ax='xy',w=10):
 if 'x' in ax:a=a-box(x-26,x+26,y-w/2,y+w/2,z,z+18)
 if 'y' in ax:a=a-box(x-w/2,x+w/2,y-26,y+26,z,z+18)
 return a
def scoop(y1,y2,z0,z1,x=6):
 return box(-x,x,y1,y2,z0,z1)
def top(a,y,z,span=8.5):return a-scoop(y-span,y+span,z,190,17)
def low(a,y,z,span=5):return a-scoop(y-span,y+span,-90,z,17)
def lapX(a,z,w=10,lower=True):
 return a-box(-w/2,w/2,-220,220,z if lower else -100,200 if lower else z)
def curve(p0,p1,p2,p3,n=12):
 return [tuple((1-t)**3*np.array(p0)+3*(1-t)**2*t*np.array(p1)+3*(1-t)*t**2*np.array(p2)+t**3*np.array(p3)) for t in np.linspace(0,1,n+1)]
def bracket(length,shape):
 # carved returns and recessed top fields. Not a measured point cloud.
 a=length/2
 reach={'H1':17,'H2':16.5,'G':20,'M':16.5,'L':19,'T':14}[shape]
 h=14 if shape!='T' else 10
 v=9.25 if h==14 else 6.15
 bottom=curve((a-reach,0),(a-reach*.34,0),(a-1.8,v*.31),(a,v))
 pts=[(-x,z) for x,z in bottom[::-1]]+bottom
 if shape.startswith('H'):
  # Full-depth hua-gong. Top shoulders receive single-opening dou. Relief between seats.
  l=a-14.5
  side=[(a,14),(l,14),(l,19.7),(l-1.1,21),(9.65,21),(8.55,19.7),(8.55,14)]
 elif shape in ['G','M','L']:
  outer=a-14.0
  inner=9.0
  side=[(a,h),(outer,h),(outer+0.7,h-1.2),(outer+0.68,h-1.91),(outer+0.1,h-2.44),(outer-1.6,h-2.76),(inner+1.5,h-2.76),(inner-.1,h-2.42),(inner-.68,h-1.9),(inner-.7,h-1.12),(inner,h)]
 else:side=[(a,h)]
 pts+=side+[(-x,z)for x,z in reversed(side)]
 return prism(pts,10,'y' if shape.startswith('H') else 'x')
def L(y):return 54+(y+56.5)*s
def U(y):return 89+(y+53)*s
def roof(y):return 120+(y-EXT)*rake
pieces={};db={};critical=[]
def put(k,name,a,ax,ref,note,parents=(),paint='red',tier=0):
 a=a.simplify(0.000006)
 assert k not in pieces
 assert not a.is_empty() and len(a.decompose())==1 and a.volume()>0,(k,a.status(),[i.volume() for i in a.decompose()])
 pieces[k]=a
 if k in ['D50S','L01','D52E','D52W','D51','Y01','T01','T02','A01','A02','F07','F08'] or k.startswith('R'):
  ref+='；附件1-4 南东头R'
  note+=' 外侧采用右侧703毫米的局部假设。'
 if k in ['D00']:note+=' 面阔取32分，进深取30分，南东头原件尺寸未锁定。'
 db[k]=dict(name=name,ax=ax,ref=ref,note=note,paint=paint,tier=tier,parents=parents)
 for p in parents:critical.append((p,k))
 return k
def sm(k,x,y,z,ax='xy',name=None,parents=(),tier=2):
 # report p54 drawing conventions, 17 x 16 x 11 or transposed
 a=small[(ax=='y') or k=='D20S'].translate((x,y,z))
 a=opening(a,x,y,z+7,ax)
 if not name:name={'xy':'交互斗','x':'散斗','y':'单向长开斗'}[ax]
 if k=='D20S':
  return put(k,'第二跳外斗 · 口深试正',a,'Y','报告第64页、图2-27、表2-29','按17分深试装。保留十字口，分向与内槽构造有待实证。',parents,'block',tier)
 return put(k,name,a,'X' if ax!='y' else 'Y','p54 §2.2.3.4、图2-27','斗耳4分。欹曲线及槽底为试拟。',parents,'block',tier)
def pair(k,x,y,z,parent,tier):
 return [sm(k+e,i*x,y,z,'x',parents=[parent],tier=tier) for e,i in zip('EW',[1,-1])]
def rail(k,name,y,z,parents,cut='down',length=148,tier=4):
 a=box(-length/2,length/2,y-5,y+5,z,z+14)
 if cut!='none':a=lapX(a,z+7,14 if k=='F06' else 10,lower=(cut=='down'))
 put(k,name,a,'X','图2-27、图纸10、附件1-2','横材截取。位置据剖面，中心搭口为试拟。',parents,'dark',tier)
def gong(k,shape,name,l,y,z,parents,tier,cut='down'):
 a=bracket(l,shape).translate((0,y,z))
 if cut!='none':a=lapX(a,z+7,14 if k=='F06' else 10,lower=(cut=='down'))
 put(k,name,a,'X','表2-25、2-35，图2-27','栱长取报告折分。卷杀、栱眼及十字扣合为试拟。',parents,'gong',tier)
def lay():
 global small
 small=[ringblock(17,16,12,10,2.5,4.5,11),ringblock(16,17,10,12,2.5,4.5,11)]
 # 01 · column & lintel samples. No claim that an actual continuous timber runs through this post.
 col=M.revolve(cross([(0,-53),(15,-53),(15,-15),(14.93,-10),(14.6,-6.7),(14.15,-4),(13.59,-2.6),(12.55,-1.2),(11.1,-.28),(10.1,0),(0,0)]),96)
 col=col-box(-20,20,-3.5,3.5,-17,1)
 put('P01','檐柱上段',col,'Z','p34、图纸10','柱径30分。柱顶卷刹和贯通槽试拟，柱身截断。',[],'post',1)
 key=box(-2.5,2.5,-2,2,-9,6)
 put('P02','阑额截段',box(-74,74,-3.5,3.5,-17,0)-key,'X','表2-43','阑额按17×7分。用一段通过柱头，实物接长未知。',['P01'],'dark',1)
 put('P03','定位方销 · 试拟',key,'Z','无直接实测','只用于检验盲孔装配。是否有销、尺寸及截面均待查。',['P02'],'pin',1)
 lu=opening(ringblock(32,30,22,20,4,8,20)-key,0,0,12)
 put('D00','栌斗',lu,'X','表2-27、p54','高20分，平4、欹8、耳8。十字口和底孔试拟。',['P01','P02','P03'],'block',1)
 # 02 · column line
 gong('G01','G','泥道瓜子栱',65,0,12,['D00'],2)
 h1=low(bracket(66.5,'H1').translate((0,0,12)),0,19)
 put('H01','第一跳华栱',h1,'Y','表2-35、图2-27','足材21×10分。两端位置、槽口及卷杀试拟。',['D00','G01'],'hua',2)
 a=pair('D11',26.5,0,26,'G01',2)
 b=[sm('D12'+e,0,27*i,26,'y',parents=['H01'],tier=2)for e,i in zip('NS',[1,-1])]
 d=sm('D10',0,0,26,parents=['H01'],tier=2)
 gong('M01','M','泥道慢栱',107,0,33,a+[d],3)
 h2=low(bracket(108,'H2').translate((0,0,33)),0,40)
 put('H02','第二跳华栱',h2,'Y','表2-35、图2-27','足材21×10分。第二跳轴距48分，肩口和卷杀试拟。',b+[d,'M01'],'hua',3)
 a=pair('D21',47.5,0,47,'M01',3)
 for suf,y in zip('SON',[-48,0,48]):
  sm('D20'+suf,0,y,47,parents=['H02'],tier=3)
 rail('F01','柱心横枋 · 下',0,54,a+['D20O'])
 for suf,y in zip('SN',[-48,48]):
  gong('G02'+suf,'G',('外' if y<0 else '里')+'转瓜子栱',58,y,54,['D20'+suf],4)
 # 03 · inner beam end. bottom 54, height 32, top at 86.
 beam=prism([(-25,54),(108,54),(108,86),((86-54)/s-56.5,86),(-25,L(-25))],10)
 # broaden the inner beam into a 24..29 fen chamfered belly
 cheek=[(12,54),(13.6,55.7),(14.23,59),(14.5,65),(14.5,76),(14,81),(13.35,84),(12,86)]
 barrel=prism(cheek+[(-x,z)for x,z in reversed(cheek)],49,'x',83.5)
 base=beam+barrel
 for y in [0,48]:
  base=top(low(base,y,61),y,68)
 put('B01','下六椽栿 · 梁端',base,'Y','表2-38、图2-39、图2-27','进入铺作处收窄。昂槽、收颈和梁腹为推定。',['F01','G02N','H02'],'beam',4)
 for suf,y in zip('SON',[-48,0,48]):
  if y!=0: pair('D31'+suf,23,y,68,'G02'+suf,4)
  sm('D30'+suf,0,y,68,'x' if y>0 else 'xy',parents=['A01' if y<0 else 'B01'],tier=4)
 rail('F02','柱心横枋 · 中',0,75,['D30O'],tier=5)
 for suf,y in zip('SN',[-48,48]):
  gong('M02'+suf,'M',('外' if y<0 else '里')+'转慢栱',105,y,75,['D31'+suf+i for i in 'EW']+['D30'+suf],5,'none' if y>0 else 'down')
  pair('D41'+suf,46.5,y,89,'M02'+suf,5)
 for suf,y in zip('SON',[-48,0,48]):
  sm('D40'+suf,0,y,89,parents=[{'S':'A02','O':'A01','N':'M02N'}[suf]],tier=5)
 rail('F03','柱心横枋 · 上',0,96,['D40O'],tier=6)
 rail('F04','外转枋',-48,96,['D40S','D41SE','D41SW'],cut='up',tier=6)
 rail('F05','里转枋',48,96,['D40N','D41NE','D41NW'],tier=6)
 # 04 · inclined timbers, profiles from Fig.2-27 and Tab.2-37
 # L crosses the outer lip of the 17-fen seat, U crosses the outside of the 10-fen arm.
 end=(117-54)/s-56.5
 heel=(117-74)/s-56.5
 p=[(T1Y,L(T1Y)),(end,117),(heel,117),(-64,L(-64)+20),(-64,L(-64)+15),(-65.8,L(-65.8)+13.4),(-78,L(-78)+13.4),(T1Y-.6,L(T1Y)+1.3)]
 if TRIAL=='local' and os.environ.get('WANFO_OLD_SHOULDER','0')!='1':
  # R-side profile in (Y, Z above lower arris). See shoulder.py. Preserve original tip and lower face.
  prof=[(-82.5,20),(-82.55,17.3)]
  prof+=curve((-82.55,17.3),(-82.58,15.95),(-82.16,16.33),(-80.85,15.0),9)[1:]
  prof+=curve((-80.85,15.0),(-80.37,14.53),(-80.32,13.91),(-80.3,13.4),7)[1:]
  prof+=curve((-80.3,13.4),(-80.23,11.72),(-80.97,11.86),(-83.2,10.4),10)[1:]
  p=p[:3]+[(y,L(y)+h)for y,h in prof]+p[-1:]
 ang=prism(p,10)
 for y,z in [(-48,61),(0,82),(48,103)]:
  ang=top(low(ang,y,z),y,z+7)
 put('A01','头昂',ang,'A','图2-27、表2-37、附件1-5','按报告推定坡度21/47。下棱伸出量沿用 A01 版。头昂上缘凹转按右侧扫描图试拟，宽度方向暂取等截面。暗槽待证。',['G02S','F02','F05','B01'],'ang',5)
 p=[(T2Y,L(T2Y)+20),(heel,117),((117-89)/s-53,117),(EXT-5,U(EXT-5)),(T2Y-.70,L(T2Y)+21.35)]
 ang2=prism(p,10)
 for y,z in [(-48,82),(0,103)]:
  ang2=top(low(ang2,y,z),y,z+7)
 ang2=top(ang2,EXT,68,8)
 ang2=low(low(ang2,-48,75,8),0,96,8)
 put('A02','二昂',ang2,'A','图2-27、表2-37、附件1-5','按右侧图估读试作，外露刃口沿上缘投影315毫米。双昂夹角和 C 点与现状有差异。',['A01','M02S','F03'],'ang',6)
 # 05 · eaves
 sm('D50S',0,EXT,68,'xy','昂头斗',parents=['A02'],tier=6)
 gong('L01','L','外檐令栱',58,EXT,75,['D50S'],6)
 # Actual placement is bounded below by the second ang, not a flat shelf.
 # U approaches the head at C. The short upper bearer is a separate hypothesis.
 yao=prism([(EXT-22,75),((-14)/s-53,75),(-53,89),(EXT-5,89),(EXT-22,77)],10)
 yao=low(yao,EXT,82)
 put('Y01','耍头 · 外露段',yao,'Y','图2-27、图纸10','端头依侧面推拟。至C点收尖，后方分件待查。',['L01','A02'],'hua',6)
 pad=prism([(-53,96),((96-89)/s-53,96),(-6 if TRIAL=='pinched' else 21/s-53,110),(-51,110),(-52.3,109.5),(-53,108)],10)
 pad=top(pad,-48,103,5)
 put('Y02','耍头后段 · 分件假设',pad,'Y','图2-27外轮廓','二昂上表面与耍头上缘相交。此处试作独立斜垫，无实物分件结论。',['D40S','A02'],'hua',6)
 critical.append(('Y02','F04'))
 ad=pair('D52',23,EXT,89,'L01',6)
 sm('D51',0,EXT,89,'x','令栱心斗',parents=['Y01'],tier=6)
 tm=bracket(115,'T').translate((0,EXT,96))
 put('T01','檐槫下替木',tm,'X','表2-47、图2-44','长115分，厚广各10分。两端卷杀为推拟。',ad+['D51'],'gong',7)
 # 06 · bearings into the interior
 sm('D60',0,0,110,'xy','柱心上斗',parents=['A02'],tier=7)
 rail('F06','柱心承梁枋',0,117,['D60'],tier=7)
 sm('D61',0,72,86,'y','梁上隔架底斗',['B01'],7)
 # Internal short carrier. Bevel only where the first ang passes.
 ins=prism([(63,93),(87,93),(91,93.2),(95,94.2),(98.25,96.4),(100,99),(100,110),(69,110),(63,L(63))],10)
 put('H03','梁上隔架短栱',ins,'Y','图2-39、图纸10','梁上单栱截段，外端在昂尾下退让。',['D61'],'hua',7)
 sm('D62',0,94,110,'y','梁上隔架上斗',['H03'],7)
 # upper beam end at the 117-fen cap. Carve into bottom where it passes over the tie.
 topbeam=box(-7,7,-16,108,117,139)
 topbeam=topbeam+prism([(7,117),(8,120),(8,135),(7,139),(-7,139),(-8,135),(-8,120),(-7,117)],46,'x',85)
 topbeam=low(topbeam,0,124)
 # ledger width < inboard beam: relief around ears and narrowed tenoned seat
 for cy in (0,94):
  for side in (-1,1):
   topbeam=topbeam-box(*sorted((side*5,side*10)),cy-8.5,cy+8.5,116,121)
 put('B02','上六椽栿 · 梁端',topbeam,'Y','表2-38、图2-39、图纸10','里侧截断。昂尾上压、斗耳让口、梁头和接长待查。',['D62','F06','A01','A02'],'beam',7)
 # 07 · upper fascias & eave purlin. The 18-fen stock loses 2 at each fastening.
 for k,y,z,par in [('F07',-48,110,'F04'),('F08',0,131,'F06')]:
  a=prism([(y-5,z),(y+5,z),(y+5,roof(y+5)),(y-5,roof(y-5))],148,'y')
  if not y:a=a-box(-7,7,-6,6,130,139)
  put(k,'外转斜顶枋' if y else '柱心斜顶枋',a,'X','图2-27、图纸10','顶面随举折，分件与搭口为试拟。',[par]+(['B02'] if y==0 else []),'dark',7)
 seat=prism([(-110,roof(-110)),(-82,roof(-82)),(-82,144),(-110,144)],8,'y')
 pur=M.cylinder(152,9,9,96).rotate((0,90,0)).translate((-76,EXT,113))
 pur=pur-box(-57.5,57.5,EXT-5,EXT+5,80,106)
 for i in range(-4,5):pur=pur-seat.translate((16*i,0,0))
 put('T02','撩风槫 · 截段',pur,'X','表2-42、图2-44、图纸10','圆料径18分，上下局部削平各暂取2分。椽处斜削为试拟。',['T01'],'purlin',8)
 for i in range(-4,5):
  shape=M.cylinder(245,4,4,56).rotate((degrees(atan(rake))-90,0,0)).translate((i*16,EXT,120+3.2*sqrt(1+rake*rake)))
  shape=shape.translate((0,-60,-60*rake))
  shape=shape^prism([(-141,roof(-141)),(36,roof(36)),(36,roof(36)+20),(-141,roof(-141)+20)],160,'y')
  put('R%02d'%(i+5),'参照椽段 %02d'%(i+5),shape,'R','图纸10、图2-44','仅试验承接。取样排布，截面、间距、端头和根数不作实物断言。',['F07','F08','T02'],'raf',9)
if __name__=='__main__':
 lay()
 print('Bodies',len(pieces),'connections',len(critical))
