from paper import *
from common import read,locs,add,centre,dims,checksum
from match import project
from geometry import display
import shapely as sh
J=read('projections');A=read('A04_back');U=read('countertests');rows=locs(S)
assert V['source']==checksum('reopen.json') and V['pass']
assert J['R01']['front']['upper']['198']==U['scores']['sampled']['198']
assert V['previous_contacts_retained']==1454 and V['objects']==723
ash='#eeeae2';taupe='#806857';jade='#0b796e';gold='#b8722c';fog='#eff0ed';cream='#f8f5ed';rust='#8d4532'
def lab(x,y,s,fc=I,b=1,w=None,sz=20):text(x,y,s,sz,fc,b,'mid',w)
def note(x,y,ss,sz=19,w=880,clr=K,st=31):lines(x,y,ss,sz,clr,st,w)
def bullet(x,y,t,fc):
 circle(x,y-6,6,fc);text(x+16,y,t,18,I,1)
def tag(x,y,no,title,msg):
 text(x,y,no,17,T,1)
 text(x+74,y,title,21,I,1)
 text(x,y+31,msg,18,K,limit=305)
def pth(g,fn,fc,sc=None,lw=1,alpha=1):
 if g.is_empty:return
 c.saveState();c.setFillAlpha(alpha);c.setStrokeAlpha(alpha)
 if fc:c.setFillColor(col(fc))
 if sc:c.setStrokeColor(col(sc))
 c.setLineWidth(lw);c.setLineJoin(1)
 for a in sh.get_parts(g):
  if a.geom_type!='Polygon':continue
  p=c.beginPath()
  for loop in [a.exterior,*a.interiors]:
   for j,v in enumerate(loop.coords):
    x,y=fn(*v);(p.moveTo if not j else p.lineTo)(x,H-y)
   p.close()
  c.drawPath(p,fill=int(bool(fc)),stroke=int(bool(sc)),fillMode=0)
 c.restoreState()
def outbox(x,y,w,h,fc=R,r=6,lw=1.7):
 c.saveState();c.setStrokeColor(col(fc));c.setLineWidth(lw);c.roundRect(x,H-y-h,w,h,r,fill=0,stroke=1);c.restoreState()
def score(x):return f'{x*100:.1f}%'
def fpage():
 header(1,'南檐明间 · 视觉审核','上两排补四只斗，位置都在柱心线上','正面最上排由一处变为三处，次顶排由三处变为五处。自下而上共 1、3、3、3、5、3 处。')
 for j,(x,t1,t2) in enumerate([(54,'图纸 19','原图 · 正立面'),(357,'A04 原版','最上排 1 处  /  次顶排 3 处'),(660,'R01 候选','最上排 3 处  /  次顶排 5 处')]):
  lab(x+143,253,t1,T if j==2 else I,sz=22)
  rect(x,274,286,307,white if not j else fog)
  if j==0:picture('refs/front.png',x,274,286,307,(68,84,557,606))
  else:picture('renders/'+('Before' if j==1 else 'Face')+'.png',x,274,286,307)
  lab(x+143,616,t2,T if j==2 else K,b=1,w=280,sz=17.6)
 note(54,661,['按图纸范围截取枋段。青色为新增斗，金色标出本轮比较的枋段。合拢后的接触见第 4 页。'],18)
 line(54,690,946,690)
 h(54,744,'沿柱心线拆开看，四只斗分别落在哪里')
 picture('renders/Exploded.png',54,774,511,447)
 text(600,819,'斜顶枋  F08',23,I,1)
 note(600,854,['枋底从容纳一只斗改为容纳三只。'],18,340)
 line(600,880,946,880)
 bullet(607,921,'最上排 · 左右各一只',jade)
 note(600,956,['落在承梁枋 F06 上，托住斜顶枋。','两只斗距中心各 23 分。'],18,342)
 line(600,1014,946,1014)
 bullet(607,1058,'次顶排 · 左右各一只',jade)
 note(600,1093,['落在柱心横枋 F03 上，托住承梁枋。','两只斗距中心各 46 分。'],18,342)
 text(600,1194,'斗位有图可对，枋形与让口仍属推拟。',18,R,1,limit=347)
 page()
def p2():
 header(2,'图纸 19 · 三向定位','次顶排有七只斗，正面只见五处','把同一高度的斗分开看。外转、柱心、里转这三处的中斗在正面重叠，不能用可见位置代替件数。')
 rect(54,230,432,321,white);rect(514,230,432,321,white)
 # Projected plan lines are shown in the plate orientation: facade vertical, depth left to right.
 ax,ay,sc=picture('refs/side19.png',54,230,432,321,(18,20,570,533))
 for py in (64,157):
  u=315.5;outbox(ax+(u-40)*sc,ay+(py-30)*sc,80*sc,58*sc,jade,4,2)
 bx,by,ps=picture('refs/plan.png',514,230,432,321,(45,13,590,469))
 for st in [-46,-23,23,46]:
  circle(bx+347*ps,by+(241+st*3.8854)*ps,13,None,jade,3)
 lab(270,589,'侧立面  /  框内为柱心线上两层',T,sz=19)
 lab(730,589,'俯视平面  /  圈出四个横向位置',T,sz=19)
 note(54,635,['最高层在侧面只见柱心一处。次顶排最外两端在平面上也只出现在柱心线上。','保留原有斗位后，四处缺位均可补在中线上。原图没有逐件标出高度，模型用于核对这一推断。'],19,887)
 line(54,695,946,695)
 for m,z in enumerate([131,110]):
  x=54+m*460;cc=x+216;cy=904;r=2.14
  text(x,744,'最上排   ·   3 只斗' if not m else '次顶排   ·   7 只斗',22,I,1)
  rect(x,764,432,292,ash)
  for y,t in [(-48,'外转'),(0,'柱心'),(48,'里转')]:
   cx=cc+y*r
   line(cx,786,cx,1023,'#c2b9a9',1.4,4)
   lab(cx,1040,t,T if y==0 else K,sz=16)
  for u in [-46,-23,0,23,46]:
   dy=cy+u*r-7
   line(x+65,dy,x+395,dy,'#d3cabc',1,3)
   text(x+49,dy+5,str(u).replace('-','−'),15,K,1,'right')
  for k,d in S.items():
   if not k.startswith('I_D') or abs(dims(d)[0,2]-z)>.1:continue
   fc=jade if k in add else rust
   pth(project(d,(1,0)),lambda q,t:(cc+q*r,cy-7+t*r),fc,white,1.1)
  lab(cc,1094,'沿柱心线  3 只' if not m else '外转 1 只    /    柱心 3 只    /    里转 3 只',I,sz=18)
 rect(54,1125,892,104,P)
 note(74,1163,['两张分层图取自 Blender 回读网格，方向同俯视平面。横向为进深，竖向为面阔，标数单位为分。','青色为新增，棕色为保留。沿用 A04 的换算，每分为 15.3 毫米，图上读数仅用于区分斗位。'],18,854)
 page()
def against(model,x,y,w,fc):
 cropbox=(70,95,555,307);hh=w*212/485
 a,b,r=picture('refs/front.png',x,y,w,hh,cropbox)
 q=display(model,'plate');f=sh.union_all([project(d,(0,2))for d in q.values()],grid_size=.0001)
 crop(x,y,w,hh)
 fn=lambda p,z:(a+(312.5+4.09375*p)*r,b+(686.4375-4.09375*z)*r)
 pth(f,fn,None,'#ffffff',3.55,.95);pth(f,fn,None,fc,2.0,1)
 stop()
def p3():
 header(3,'正面轮廓 · 同尺度叠合','补斗解决了大部分差异','固定投影坐标与裁取范围，比较图纸 19 的上部正面轮廓。白边内的彩线来自模型，深红色为原图。')
 against(A,54,241,435,'#bd6536');against(S,511,241,435,'#099d92')
 lab(271.5,472,'A04  ·  原枋与原斗',R,sz=20)
 lab(728.5,472,'R01  ·  连续上缘、下缘卷杀',T,sz=20)
 note(54,519,['模型补足斗位后，直枋也能得到较高的正面重合度。再看原图两端，能辨认下缘卷杀，','而沿用旧栱样式会在上缘多出凹口。候选按长栱段右侧外缘取曲线，两侧对称试装。'],19,889)
 h(54,626,'同一批斗位，分别试了哪些栱形')
 scor=U['scores']
 choices=[('A04 原版','原斗位，直枋',J['A04']['front']['upper']),('补斗对照','只补四斗并调整上方让口，保留下方直枋',scor['plain']),('初版试装','套用旧栱上下缘，顶面出现凹口',scor['notched']),('平顶对照','沿用旧栱下缘，改为连续上缘',scor['level']),('圆弧对照','手定下缘控制点，保留连续上缘',scor['round']),('R01 候选','连续上缘，下缘按图纸可见端取形',scor['sampled'])]
 for i,(nm,desc,q)in enumerate([('方案','比较条件',None)]+choices):
  y=649+i*48;fc=white if i==0 else T if i==6 else I
  rect(54,y,892,48,I if i==0 else P if i==6 else ash if not i%2 else B)
  for xx,tt,jj,ww in [(72,nm,1,170),(248,desc,0,488),(923,'重合度'if not q else score(q['198']),1,157)]:
   text(xx,y+31,tt,18.5,fc,jj,'right' if xx==923 else 'left',ww)
 note(54,1028,['手定圆弧略高 0.3 个百分点。现有图示不足以判定真实曲线，本次保留能回查图上取样点的版本。','同一图纸同时参与取形和对照，90.6% 仅表示二维轮廓相合程度，无法验证实物复原精度。'],18.5,891,I,31)
 line(54,1088,946,1088)
 note(54,1125,['计算方法  /  取模型标高 96 分以上的投影区域，比较轮廓交集与并集的面积比。固定灰度阈值 198，','另测 155、180、215，R01 在 90.5% 至 90.7% 之间。同样截取的侧面与俯视轮廓，修正前后相同。','轮廓对照隐去外转通枋、顶层通枋和蜀柱。裁取方式详见复算文件。'],17.2,890,K,29)
 page()
def p4():
 header(4,'实装核验 · 证据范围','四只新斗均有下承，也有上托','重开 Blender 后，南檐补间局部 40 件与两榀全架 723 件均能接通。三道枋仅在补间范围内改形。')
 rect(54,225,413,439,fog);picture('renders/All.png',54,225,413,439)
 rect(485,225,461,261,fog);picture('renders/Stack.png',485,225,461,261)
 picture('refs/mid13.png',485,503,461,161,(433,245,739,352))
 lab(260,699,'南檐局部实装  /  长材截段',I,sz=18)
 lab(715,699,'柱心三枋合拢  /  图纸 13 明间局部',I,sz=18)
 note(54,748,['直接加斗会使顶排两只新斗与斜顶枋相交。将枋底原有让口从 17 分扩至 63 分后，四只新斗的','八处接面均贴合。承梁枋与斜顶枋仍直接接触，面积由约 0.920 平方米减至 0.812 平方米。'],19,890)
 line(54,808,946,808)
 for j,(k,v) in enumerate([
  ('接触检查','每只新斗的底面接触约 28,091 平方毫米，上面约 39,795 平方毫米。'),
  ('原有接触','保留原 1,454 对，新增 8 对。1,342 处指定承接全部找到，无孤件或放入阻塞。'),
  ('源网格','检查 261,003 对构件。没有一对的相交体积超过 0.01 立方毫米。'),
  ('重开读回','原有 288 对微小相交未增加，最大竖向侵入 0.00162 毫米，低于 0.003 毫米。'),
  ('保持不变','其余 716 件几何不动，含北檐补间、东缝和西缝、七道槫及 216 件椽与飞椽。')]):
  y=846+j*40;text(54,y,k,18,T,1);text(180,y,v,18,I,limit=764)
 rect(54,1032,892,126,D)
 text(74,1068,'待核实',20,R,1)
 note(74,1101,['图示支持斗位，尚不能断定栱与枋同材或采用通长让口。里转三只原斗的上承材仍未确定。','低层有两处进深读图差约 1 分、2 分。东、西缝下六椽栿底标高偏差和北檐上部未在本轮处理。'],17.5,850,I,29)
 note(54,1198,['资料  /  刘畅、廖慧农、李树盛《山西平遥镇国寺万佛殿与天王殿精细测绘报告》','图纸 13、19（PDF 第 294、302 页）。模型为几何试装，未作受力或历史原状验证。'],16.5,890,K,27)
 page()
fpage();p2();p3();p4();c.save()
