"""A04: A03 east reference + trial west frame + two intercolumnar groups.
1 fen = 15.3 mm. X east, Y north. Southern lintel top Z=0. All joins are hypotheses.
"""
from roof import *
import sys,copy
from scipy.spatial import ConvexHull
pilot='pilot' in sys.argv
base=json.loads(Path('A03.json').read_text())
D={};short={}
def mesh(d):
 return M(m.Mesh64(np.array(d['v'],np.float64),np.array(d['f'],np.uint64)))
def write(k,d,body=None):
 assert k not in D,k
 if body is not None:
  a=body.simplify(0.000006)
  if a.status()!=m.Error.NoError or len(a.decompose())!=1 or a.volume()<=0:raise ValueError((k,a.status(),[t.volume() for t in a.decompose()]))
  g=a.to_mesh64()
  d.update(v=g.vert_properties[:,:3].tolist(),f=g.tri_verts.tolist())
 D[k]=d
def mirror(a,n):return a.mirror((0,1,0)).translate((0,700,0)) if n else a
pos={'E_':145,'W_':-145}
L=['P02']+['F%02d'%i for i in range(1,9)]+['JF','KF','UF','VF']
rails=[n+t for n in ('','N')for t in L]
poles=dict(T02=(X0,113,slope(X0),slope(X0)),UQ=(115,201,slope(X0),61/115),VQ=(230,262,61/115,82/120),MQ=(350,344,82/120,-82/120),NVQ=(470,262,-82/120,-61/115),NUQ=(585,201,-61/115,-slope(X1)),NT02=(700-X1,113,-slope(X1),-slope(X1)))
# Axial lengths in mm, at identified west sites. Bracket ends only, stationary intersections.
west={'T01':1760,'NT01':1790,'UT':1740,'VT':1760,'MT':1755,'UX':1007,'NUX':1009,'VX':1001,'MF':980,'KY':893,'JX':1013,'JY':963,'JH':1721,'JV':1729}
def target(k,s):return ('X_' if k in rails or k in poles else s)+k
def frames():
 for k,d in base.items():
  if k in rails or k in poles or d['tier']>=15: continue
  if pilot and not (k in ('B01','B02') or d['tier']<=8 and not k.startswith('N')):continue
  for s,x in pos.items():
   t=copy.deepcopy(d);t['parents']=[target(i,s) for i in d['parents']]
   v=np.array(t['v'])
   if s=='W_':
    t['note']='沿用东缝归整节点。西缝同型试配，未按现状变形逐点校正。'
    t['ref']='图纸12、附件1-6至1-9及 A03 同型构件'
    if k in west:
     i=1 if k in ['JY','JV','KY'] else 0
     a=v[:,i];c=(a.max()+a.min())/2;h=np.ptp(a)/2
     u=abs(a-c);a[:]=np.where(u<=14,a,c+np.sign(a-c)*(14+(u-14)*(west[k]/F/2-14)/(h-14)))
     t['note']='按西缝记录取长 %s mm，保留中心交口，外端按比例调整。'%west[k]
     t['ref']='附件1-8、1-9，图纸12'
   v[:,0]+=x;t['v']=v.tolist()
   write(s+k,t)
def rail(k,n):
 key=n+k
 d=copy.deepcopy(base[key]);a=mesh(d)
 v=np.array(d['v']);e=v[v[:,0]==74,1:]
 assert len(e)==4,(k,e)
 # Join only the free ends. No duplicate faces at the two original sections.
 mid=prism(e[ConvexHull(e).vertices],148,'y')
 b=a.translate((145,0,0))+a.translate((-145,0,0))+mid
 z0=700 if n else 0
 if k=='P02': b=b-box(-2.5,2.5,z0-2,z0+2,-6,1)
 # Model the two co-level short gong fields as relief within the continuous tie.
 # Narrowing at each end preserves a continuous top web. No fictitious coincident solids.
 if k in ('F01','F05'):
  l,kind,y,z=(105,'M',0,54) if k=='F01' else (58,'L',48,96)
  t=bracket(l,kind).translate((0,y,z))
  # relieve curved underside and upper fields in a single timber. Terminal fillet is a trial.
  lower=box(-l/2,l/2,y-6,y+6,z-1,z+14.5)-t
  b=b-mirror(lower,n)
 if k in ('F01','F02'):
  z=61 if k=='F01' else 82
  b=b-box(-5,5,z0-6,z0+6,z,z+8)
 if k=='F07':
  b=b-mirror(box(-221,221,-54,-42,109,117),n)
 if k=='F08':
  b=b-box(-8.5,8.5,z0-5,z0+5,130,138)
 d['parents']=list(dict.fromkeys([target(p,s)for s in pos for p in d['parents']]))
 d['name']=('北 · ' if n else '')+{'F01':'柱心下枋 · 补间慢栱合材试拟','F05':'里转枋 · 补间令栱合材试拟','P02':'阑额','JF':'隔架下顺身材','KF':'隔架上顺身材'}.get(k,base[k]['name'])
 d['note']='两处原截段接作一材，端部止于边界。实际分段、接头及隐蔽构造未定。'
 if k in ('F01','F05'):d['note']+='补间栱与枋同标高，按同材刻出轮廓测试。合材无独立实证。'
 d['ref']='图纸09、10、13、19，表2-25、2-43，A03 端部'
 if k=='F07':
  d['parents']=[]
  d['ref']='图2-27、图纸19、图纸10至13'
  d['note']='保留椽面。枋底从110升至117分，落于两柱头和补间各一只斗，不再与下枋直接相贴。斗数与开口推拟。'
  for s,x in pos.items():
   m0=ringblock(17,16,12,10,2.5,4.5,11).translate((x,-48,110))
   m0=opening(m0,x,-48,117,'x')
   k0=s+n+'DA'
   write(k0,dict(name=('北' if n else '南')+'柱头 · 外转枋上斗',ax='X',ref='图2-27、图纸10',note='外转枋与斜顶枋之间加斗，保留东缝椽线。按中轴一只试装。',parents=['X_'+n+'F04'],paint='block',tier=7),mirror(m0,n))
   d['parents'].append(k0)
 write('X_'+key,d,b)
def infill(n):
 p='NI_' if n else 'I_'
 def name(q):return 'X_'+n+q[1:] if q.startswith('@') else p+q
 def add(k,label,a,ax,parents,pt,tier,notes='',ref='图纸13、19，图2-27，表2-25、2-28，附件1-2至1-4'):
  d=dict(name=('北补 · ' if n else '南补 · ')+label,ax=ax,ref=ref,note=notes or '按归整位置试装。槽口、斗耳和曲线待证。',parents=[name(i)for i in parents],paint=pt,tier=tier)
  write(p+k,d,mirror(a,n))
 def bears(r,*nn):D['X_'+n+r]['parents']+=[p+i for i in nn]
 def dou(key,x,y,z,ax,pa,t):
  a=(ringblock(16,17,10,12,2.5,4.5,11) if ax=='y' else ringblock(17,16,12,10,2.5,4.5,11)).translate((x,y,z))
  a=opening(a,x,y,z+7,ax)
  if key=='D0':a=a-box(-2.5,2.5,-2,2,25,29)
  add(key,'补间底斗' if key=='D0' else {'x':'散斗','y':'单向斗','xy':'交互斗'}[ax],a,'Y' if ax=='y' else 'X',pa,'block',t,'底斗进深借用小斗，竖向开口试拟。' if key=='D0' else '')
 def pair(k,x,y,z,pa,t):
  for e,i in [('E',1),('W',-1)]:dou(k+e,i*x,y,z,'x',pa,t)
 a=box(-5,5,-3.5,3.5,0,26)+box(-2.5,2.5,-2,2,-6,29)
 add('P','斗子蜀柱',a,'Z',['@P02'],'post',1,'短柱高26分按图纸13相对位置估计。截面、上下直榫及隐藏段均为试拟。','山西文物数字博物馆《万佛殿》、图纸13')
 dou('D0',0,0,26,'xy',['P'],2)
 a=bracket(58,'G').translate((0,0,33))-box(-5,5,-6,6,40,48)
 add('G','泥道瓜子栱',a,'X',['D0'],'gong',2)
 # Blank at center, single-material (14) ends. The upper face is flat for the dou.
 def arm(l,r,z,front=True):
  f=curve((l,9.25),(l+1.6,3.1),(l+6,0),(l+16,0)) if front else [(l,0)]
  g=curve((r-16,0),(r-6,0),(r-1.6,3.1),(r,9.25)) if r>15 else [(r,0)]
  return prism(f+g+[(r,14),(l,14)],10).translate((0,0,z))
 def lap(a,y,z):return a-box(-6,6,y-5,y+5,z-1,z+7)
 add('H1','单材头跳华栱 · 半截',lap(arm(-33,6,33),0,33),'Y',['G'],'hua',2,'止于柱心内侧。上下搭口各去半高，收尾位置试拟。')
 pair('D1',23,0,47,['G'],3)
 dou('D1C',0,0,47,'xy',['H1'],3)
 dou('D1A',0,-26,47,'y',['H1'],3)
 bears('F01','D1C','D1E','D1W')
 add('H2','单材二跳华栱 · 内端作里一跳',lap(arm(-55,32,54),0,54),'Y',['@F01','D1A'],'hua',4,'外至二跳，里出一跳。以48分归整两跳，前后卷杀试拟。')
 dou('D2A',0,-48,68,'xy',['H2'],4)
 dou('D2B',0,25,68,'y',['H2'],4)
 dou('D2C',0,0,68,'xy',['H2'],4)
 pair('D2',46,0,68,['@F01'],4)
 bears('F02','D2E','D2W','D2C')
 a=bracket(58,'L').translate((0,-48,75))-box(-5,5,-54,-42,82,90)
 add('L','外转令栱',a,'X',['D2A'],'gong',5)
 a=arm(-70,55,75,False)-prism([(-71,74.2),(-52.5,89),(-52.5,91),(-71,91)],12)
 a=lap(lap(a,0,75),-48,75)
 add('Y','批竹式耍头 · 内端作里二跳',a,'Y',['@F02','L','D2B'],'ang',5,'形态依图纸19。尖端长度、斜度与搭口为假设。')
 pair('D3',23,-48,89,['L'],5)
 for suf,y in [('A',-48),('B',48),('C',0)]:dou('D3'+suf,0,y,89,'x',['Y'],5)
 bears('F04','D3E','D3W','D3A');bears('F05','D3B');bears('F03','D3C')
 dou('D4A',0,-48,110,'x',['@F04'],6);bears('F07','D4A')
 D[p+'D4A']['note']='图纸19侧立面可见外转顶斗。横向暂按中轴一只试装，数量待核。'
 dou('D4C',0,0,110,'x',['@F03'],6);bears('F06','D4C')
 dou('D5C',0,0,131,'x',['@F06'],7);bears('F08','D5C')
 pair('D4',23,48,110,['@F05'],6);dou('D4B',0,48,110,'x',['@F05'],6)
 # These top ears are deliberately left exposed at the edge of the tested region.
 for h in ['D4E','D4W','D4B']:D[p+h]['note']='图纸19所见里侧顶斗。上部跨材关系未校清，斗口保留为空。'
def lower():
 frames()
 for n in ([''] if pilot else ['','N']):
  for k in (L[:9] if pilot else L):rail(k,n)
  infill(n)
 if pilot:
  for k,d in D.items():
   if any(q not in D for q in d['parents']):
    short[k]=[q for q in d['parents'] if q not in D]
    d['parents']=[q for q in d['parents'] if q in D]
  Path('scope.json').write_text(json.dumps(short,indent=1))
def output(name):
 Path(name+'.json').write_text(json.dumps(D,ensure_ascii=False,separators=(',',':')))
 print(name,len(D),'members',sum(len(v['parents']) for v in D.values()),'contacts specified')
if pilot:
 lower();output('pilot');sys.exit()
xrows=range(-208,209,16)
def roof():
 for k,(y,z,pre,post) in poles.items():
  a=M.cylinder(442,9,9,72).rotate((0,90,0)).translate((-221,y,z))
  pa=[]
  for s,x in pos.items():
   h=s+base[k]['parents'][0];pa.append(h)
   lo,hi=np.array(D[h]['v'])[:,0].min(),np.array(D[h]['v'])[:,0].max()
   a=a-box(lo-.01,hi+.01,y-5,y+5,z-19,z-7)
  for x in xrows:
   a=a-prism([(y-11,z+7-pre*11),(y,z+7),(y+11,z+7+post*11),(y+11,z+34),(y-11,z+34)],8,'y',x)
  d=copy.deepcopy(base[k]);d['name']=d['name'].replace(' · 截段','');d['parents']=pa
  d['note']='明间连材。各条槫跨两处替木，椽座按两侧坡度及16分试排。檐槫方向沿用东端，未拟合西端现状偏差。'
  write('X_'+k,d,a)
 for i,x in enumerate(xrows,1):
  for n in ('','N'):
   for k in ('R','S','W','E'):
    d=copy.deepcopy(base[n+k+'05'])
    r='%02d'%i
    d['name']=d['name'].replace('05',r)
    d['parents']=['X_'+a if k!='E' else n+'R'+r for a in d['parents']]
    d['note']=d['note'].replace('9行','27行')
    d['v']=(np.array(d['v'])+[x,0,0]).tolist()
    write(n+k+r,d)
assert json.load(open('pilot_verified.json'))['specified']==231
lower();roof();output('stock')
