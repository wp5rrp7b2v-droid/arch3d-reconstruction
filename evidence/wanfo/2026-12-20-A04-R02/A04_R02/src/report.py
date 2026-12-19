from paper import *
from common import read,locs,add,centre,dims,checksum
from match import project
from geometry import display
import shapely as sh
J=read('projections');A=read('R01_back');U=read('countertests');rows=locs(S)
assert V['source']==checksum('reopen.json') and V['pass']
assert J['R02']['front']['upper']['198']==U['scores']['sampled']['198']
assert V['previous_contacts_retained']==1462 and V['objects']==727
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

N=read('north_check');BAY=read('seating')
assert N['scale_ok'] and BAY['passed'] and BAY['unchanged_northern_rafter_contacts']==27
def fpage():
 header(1,'北檐明间 · 视觉审核','北檐补间的上两层，各补一对斗','从北向南看，画面左为东、右为西。四只斗都放在柱心线上，顶排向中间收，次顶排向两侧展开。')
 for j,(x,t1,t2) in enumerate([(54,'图纸 19','补间铺作示意  /  正立面'),(357,'R01 北檐','顶排 1 处  /  次顶排 3 处'),(660,'R02 北檐候选','顶排 3 处  /  次顶排 5 处')]):
  lab(x+143,253,t1,T if j==2 else I,sz=22)
  rect(x,274,286,307,white if not j else fog)
  if j==0:picture('refs/front.png',x,274,286,307,(68,84,557,606))
  else:picture('renders/'+('Before' if j==1 else 'Face')+'.png',x,274,286,307)
  lab(x+143,616,t2,T if j==2 else K,b=1,w=280,sz=17.6)
 note(54,660,['按图纸范围截取枋段。青色为新增斗，金色为对照枋段。图纸 19 未注明北檐，斗位按同类图推定。'],18)
 line(54,690,946,690)
 h(54,744,'沿柱心线拆开看，四只斗分别落在哪里')
 picture('renders/Exploded.png',54,774,511,447)
 text(596,813,'斜顶枋  NF08',23,I,1)
 note(596,851,['原枋底只让开中斗，现为三斗留位。'],18,347)
 line(596,878,946,878)
 bullet(603,921,'顶排 · 新斗距中心各 23 分',jade)
 note(596,956,['承梁枋 NF06 托住这排斗，','三只斗共同上接斜顶枋。'],18,347)
 line(596,1014,946,1014)
 bullet(603,1057,'次顶排 · 新斗距中心各 46 分',jade)
 note(596,1093,['柱心横枋 NF03 托住这排斗，','柱心线上的三只斗上接承梁枋。'],18,347)
 text(596,1194,'枋栱同材及枋底让口均为试拟。',18,R,1,limit=349)
 page()
def bay():
 header(2,'北檐明间 · 合拢观察','从檐下看，四只斗藏在什么位置','两图用同一镜头，均从北侧向上看。两根檐柱之间是本轮复核的一朵补间，两侧柱头铺作保持原样。')
 picture('renders/North.png',54,221,892,420)
 lab(500,677,'两榀模型原位   /   檐椽与外转枋遮住了上部的斗',I,sz=19)
 picture('renders/Reveal.png',54,709,892,420)
 lab(500,1165,'同一视角移开遮挡   /   青色四斗在两根檐柱正中上方',T,sz=19)
 note(54,1206,['下图暂时隐藏北坡椽、撩风槫、两道外转枋和一只外转顶斗。模型内全部保留，复算时未隐藏构件。'],17.2,893)
 page()
def source_north():
 header(3,'北檐实测 · 适用范围','北明补实测支持沿用原有尺度','核对《精细测绘报告》的北立面、后檐照片和“北明补”实测行，先判断南北两侧能否采用同一组尺度。')
 a,b,r=picture('refs/north03.png',54,227,436,205,(26,0,621,237))
 outbox(a+222*r,b+44*r,210*r,142*r,T,3,1.9)
 picture('refs/rear47.png',508,227,438,205)
 lab(272,466,'图纸 03   /   北立面明间',I,sz=19)
 lab(727,466,'图 2-47   /   后檐实景',I,sz=19)
 note(54,513,['北立面下部能辨认两对侧斗。按两柱轴距换算，斗心与 R01 的横向偏差最大约 0.66 分。','后檐照片可核对铺作所在位置，但不能辨清上两层的每一个斗位。'],19,887)
 line(54,580,946,580)
 h(54,629,'北檐明间的五项读数')
 text(946,629,'单位为毫米    /    差值取模型减实测',16.8,K,0,'right')
 rows=[['量取项目','北明补实测','模型换算','差值']]
 for label,o in zip(['瓜子栱半露长','慢栱半露长','令栱，按半露长读','一、二跳总出跳  R','一、二跳总出跳  L'],N['table']):
  dt=o['trial_minus_observed_mm']
  rows.append([label,str(o['observed_mm']),str(o['trial_mm']),f'{dt:+g}'.replace('-','−')])
 for j,row in enumerate(rows):
  y=653+j*49
  rect(54,y,892,49,I if not j else ash if j%2 else B)
  for n,(x,entry)in enumerate(zip([76,528,737,914],row)):
   text(x,y+32,entry,19,white if j==0 else (T if n==3 else I),1 if j==0 or n==3 else 0,'right' if n else'left')
 note(54,991,['以 1 分合 15.3 毫米、中间交叉材厚 10 分试算。58 分和 105 分两档栱长，扣去中材再折半，','分别得 367.20 和 726.75 毫米。令栱表头同时收半露长和全长，未把北侧 371 与南侧 897 直接相比。'],18,889)
 rect(54,1060,892,101,P)
 note(74,1099,['北明补两侧出跳实测 735、739 毫米，南明补为 727、726 毫米。沿用北侧 48 分的设计取值。','这些读数支持沿用原有尺度，不能据此把上层的栱形、斗位或暗槽认定为北檐逐件实测结果。'],17.8,855,I,30)
 note(54,1202,['原书 PDF 第 87、284、329、331–333 页，附件 1-2 至 1-4。南明补对照见第 330、332 页。'],16.5,886)
 page()
def p2():
 header(4,'图纸 19 · 三向定位','次顶排有七只斗，正面只见五处','把同一高度的斗分开看。外转、柱心、里转这三处的中斗在正面重叠，不能用可见位置代替件数。')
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
 note(54,635,['最高层在侧面只见柱心一处。次顶排最外两端在平面上也只出现在柱心线上。','保留原有斗位后，四处缺位均可补在中线上。平面图未逐件标出高度，模型用于检验这一推断。'],19,887)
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
   dy=cy-u*r-7
   line(x+65,dy,x+395,dy,'#d3cabc',1,3)
   text(x+49,dy+5,str(u).replace('-','−'),15,K,1,'right')
  for k,d in S.items():
   if not k.startswith('NI_D') or abs(dims(d)[0,2]-z)>.1:continue
   fc=jade if k in add else rust
   pth(project(d,(1,0)),lambda q,t:(cc+(700-q)*r,cy-7-t*r),fc,white,1.1)
  lab(cc,1094,'沿柱心线  3 只' if not m else '外转 1 只    /    柱心 3 只    /    里转 3 只',I,sz=18)
 rect(54,1125,892,104,P)
 note(74,1163,['两张分层图取自 Blender 回读网格，画面左为北，右为南。竖向为面阔，上东下西，标数单位为分。','青色为新增，棕色为保留。沿用 A04 的换算，每分为 15.3 毫米，图上读数仅用于区分斗位。'],18,854)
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
 header(5,'正面轮廓 · 同尺度叠合','补斗解决了大部分差异','固定投影坐标与裁取范围，比较图纸 19 的上部正面轮廓。白边内的彩线来自模型，深红色为原图。')
 against(A,54,241,435,'#bd6536');against(S,511,241,435,'#099d92')
 lab(271.5,472,'R01 北檐  ·  原枋与原斗',R,sz=20)
 lab(728.5,472,'R02  ·  连续上缘、下缘卷杀',T,sz=20)
 x0,y0,r=picture('refs/mid13.png',54,505,304,115,(448,242,726,347))
 for x,y in [(537,265),(636.5,265),(487,315),(686.5,315)]:
  outbox(x0+(x-19)*r,y0+(y-13)*r,38*r,26*r,jade,3,1.8)
 text(387,529,'图纸 13   /   明间剖面局部',19,I,1)
 note(387,562,['框出四处补位。按柱距换算，候选上两排与图示斗心的横向偏差','最大约 0.33 分。两图来自同一本报告，均作为同类参照。'],17.2,559,K,29)
 h(54,671,'不同斗位与栱形的对照')
 scor=U['scores']
 choices=[('R01 北檐','原斗位，直枋',J['R01']['front']['upper']),('补斗对照','只补四斗并调整上方让口，保留下方直枋',scor['plain']),('凹口对照','套用旧栱上下缘，顶面出现凹口',scor['notched']),('平顶对照','沿用旧栱下缘，改为连续上缘',scor['level']),('圆弧对照','手定下缘控制点，保留连续上缘',scor['round']),('R02 候选','连续上缘，下缘按图纸 19 长栱右端取形',scor['sampled'])]
 for i,(nm,desc,q)in enumerate([('方案','比较条件',None)]+choices):
  y=696+i*43;fc=white if i==0 else T if i==6 else I
  rect(54,y,892,43,I if i==0 else P if i==6 else ash if not i%2 else B)
  for xx,tt,jj,ww in [(72,nm,1,170),(248,desc,0,488),(923,'重合度'if not q else score(q['198']),1,157)]:
   text(xx,y+28,tt,18.5,fc,jj,'right' if xx==923 else 'left',ww)
 note(54,1028,['手定圆弧高约 0.36 个百分点。现有图示不足以判定真实曲线，保留能回查图上取样点的版本。','同一图纸同时参与取形和对照，90.6% 仅表示二维轮廓相合程度，无法验证实物复原精度。'],18.5,891,I,31)
 line(54,1088,946,1088)
 note(54,1125,['计算方法  /  取模型标高 96 分以上的投影区域，比较轮廓交集与并集的面积比。固定灰度阈值 198，','另测 155、180、215，R02 在 90.5% 至 90.7% 之间。同样截取的侧面与俯视轮廓，修正前后相同。','轮廓对照隐去外转通枋、顶层通枋和蜀柱。裁取方式详见复算文件。'],17.2,890,K,29)
 page()

def inset(x,y,original):
 from common import solid
 # Section passes 0.05 fen off centre, through the bearing strip and the dou throats.
 def section(k,old=False):
  obj=solid((A if old else S)[k]).transform(((-1,0,0,0),(0,0,1,0),(0,1,0,0)))
  return sh.union_all([sh.Polygon(t) for t in obj.slice(700.05).simplify(.001).to_polygons()])
 shift=lambda u,v:(x+201+u*4.62,y+64+(134-v)*4.62)
 wall=section('X_NF08',original)
 crop(x,y,402,124)
 rect(x,y,402,124,'#edeae4')
 for k,g,paint in [('top',wall,'#c18e5a'),('below',section('X_NF06'),'#e1b888')]:
  pth(g,shift,paint,'#61422e',1)
 for k in ['NI_D5C','NI_D5W','NI_D5E']:
  g=section(k)
  hit=g.intersection(wall)
  if k!='NI_D5C': assert (hit.area>1)==original
  pth(g,shift,rust if k=='NI_D5C' else T,white,.9)
  if hit.area>.01:pth(hit,shift,'#ba3524',white,1.1)
 stop()
 text(x+201,y+22,'斜顶枋',14.5,I,1,'mid')
 text(x+201,y+114,'承梁枋',14.5,I,1,'mid')
def close():
 header(6,'试装复核 · 适用范围','四只新斗都有下承和上托','先核对北檐单朵 40 件，再将候选放回明间两榀。重开 Blender 后读取全部 727 件，逐对复算。')
 picture('renders/Stack.png',54,229,465,290)
 inset(544,229,True);inset(544,417,False)
 lab(745,385,'直接补斗  /  红色为相交部分',R,sz=17.7)
 lab(745,572,'枋底让位  /  青色为顶排新斗',T,sz=17.7)
 lab(286,559,'柱心三枋与六只斗  /  合拢',I,sz=18)
 lab(500,617,'右图沿柱心线附近纵切，截取相同范围。上图保留原斜顶枋，下图为 R02 候选。',K,0,873,17.3)
 h(54,673,'枋底为何需要让位')
 note(54,716,['保留原枋底时，顶排两只新斗各与斜顶枋相交约 329.6 万立方毫米。将原来 17 分宽的让口扩至','63 分后，四只新斗共八处上下接面均贴合。斜顶枋的顶面和 27 根北檐椽的接触保持原样。'],18.6,890)
 line(54,776,946,776)
 for j,(k,v) in enumerate([
  ('原有接触','原 1,462 对接触全部保留。承梁枋与斜顶枋的直接接触投影由 0.920 减至 0.812 平方米。'),
  ('新增接触','每只新斗底部接触投影约 28,091 平方毫米，顶部约 39,795 平方毫米。'),
  ('源网格','共检查 263,901 对构件。无相交量大于 0.01 立方毫米的构件对，无放入阻塞。'),
  ('重开复核','沿用 R01 的 288 对浮点微小相交，最大竖向侵入 0.00162 毫米，未新增。'),
  ('保持不变','原有 720 件几何不动，包括南檐补间、两侧梁架、七道槫和 216 件椽与飞椽。')]):
  y=815+j*40;text(54,y,k,17.7,T,1);text(182,y,v,17.8,I,limit=762)
 rect(54,1005,892,150,D)
 text(74,1040,'同一组斗位有两种可装入的让口',20,R,1)
 note(74,1075,['另试三个分开的让口，单朵也能装入，两枋直接接触投影约 0.840 平方米。为保持南北外观一致，','本次送审沿用连续让口。两种方案都没有实物暗槽证据，接触面积不能代替受力验证。','里转三只原斗的上承材未定。下层两处进深读图差约 1 分和 2 分，东、西缝下六椽栿标高本轮未改。'],17.3,850,I,28)
 note(54,1196,['资料  /  刘畅、廖慧农、李树盛《山西平遥镇国寺万佛殿与天王殿精细测绘报告》图纸 13、19（PDF 第 294、302 页）。','模型  /  GitHub 归档 PR #97 的 R01。南檐已通过的视觉结论保留，北檐候选单独送审。'],16,890,K,28)
 page()
fpage();bay();source_north();p2();p3();close();c.save()
