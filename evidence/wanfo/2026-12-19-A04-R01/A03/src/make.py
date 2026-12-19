"""Assemble one east transverse bent. Coordinates measured in the report's fen (15.3 mm).
Original A02 test geometry frozen in A02.json. Prefix N denotes rear member of a pair.
"""
from roof import *
import os,importlib,sys,copy
import form
os.environ['WANFO_TRIAL']='local'
os.environ['WANFO_OLD_SHOULDER']='0'
os.environ['WANFO_R']='731'
importlib.reload(form);form.lay()
old=json.load(open('A02.json'))
def read(o):return M(m.Mesh64(np.array(o['v'],np.float64),np.array(o['f'],np.uint64)))
def north(a):return a.mirror((0,1,0)).translate((0,700,0))
def tr(a,side):return north(a) if side else a
def nm(k,side):return ('N'+k if side and k not in ('B01','B02','B03','B04','MH','MP','MD','MG','MT','MC','MQ','MX') else k)
def local(k,side):return form.pieces[k] if side else read(old[k])
db={};parts={};unchanged=[]
def add(k,n,a,ax,r,txt,parents,paint,tier,side=0):
 k=nm(k,side)
 assert k not in db,k
 a=tr(a,side).simplify(0.000006)
 if a.status()!=m.Error.NoError or len(a.decompose())!=1 or not a.volume()>0:raise ValueError((k,a.status(),[s.volume() for s in a.decompose()]))
 parts[k]=a
 db[k]=dict(name=('北 · ' if side else '')+n,ax=ax,ref=r,note=txt,paint=paint,tier=tier,parents=[nm(t,side) for t in parents])
 return k
def stock():
 final={}
 for k in parts:
  if k in unchanged: final[k]=old[k];continue
  g=parts[k].to_mesh64()
  final[k]=dict(**db[k],v=g.vert_properties[:,:3].tolist(),f=g.tri_verts.tolist())
 Path('stock.json').write_text(json.dumps(final,ensure_ascii=False,separators=(',',':')))
 print(len(parts),'individual parts',sum(len(row['parents'])for row in db.values()),'specified connections')
def sides():
 for side,b in enumerate((X0,X1)):
  for k,a in old.items():
   if k in ('B01','B02','T02','F07','F08') or k.startswith('R'): continue
   n,ax,r,txt,pa,pt,tier=[a[i]for i in ['name','ax','ref','note','parents','paint','tier']]
   body=local(k,side)
   if k=='P01':
    n='檐柱';r='印刷页34、图纸10';txt='径30分。图纸10由柱头至基线估取220分，柱脚留平。上端沿用试拟贯槽。'
    body=body+M.cylinder(170,15,15,96).translate((0,0,-220))
   elif not side:unchanged.append(k)
   if side:
    ax='NA' if ax=='A' else ax
    r=r.split('；附件1-4')[0]+'、图纸11、附件1-2至1-4北东头'
    txt=txt.split(' 外侧采用')[0].replace('南东头','北东头').replace('右侧扫描图','前檐近似轮廓').replace('按右侧图估读试作','沿用前檐候选').replace('按17分深试装','沿用17分深')
    txt+=' 北东头按同类构件试拟，外端另用北R 731毫米。'
    if k=='T01':
     body=bracket(1789/F,'T').translate((0,b,96));txt='长度依表2-47北东头1789毫米，截面按10分方，卷杀暂拟。';r='表2-47、图纸11'
   add(k,n,body,ax,r,txt,pa,pt,tier,side)
  for k,y,z,p in [('F07',-48,110,['F04']),('F08',0,131,['F06','B02'])]:
   a=prism([(y-5,z),(y+5,z),(y+5,level(y+5,b)),(y-5,level(y-5,b))],148,'y')
   if y==0:a=a-box(-7,7,-6,6,130,139)
   add(k,old[k]['name'],a,'X','图纸10、11，图2-69','顶面随此侧撩风槫和下平槫的连线修配。分件及接面待证。',p,'dark',7,side)
  pol=pole(b,113,slope(b),slope(b))
  if side:pol=pol-box(-1789/F/2,1789/F/2,b-5,b+5,70,106)
  add('T02','撩风槫 · 截段',pol,'X','表2-42、附件1-4、图纸11','直径18分，局部上下削平。新椽座无原槽复原含义。三四跳合计试取'+('731' if side else '703')+'毫米。',['T01'],'purlin',8,side)
def join(b,a):return local(b,0)+north(local(b,1))+a
def curved(L,w,z=0,axis='x',off=0,ht=14):
 return bracket(L,'L').scale((1,w/10,ht/14)).translate((0,off,z)) if axis=='x' else bracket(L,'L').rotate((0,0,90)).scale((w/10,1,ht/14)).translate((0,off,z))
def sm(x,y,z,op='x',w=10):
 a=ringblock(17,16,12,10,2.5,4.5,11) if op!='y' else ringblock(16,17,10,12,2.5,4.5,11)
 return opening(a.translate((x,y,z)),x,y,z+7,op,w)
def dou(y,z,op='xy'):
 return opening(ringblock(22,23,15,16,3,6,15).translate((0,y,z)),0,y,z+9,op)
def share(y,z,w=10,d=10):
 return box(-w/2,w/2,y-d/2,y+d/2,z,z+70),box(-w/2,w/2,y-d/2,y+d/2,z-70,z)
def body():
 cheek=[(12,54),(13.6,55.7),(14.23,59),(14.5,65),(14.5,76),(14,81),(13.35,84),(12,86)]
 bl=join('B01',prism(cheek+[(-x,z)for x,z in reversed(cheek)],492,'x',350))
 bh=join('B02',prism([(7,117),(8,120),(8,135),(7,139),(-7,139),(-8,135),(-8,120),(-7,117)],492,'x',350))
 # At the short inner arms the six-rafter tiers share a 31-fen clear interval.
 for t in (230,470):
  bl=bl-box(-5,5,t-33,t+33,75,95)-box(-16,16,t-5,t+5,75,96)
  for v in (-50,0,50):bh=bh-box(-10,10,t+v-8.5,t+v+8.5,102,121)+box(-5,5,t+v-8.5,t+v+8.5,117,126)
 for t in (115,585):
  bh=bh-dou(t,133)
 for k,n,q in [('B01','下六椽栿',bl),('B02','上六椽栿',bh)]:
  pa=old[k]['parents']
  add(k,n,q,'Y','表2-38、附件1-6、图2-39、图纸10、11','单根贯通。两端保留A02同类梁口，梁身沿用归整截面。隔架让槽为试拟。',pa+[nm(p,1) for p in pa]+(['JL','JF','JR','NJL','NJF','NJR'] if k=='B02' else []),'beam',9)
def between(side):
 t=230
 def make(k,n,obj,ax,p,tone='gong'):
  add(k,n,obj,ax,'图2-53、表2-48、附件1-9、图纸10','上、下六椽栿间。丁栿后尾只示局部接入，隔架受限的栱底、梁身让槽与搭接深度均为假设。',p,tone,10,side)
 hi,lo=share(t,82)
 gx=curved((973 if side else 989)/F,10,68,'x',t,21)-hi-box(-14.5,14.5,t-8,t+8,60,75)
 gy=curved((961 if side else 960)/F,10,75,'y',t)-lo
 make('JX','隔架顺身瓜子栱',gx,'X',['B01'])
 make('JY','隔架进深瓜子栱',gy,'Y',['JX','B01'])
 for i,x,y,op,par in [('C',0,t,'xy','JY'),('W',-25,t,'x','JX'),('E',25,t,'x','JX'),('A',0,t-25,'y','JY'),('B',0,t+25,'y','JY')]:
  make('JD'+i,'隔架腰斗',sm(x,y,89,op),'X' if op!='y' else 'Y',[par],'block')
 hi,lo=share(t,103)
 mx=curved((1711 if side else 1707)/F,10,96,'x',t)-hi
 my=curved((1723 if side else 1709)/F,10,96,'y',t)-lo
 make('JH','隔架顺身慢栱',mx,'X',['JDC','JDW','JDE'])
 make('JV','隔架进深慢栱',my,'Y',['JH','JDA','JDB','JDC'])
 for i,y in zip('LCR',[t-50,t,t+50]):make('J'+i,'上六椽栿下斗',sm(0,y,110,'xy' if i=='C' else 'y'),'Y',['JV'],'block')
 for i,x in zip('WE',[-49,49]):make('JK'+i,'顺身承斗',sm(x,t,110,'x'),'X',['JH'],'block')
 # Joint with transverse tail. The complete side-bay frame is outside the cut.
 make('JF','丁栿相交处 · 顺身截材',box(-74,74,t-5,t+5,117,131)-box(-8,8,t-7,t+7,124,132),'X',['JKW','JKE','JC'],'dark')
def alone():
 sides();body()
 for s in (0,1):between(s)
 # Cross lap at the upper beam. The primary beam sits on the passing transverse piece.
 for t in (230,470):parts['B02']=parts['B02']-box(-10,10,t-5,t+5,116,124)
def hump(y,z,height=3,r=26):
 # Cloud-shaped side profile seen in figures 2–51, 70, 71. Heights at the socket are fitted.
 q=[(0,1),(8,1),(9,.97),(9.3,.82),(11.3,.9),(12.4,.89),(13.7,.81),(14,.68),(15.7,.74),(17,.71),(18,.62),(18.7,.48),(19.8,.52),(21,.5),(22,.44),(23,.29),(24,.2),(26,.05),(26,0)]
 a=[(y+i*r/26,z+j*height) for i,j in q]
 return prism(a+[(2*y-i,j) for i,j in reversed(a[1:])],13)
def assembly(side):
 def mk(k,n,a,ax,p,pt,tier,r,txt):
  add(k,n,a,ax,r,txt,p,pt,tier,side)
 # Upper six-rafter beam to four-rafter beam. Joint seat at y=230.
 t=230
 def bis(k,n,a,ax,p,tone='gong'):
  mk(k,n,a,ax,p,tone,11,'表2-48、图2-55、图纸10、附件1-9','上下间隔按剖面试配。沿面阔方向的构件仅保留交口附近，单侧翼形在截条内试拟。')
 bis('K0','四椽栿隔架底斗',sm(0,t,139,'xy'),'X',['B02'],'block')
 hi,lo=share(t,153)
 gx=curved(58,10,146,'x',t)-hi
 gy=curved((893 if side else 894)/F,10,146,'y',t)-lo
 bis('KX','隔架顺身令栱 · 局部',gx,'X',['K0'])
 bis('KY','隔架进深令栱',gy,'Y',['K0','KX'])
 # Cut end bearings into B03 soffit; each arm ends with three seats.
 for i,x,y,op in [('A',0,t-23,'y'),('B',0,t+23,'y'),('W',-23,t,'x'),('E',23,t,'x'),('C',0,t,'xy')]:
  bis('KD'+i,'四椽栿隔架承斗',sm(x,y,160,op),'X' if op!='y' else 'Y',['KY' if not x else 'KX'],'block')
 bis('KF','剳牵相交处 · 顺身截材',box(-74,74,t-5,t+5,167,181)-box(-10,10,t-6,t+6,174,185),'X',['KDW','KDE','KDC'],'dark')
def beams():
 for i,(y,z,h,w,title) in enumerate([(115,163,28,20,'四椽栿'),(230,224,26,18,'平梁')]):
  sleeve=[(w/2-1.5,z),(w/2,z+3),(w/2,z+h-3),(w/2-1.5,z+h),(-w/2+1.5,z+h),(-w/2,z+h-3),(-w/2,z+3),(-w/2+1.5,z)]
  a=prism(sleeve,700-2*y-18,'x',350)+box(-5,5,y-5,705-y,z,z+h)
  # Tenoned ends and two bearing surfaces share one vertical seat.
  p=[];s='UV'[i]
  for side in [0,1]:
   for c in [box(-6,6,y-5,y+5,z-1,z+7),box(-6,6,y-5,y+8,z+14,z+35),box(-11,11,y+16,y+34,z-1,z+4)-box(-5,5,y+15,y+36,z-2,z+5)]:
    a=a-tr(c,side)
   p.extend([nm(s+q,side) for q in ('F','DI')])
   if i==0:
    for yi in (207,230,253):
     cut=box(-11,11,yi-8.5,yi+8.5,156,171)-box(-5,5,yi-9,yi+9,167,172)
     a=a-tr(cut,side)
    a=a-tr(box(-12,12,225,235,161,174),side)
    p.extend([nm(q,side) for q in ('KDA','KDB','KF')])
  add('B0'+str(i+3),title,a,'Y','表2-'+str(39+i)+'、图2-70、图纸10、附件1-6','按全殿归整截面'+str(h)+' × '+str(w)+'分。梁端收窄、斗耳退让、梁腹倒棱属推定。',p,'beam',11 if not i else 13)
def cap(k,t,base,side,length,under,mid=False):
 # X-direction single arm over the beam level. Three seats under each ti-mu.
 def tilt(key,title,a,ax,p,tone):
  add(k+key,title,a,ax,'图2-51、2-57至2-61，表2-47、48，附件1-9','翼形转折和扣合深度试拟。顺身材截取局部。',p,tone,14 if mid else 12 if k=='U' else 13,side)
 # winged lower arris relieved between the seats
 if mid:
  a=curved(length,10,base,'x',t)
 else:
  # Continuous tie, wing shoulders under the through member. Outer edges retain full depth.
  # Central and both end seats sit on the blocks. The arris rises away from these seats.
  span=length/2
  q=[(0,0),(7.6,0),(8.9,.45),(10.6,1.15),(12.8,1.4),(15.3,1.12),(17,.4),(18,0),(span,0)]
  q+=curve((span,0),(span+4,.02),(span+4.6,3.45),(span+14,3.45),8)[1:]
  q+=[(74,3.45),(74,14)]
  a=prism([(x,base+z)for x,z in q]+[(-x,base+z)for x,z in q[:0:-1]],10,'x',t)
  a=a-box(-5,5,t-6,t+6,base+7,base+19)
  # underside of front half-lap on the oblique strut
  a=a+box(-5,5,t-8,t-5,base+4,base+14)
  a=a-box(-5,5,t-8,t-4,base-1,base+4)
 tilt('F','脊槫下顺身令栱' if mid else '槫间枋 · 翼形隐刻试拟',a,'X',under,'gong' if mid else 'dark')
 for e,x in zip('WCE',[-26,0,26]):
  tilt('D'+e,'替木下斗',sm(x,t,base+14,'x'),'X',[k+'F']+([('B03' if k=='U' else 'B04')] if not mid and x==0 else []),'block')
 size=115 if k=='U' or side else 1760/F if k=='V' else 1758/F
 tilt('T','槫下替木',bracket(size,'T').translate((0,t,base+21)),'X',[k+'D'+e for e in 'WCE'],'gong')
 return size
def seat(side,i):
 k='UV'[i];t=[115,230][i];base=[163,224][i];foot=base-30
 below='B02' if i==0 else 'B03'
 def j(key,title,a,ax,p,tone='gong',note='槫间进深半栱由内侧栱头接到托脚，十字口和让肩为试拟。'):
  add(k+key,('下平槫 · ' if not i else '上平槫 · ')+title,a,ax,'图2-57、59、69至71，表2-45、48、49，附件1-6、1-9、1-10',note,p,tone,12+i,side)
 if i:j('H','驼峰',hump(t,191,3),'Y',['B03'],'ochre','上平槫下驼峰依剖面试绘，轮廓与厚度待查。')
 q=dou(t,foot)
 j('0','栌斗',q,'X',[k+'H' if i else below],'block','22 × 23 × 15分。'+('落驼峰上。' if i else '栌斗嵌入上六椽栿6分，按间隔及图纸10试作。')+'底口未实测。')
 z=foot+9;hi,lo=share(t,z+7)
 ln=[(1015,1005),(1016,995)][i][side]/F
 gx=curved(ln,10,z,'x',t)-hi
 gy=prism([(t-9,z),(t+12,z)]+curve((t+12,z),(t+29,z),(t+31.3,z+4),(t+32,z+9))[1:]+[(t+32,z+14),(t-9,z+14)],10)-lo
 j('X','顺身令栱',gx,'X',[k+'0'],note='栱长按对应东缝实测值 '+str(round(ln*F))+' 毫米，厚广归整。卷杀和搭口为试拟。')
 j('Y','进深半栱',gy,'Y',[k+'0',k+'X'])
 for a,x in zip('WCE',[-26,0,26]):
  j('A'+a,'枋下斗',sm(x,t,z+14,'xy' if not x else 'x'),'X',[k+'Y' if not x else k+'X'],'block')
 j('DI','梁下斗',sm(0,t+25,z+14,'y'),'Y',[k+'Y'],'block')
 # Oblique support: maintain normal depth, fit beneath the crossing wing.
 start=[139,191][i];run=[58,62][i];end=t-5;v=(base+4-start)/run
 width=15*hypot(1,v);a0=end-run
 r=prism([(a0-width/v,start),(a0,start),(end,base+4),(end,base+4+width)],10)
 r=r-box(-6,6,t-8,t,base+4,base+28)
 # stop the full-depth part at t-8, with a short horizontal bearing under the nose
 r=r-q-gy-sm(0,t,z+14,'xy')
 j('Z','托脚',r,'s'+str(i)+str(side),[below],'beam','托脚归整15 × 10分。依剖面拟定斜度，脚落本层梁面，头部留在槫间枋下，削口为推定。')
 size=cap(k,t,base,side,ln,[k+'A'+c for c in 'WCE']+[k+'Z'])
 pitches=(slope((X0,X1)[side]),61/115,82/120)
 a=pole(t,[201,262][i],pitches[i],pitches[i+1])
 if size>115:a=a-box(-size/2,size/2,t-5,t+5,0,[194,255][i])
 j('Q','槫身',a,'X',[k+'T'],'purlin','圆料18分。替木处削平，椽位两坡分别开座。椽槽底及间距为试拟。')
def partial():
 alone()
 for s in (0,1):
  assembly(s)
  for i in (0,1):seat(s,i)
 beams()
def ridge():
 def j(k,n,a,ax,p,pt,note):
  add(k,n,a,ax,'图2-51、2-61、2-71，表2-45、46、附件1-9，图纸10',note,p,pt,14)
 j('MH','脊下驼峰',hump(350,250,10),'Y',['B04'],'ochre','依测绘剖面及实拍试画驼峰轮廓。')
 post=prism([(342.5,260),(357.5,260),(357.5,285),(354,292),(354,297),(346,297),(346,292),(342.5,285)],10)
 j('MP','蜀柱',post,'Z',['MH'],'post','截面按15 × 10分，顶部两肩给叉手让位，收肩形状待证。')
 for side in [0,1]:
  v=.71;start=346-41/v
  a=prism([(start-15*hypot(1,v)/v,250),(start,250),(346,291),(346,297),(start+(47-15*hypot(1,v))/v,297)],6)
  a=a-post
  add('MB','叉手',a,'s2'+str(side),'§2.3.1.8、表2-45、附件1-6、图2-71','厚6广15分，顶端与蜀柱、斗底交接是候选解。',['B04'],'beam',14,side)
 j('MD','脊槫下栌斗',dou(350,297,'x'),'X',['MB','NMB','MP'],'block','脊槫下用顺身单栱。栌斗取表2-49归整尺度。蜀柱及叉手共承的做法待证。')
 size=cap('M',350,306,0,1006/F,['MD'],True)
 a=pole(350,344,82/120,-82/120)
 if size>115:a=a-box(-size/2,size/2,345,355,0,337)
 j('MQ','脊槫 · 截段',a,'X',['MT'],'purlin','脊槫下替木长度按东缝取1758毫米，令栱长1006毫米。两坡椽在脊槫上分面就位，脊口待证。')
def roofset():
 for side,b in enumerate((X0,X1)):
  for r,x in enumerate(range(-64,65,16),1):
   a0=-161 if not side else -161+(b-X0)
   end=level(a0,b)
   for i,(start,stop,z,k,parents)in enumerate([(a0,115,end,slope(b),['T02','F07','F08','UQ']),(115,230,208,61/115,['UQ','VQ']),(230,350,269,82/120,['VQ','MQ'])]):
    code='RSW'[i]
    add(code+'%02d'%r,('檐椽','中段椽','脊段椽')[i]+' · %02d'%r,rafter(x,start,stop,z,k),'r'+str(i)+str(side),'图纸11、图2-66、2-69至73、印刷页85','取样9行。径8分、间距16分沿用A02，削面、分段与交头为试拟。出檐随图纸11估取。',parents,'raf',15+i,side)
   add('E%02d'%r,'飞椽 · 拟形 %02d'%r,flying(x,a0,end,slope(b)),'e'+str(side),'图纸11、图2-69、2-73，第85页','按现状剖面轮廓估读外伸约33分，尾长32分为试配。原位置、截面、留钉及固定方式未知。',['R%02d'%r],'raf',18,side)
if __name__=='__main__':
 validate_sample()
 partial();ridge();roofset();stock()
