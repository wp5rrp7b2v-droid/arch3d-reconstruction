"""Three-way insertion at the south-east post. All distances in 15.3 mm survey units.
Local frame x east, y south, z world. Convert the left-handed plan at serialization."""
from common import *
from form import *
from copy import deepcopy
import sys
r=sqrt(2)
e=1/64   # 0.2390625 mm at either side wall of a hypothetical cut
floor=['ES_COL','ES_P02','G_TIE']
A=base()
C={}
def rot(b,o):
 return b.rotate((0,0,{'X':0,'Y':90,'B':45}[o]))
def cylcut(o,z0,z1,w=5+e):
 return rot(box(-350,350,-w,w,z0,z1),o)
def add(k,name,b,pa,ax='X',color='bronze',tier=1,ref='表2-27、印刷页54、图纸09',note='斗口方向与位置试拟，非实测槽口。'):
 assert k.startswith('K_')and k not in C
 d=dict(name=name,ax=ax,paint=color,parents=pa.split()if type(pa)==str else pa,ref=ref,note=note,tier=tier)
 try:save(d,b.mirror((0,1,0)).translate((375,0,0)))
 except:print(k,b.status(),len(b.decompose()),b.volume());raise
 C[k]=d
def at(k):return solid(C[k]).translate((-375,0,0)).mirror((0,1,0))
def dou(k,x,y,z,sl,pa,ax='X',big=False,tier=1,name=None):
 a=ringblock(32,30,22,20,4,8,20) if big else rot(ringblock(17,16,12,10,2.5,4.5,11),ax)
 for l in sl:a=a-cylcut(l,12 if big else 7,45)
 add(k,name or ('角栌斗' if big else '三向交斗' if len(sl)==3 else '交互斗' if len(sl)==2 else '单向斗'),a.translate((x,y,z)),pa,ax,tier=tier)
def three(v,h):
 # X below Y below B only on mutually shared footprints.
 # Where only X and B overlap, preserve X all the way to the second seat.
 l=h+4.5;u=h+9.
 return [v[0]-cylcut('Y',l,240)-cylcut('B',u,240),v[1]-cylcut('X',-80,l)-cylcut('B',u,240),v[2]-cylcut('X',-80,u)-cylcut('Y',-80,u)]
def heads(a,diag,style):
 if not diag:return bracket(a*2,style)
 # Width of crosscut at the central dou is governed by its diagonal, not the width of one face
 b=bracket(a*2,'H1' if style=='G' else 'H2').rotate((0,0,-90))
 if style=='M' and 'short' not in sys.argv:
  u=48*r-12.25
  b=b-box(u,110,-8,8,14,25)-box(-110,-u,-8,8,14,25)
 return b-box(-12.25,12.25,-8,8,14,25)
def coord(o,x):return (x,0) if o=='X' else (0,x) if o=='Y' else (x,x)
label={'X':'向东','Y':'向南','B':'东南斜向'}
colors={'X':'east','Y':'south','B':'diag'}
def make():
 dou('K_D00',0,0,4,'XYB',floor,big=True)
 uncut={}
 for n,z,t,a in [(1,16,26.5,33),(2,37,48,54)]:
  prev='K_D00' if n==1 else 'K_C1'
  names=['K_'+o+str(n) for o in 'XYB']
  vv=[rot(heads(t*r+6.5 if o=='B' else a,o=='B','G' if n==1 else 'M'),o).translate((0,0,z)) for o in 'XYB']
  uncut[str(n)]=[[names[i],names[j],float((vv[i]^vv[j]).volume()*F**3)]for i,j in itertools.combinations(range(3),2)]
  for i,(o,b,k) in enumerate(zip('XYB',three(vv,z),names)):
   pa=[prev]+([] if n==1 else ['K_D1'+o+u for u in 'PN'])+names[:i]
   add(k,label[o]+(' · 头跳' if n==1 else ' · 二跳')+('斜华栱' if o=='B' else '华栱兼'+('瓜子栱' if n==1 else '慢栱')),b,pa,o,colors[o],n+1,'印刷页35、57，附件1-2、1-3，图纸09','两正向单材，斜向足材。中心搭口分层试拟，卷杀沿用同类轮廓。')
   for sign,c in [(1,'P'),(-1,'N')]:
    x,y=coord(o,t*sign);slots=o if n==1 else 'XYB' if o=='B' else 'XY'
    dou('K_D'+str(n)+o+c,x,y,z+14,slots,k,o if n==1 else ('Y' if o=='X' else 'X'),tier=n+1)
  dou('K_C'+str(n),0,0,z+14,'XYB',names[-1],tier=n+1)
 return uncut
def sample(ks):
 T={k:deepcopy(A[k])for k in ks}
 for d in T.values():d['parents']=[j for j in d['parents']if j in T]
 return T
def snap(T):
 T=deepcopy(T)
 for d in T.values():
  v=np.array(d['v']);c=np.round((v.min(0)+v.max(0))*.5).astype('f')
  d['v']=((v-c).astype('f')+c).astype(float).tolist()
 return T
if __name__=='__main__':
 uncut=make()
 output('uncut',uncut);assert min(x[2] for a in uncut.values() for x in a)>0.01
 T=sample(floor)|C
 if 'short' in sys.argv:output('short',T,True)
 else:output('pilot',T,True);output('float',snap(T),True)
 print(len(T))
