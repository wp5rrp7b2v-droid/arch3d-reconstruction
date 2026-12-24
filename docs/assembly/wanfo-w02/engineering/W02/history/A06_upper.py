"""One SE candidate. All laps, axial tail lengths and joints are explicit working hypotheses."""
from lower import *
for name,h in read('pilot_verified').items():assert checksum(name+'.json')==h
make()
assert all(read('pilot')[k]==v for k,v in C.items())
K=['ES_F%02d'%j for j in range(1,9)]
def reseat():
 # Only negative arms are on the inside return. Leave both 21-fen layer spacings at the corner.
 for o in 'XYB':
  x,y=coord(o,-48);k='K_D2'+o+'N';d=C[k]
  b=at(k).translate((-x,-y,0))
  if o in 'YB' and 'narrow' not in sys.argv:
   b=b.rotate((0,0,90));d['ax']='Y'
  for direction in 'XY':b=b-cylcut(direction,54,65)
  save(d,b.translate((x,y,0)).mirror((0,1,0)).translate((375,0,0)))
  d['note']='向内承口底从58分降到54分，承口底余3分，适应A05旧枋标高。按上层交叠方向布置斗足，属本角试拟。'
def span(a,b,w,h,ret=True):
 # lengthwise bracket with one or two carved returns
 def end(t,d):
  return [(t,h),(t,9.25)]+curve((t,9.25),(t-1.8*d,2.9),(t-6.1*d,0),(t-17*d,0))[1:]
 p=end(b,1)+(end(a,-1)[::-1] if ret else [(a,0),(a,h)])
 return prism(p,w,'x')
def gap(g,u,v,d=2.6):
 c=(u+v)/2;w=min((v-u)*.5-7.5,10)
 if w<=1:return g
 return g-prism([(c-w,16),(c-w,14),(c-w-.45,13),(c-w+.2,14-d+.4),(c-w+1.8,14-d),(c+w-1.8,14-d),(c+w-.2,14-d+.4),(c+w+.45,13),(c+w,14),(c+w,16)],12,'x')
def notch(g,c,z,side='top',w=5+e):
 # longitudinal coordinate of transverse crossing
 return g-box(c-w,c+w,-14,14,z if side=='top' else -10,210 if side=='top' else z)
def pair(g,o,c,z):
 return notch(g,c,z,'top' if o=='X' else 'bottom')
def triple(g,o,c,z):
 g=pair(g,o,c,z+4.5)
 return g-cylcut('B',z+9,222).translate((c,0,0)) if o=='X' else g-rot(cylcut('B',z+9,222),'X').translate((c,0,0))
def place(g,o,t=0):
 g=g.translate((0,t,0))
 return g if o=='X' else g.mirror((1,-1,0))
def pt(o,t,u=0):return (t,u) if o=='X' else (u,t)
def seat(k,o,t,u,z,s,parents,lev,low=False):
 x,y=pt(o,t,u)
 dou(k,x,y,z,s,parents,ax=o,tier=lev)
 if low:
  d=C[k];save(d,(at(k)-cylcut(o,z+3,z+16).translate((x,y,0))).mirror((0,1,0)).translate((375,0,0)))
  d['note']='承口降4分，底余3分，试配内低外高的枋底。'
def stem(n,o):return f'K_{o}F{n:02d}'
def rail(n,o):
 # Survey section 13. Baseline Z carried into the inward seating, new wood then rises 4.
 z,t,end={1:(58,0,23),2:(79,0,23),3:(100,0,23),4:(100,48,56),5:(96,-48,8),6:(121,0,8),7:(121,48,56),8:(135,0,8)}[n]
 old=A[K[n-1]]
 yz=[(-v[1],v[2]) for v in old['v']if v[0]==320]
 sec=orient(Polygon(yz).convex_hull,1)
 def segment(a,b,h0,h1):
  return prism(list(sec.exterior.coords)[:-1],b-a,'y',(a+b)/2).translate((0,0,h0)).transform(((1,0,0,0),(0,1,0,0),((h1-h0)/(b-a),0,1,-a*(h1-h0)/(b-a))))
 if n==5:g=segment(-55,end,0,0)
 else:g=segment(-55,-39,0,0)+segment(-39,-14,0,4)+segment(-14,end,4,4)
 g=g.translate((0,-t,0))
 b='Y' if o=='X' else 'X'
 p=[]
 if n==1:p=['K_C2','K_D2'+o+'N']
 if n in [2,3]:p=['K_C'+str(n+1),'K_I'+str(n+1)+o+'C']
 if n in [1,2,3]:
  g=notch(g,-48,z+3,'bottom') if n==3 else pair(g,o,-48,z+3)
  if n==1:g=pair(g,o,0,z+7)
  else:
   g=triple(g,o,0,z)
   g=g-box(12,28,-7,7,z+3,220)
  if o=='Y':p+=[stem(n,'X')]
  if n==3:p+=[stem(5,b)]
 if n==4:
  p=['K_D4'+o+'W','K_A2D'+b,'K_A2DB']
  g=pair(g,o,48,z+7)
  if o=='Y':p+=[stem(4,'X')]
 if n==5:
  p=['K_I4'+b+'C','K_I4B']
  g=notch(g,0,z+7)
  g=triple(g,o,-48,z)+box(-55,-53.375,-5,5,z,z+14)
  if o=='Y':p+=[stem(5,'X')]
 if n==6:
  p=['K_C6','K_D6'+o]
  g=pair(g,o,0,z+7)
  if o=='Y':p+=[stem(6,'X')]
 if n==7:
  p=['K_W6'+o,'K_C7']
  g=pair(g,o,48,z+10)
  if o=='Y':p+=[stem(7,'X')]
 if n==8:
  p=[stem(6,o)];g=pair(g,o,0,z+12)
  if o=='Y':p+=[stem(8,'X')]
 add(stem(n,o),('南檐接段' if o=='X' else '东山试段')+' · '+old['name'].split(' · ')[1],place(g,o,t),p,o,colors[o],{1:4,2:5,3:6,4:6,5:6,6:7,7:7,8:8}[n],'A05 枋截面、图纸09、13','南侧延续 A05，东侧取同截面。由旧高向角上过渡的区段、相交切口为试拟。')
def turns():
 for o in 'XY':
  b='Y' if o=='X' else 'X'
  for n in (1,2):
   z=58+21*(n-1)
   # Main step arms spanning the orthogonal station and the diagonal crossing
   k='K_'+o+('G' if n==1 else 'M')
   g=span(-29 if n==1 else -53,77 if n==1 else 101,10,14)
   for u,v in ([(-23,0),(0,24),(24,48),(48,72.5)] if n==1 else [(-47,0),(0,48),(48,95)]):g=gap(g,u,v)
   g=triple(notch(g.translate((0,0,z)),0,z+7),o,48,z)
   pa=['K_D2'+b+'P','K_D2BP'] if n==1 else ['K_A1D'+b,'K_A1DB']+['K_J3'+o+l for l in 'WME']
   if n==2:g=notch(g,95,z+7)
   if o=='Y':pa+=['K_X'+k[-1]]
   add(k,('南檐' if o=='X' else '东山')+' · 外转'+('瓜子栱' if n==1 else '慢栱'),place(g,o,48),pa,o,colors[o],n+3,'附件1-3、图纸09、13','从正向连到斜向的段长及合材试拟。外转卷杀参考同类。')
   if n==1:
    for l,t in zip('WME',[-23,24,72.5]):seat('K_J3'+o+l,o,t,48,72,o,k,4)
   else:seat('K_D4'+o+'W',o,-47,48,93,o,k,5,True)
   # Short inner returns
   z-=4; k='K_R'+str(n)+o
   h=span(-54,29 if n==1 else 34,10,14,False)
   for u,v in [(-48,-24),(-24,0),(0,23)]:h=gap(h,u,v)
   h=h.translate((0,0,z));h=pair(h,o,0,z+7);h=pair(h,o,-48,z+7)
   pa=['K_D2'+b+'N','K_D2BN'] if n==1 else ['K_I3'+o+a for a in 'MW']+['K_I3'+b+'C']+['K_I3B']
   if o=='Y':pa+=['K_R'+str(n)+'X',stem(n,'X')]
   add(k,('南檐' if o=='X' else '东山')+' · 里转'+('瓜子栱' if n==1 else '慢栱'),place(h,o,-48),pa,o,colors[o],n+3,'图纸09、13、同类构件','里转暂按低位回接，截段试配。')
   if n==1:
    for l,t in zip('MW',[-24,23]):seat('K_I3'+o+l,o,t,-48,68,o,k,4)
   seat('K_I'+str(2+n)+b+'C',b,-48,0,z+14,'XY','K_R'+str(n)+'Y' if o=='Y' else stem(n,'Y'),n+3)
  seat('K_D6'+o,o,-48,0,110,o,stem(3,o),6)
  seat('K_W6'+o,o,0,48,114,o,stem(4,o),6)
 for n,z in [(3,68),(4,89)]:dou('K_I'+str(n)+'B',-48,-48,z,'XY','K_R'+str(n-2)+'Y',tier=n+1)
 dou('K_C3',0,0,72,'XYB',stem(1,'Y'),tier=4)
 dou('K_C4',0,0,93,'XYB','K_BA1',tier=5)
 dou('K_C6',0,0,114,'XY','K_BA2',tier=6)
 dou('K_C7',48,48,114,'XY',stem(4,'Y'),tier=6)
def head(o,n):
 # axial t in plan, in the diagonal t is the projection onto one orthogonal axis
 d=o=='B';mult=r if d else 1
 u=21/47
 if n==1:
  s=-57 if d else 13
  low=lambda t:61.8-(t-48)*u
  high=lambda t:min(120,low(t)+20)
  # relieved nose from a rounded hollow to the bevel
  a=[(s,low(s)),(92.4,low(92.4)),(93,low(92.4)+1.3)]
  a+=curve((83.2,56.47),(76.2,63),(83.2,60.9),(82.5,high(82.5)),10)
  a+=[(0,high(0)),((61.8+20-120)/u+48,120),(s,120)] if d else [(s,high(s))]
 else:
  s=-31 if d else 13
  # Table 2-37. Provide a 0.000934 mm positive numerical offset at oblique shared faces.
  low=lambda t:81.8+1/16384-(t-48)*u
  high=lambda t:min(120,low(t)+13.4)
  a=[(s,low(s)),(113,low(113)),(113.7,low(113)+1.5),(100.4,72),(85.5,72),(85.5,high(85.5))]
  a+=[((81.8+1/16384+13.4-120)/u+48,120),(s,120)] if d else [(s,high(s))]
 g=prism([(t*mult,z)for t,z in a],10,'x')
 def slot(t,z,top,h):
  return notch(g,t*mult,z,'top' if top else 'bottom',h*mult)
 z=58+(n-1)*21
 g=slot(48,z+(9 if d else 7),False,8.625 if d else 5+e)
 g=slot(48,z+14,True,8.65)
 if d:
  g=slot(0,z+30,False,8.625)
  g=slot(0,z+35,True,8.65)
  if n==1:g=slot(-48,105,False,8.625)
 else:g=g-box(-15,24,-7,7,-5,z+24)
 if n==2:
  g=slot(95,72,True,8.65)
  g=g-box((57-e)*mult,150*mult,-7,7,84,180)-box((73-e)*mult,150*mult,-7,7,79,180)
  if not d:g=g-box(53,57,-7,7,-5,79)
 if n==1 and d:g=g^box(-53.25*r+5,145,-10,10,0,180)
 p=(['K_XG','K_YG'] if d else ['K_'+('Y' if o=='X' else 'X')+'G']) if n==1 else (['K_XM','K_YM'] if d else ['K_'+('Y' if o=='X' else 'X')+'M'])
 p+=([stem(n+1,'X'),stem(n+1,'Y')] if d else [stem(n+1,o)])
 if d and n==1:p+=[stem(5,'X'),stem(5,'Y')]
 if n==2:p+=['K_'+o+'A1']
 add('K_'+o+'A'+str(n),label[o]+(' · 头昂' if n==1 else ' · 二昂')+('' if d else '外段'),rot(g,o),p,o,colors[o],4+n,'图2-27、表2-36、表2-37、图2-35、附件1-4及1-5',('斜昂按单轴47分抬21分，折算斜向66.47分。' if d else '正向仅取轴外13分以外的段，不推定截断或昂尾。')+'昂嘴由同类与角部扫描图试拟，接合和切口未证。')
 x,y=coord(o,48)
 dou('K_A'+str(n)+'D'+o,x,y,z+14,'XYB' if d else 'XY' if n==1 else ('X' if o=='Y' else 'Y'),'K_'+o+'A'+str(n),ax='Y' if o=='X' else 'X',tier=n+4)
 if n==2:
  x,y=coord(o,95)
  dou('K_50'+o,x,y,72,'XYB' if d else 'XY','K_'+o+'A2',ax='Y' if o=='X' else 'X',tier=6,name='昂头斗')
def eaves():
 for o in 'XY':
  b='Y' if o=='X' else 'X'
  g=span(-29,124,10,14)
  for s,t in [(-23,0),(0,48),(48,95),(95,118)]:g=gap(g,s,t)
  g=notch(g.translate((0,0,79)),0,86)
  g=notch(g,48,86,'bottom')
  g=triple(g,o,95,79)
  add('K_L'+o,('南檐'if o=='X' else '东山')+' · 令栱连段',place(g,o,95),['K_50'+b,'K_50B','K_'+b+'M']+(['K_LX']if o=='Y' else []),o,colors[o],6,'图纸09、13、附件1-3','顺两处昂头斗连成一段试配，卷杀与出头参考令栱。')
  for a,t in zip('WME',[-23,48,118]):seat('K_TD'+o+a,o,t,95,93,o,'K_L'+o,6)
  t=span(-50,129,10,10.0).translate((0,0,100))
  t=pair(t,o,95,105)
  add('K_T'+o,('南檐' if o=='X' else '东山')+' · 替木试段',place(t,o,95),['K_TD'+o+i for i in 'WME']+['K_51'+b,'K_51B']+(['K_TX']if o=='Y' else []),o,colors[o],7,'图纸09、13，A05 同类','檐槫未装。外端范围按观察需要截取。')
 for o in 'XYB':
  d=o=='B';mul=r if d else 1
  p=[(57,84),(73,84),(73,79),(106,79),(108,80),(115,88),(116,90),(116,93),(57,93)]
  g=prism([(x*mul,y) for x,y in p],10,'x')
  g=notch(g,95*mul,88 if d else 86,'bottom',8.625*mul if d else 5+e)
  add('K_'+o+'Y',label[o]+' · 耍头外段',rot(g,o),['K_'+o+'A2']+(['K_LX','K_LY']if d else ['K_L'+('Y'if o=='X'else 'X')]),o,colors[o],6,'图纸09、13、A05 同类','仅装外段，试作批竹头。后段与翼角待核。')
  x,y=coord(o,95);dou('K_51'+o,x,y,93,'XY'if d else 'X'if o=='Y' else 'Y','K_'+o+'Y',tier=6)
def build():
 reseat()
 for i in range(1,9):
  for o in 'XY':rail(i,o)
 turns()
 for o in 'XYB':
  for n in (1,2):head(o,n)
 eaves()
 assert all(set(d['parents'])<=set(C)|set(A)for d in C.values())
def series():
 ks=floor+K
 T=sample(ks)|C
 if 'narrow' in sys.argv:output('narrow',T,True);return
 output('local',T,True);output('approx',snap(T),True)
 print(len(C))
if __name__=='__main__':build();series()
