"""A04 owner review pages. Reopen data only. Rendered at portrait A4-like aspect."""
from paper import *
F=15.3
outline=json.load(open('outline_check.json'))
pilot=json.load(open('pilot_verified.json'))
n=V['objects'];assert n==719 and V['specified']==1334
def ptext(x,y,string,w,sz=19,bold=0,fc=I):
 text(x,y,string,sz,fc,bold,limit=w)
def figtitle(x,y,label,sub,width):
 text(x,y,label,22,I,1,limit=width)
 text(x,y+31,sub,17,K,limit=width)
def dim(x1,x2,y,l):
 line(x1,y,x2,y,T,1.5)
 for x in [x1,x2]:line(x,y-11,x,y+11,T,1.5)
 rect((x1+x2)/2-103,y-16,206,31,B)
 text((x1+x2)/2,y+6,l,18,T,1,'mid')
header(1,'明间试装','两榀梁架怎样连成一间','从东南方向看，近处是南檐，远处是北檐。图中暂时隐藏椽子，露出横跨两榀的七道槫。')
picture('Wanfo_A04_Frame.png',54,226,892,652)
for i,(num,title,sub) in enumerate([('4.437 米','东西两榀的柱心距','明间面阔，按 290 分归整'),('10.710 米','每榀前后檐的柱心距','进深 700 分，沿用 A03'),('719 件','可逐件选择的木构','含 216 件取样椽和飞椽')]):
 x=54+i*302
 text(x,946,num,39,T,1);text(x,986,title,22,I,1);text(x,1020,sub,18,K)
line(54,1051,946,1051)
badge(54,1101,'本次装配证明了什么')
lines(54,1146,['两榀之间的阑额、各层横材和七道槫均已接通。南北檐各有一朵补间，均可沿接触面回到两根檐柱。','按当前槽口试配，所有构件能依次从上方落位。测绘叠图仍有高度差，里转顶斗以上的承接也未复原。'],20,I,36)
text(54,1233,'范围只到明间及两端截段。两侧次间、角部、围护、瓦面和基础均未加入。',17,K)
page()
header(2,'南檐与补间','两柱之间，补间只出两跳','两端是柱头铺作，中间这朵以阑额上的短蜀柱起步。短蜀柱下方没有通到地面的第三根柱子。')
picture('renders/South.png',54,230,892,450)
# Camera 02 is centered along the facade, with ±221 fen and 1.11 framing.
q=892/(442*1.11)
dim(500-145*q,500+145*q,704,'柱心距 4,437 毫米')
for x,label in [(500-145*q,'西缝柱头'),(500,'南檐补间'),(500+145*q,'东缝柱头')]:text(x,750,label,20,I,1,'mid')
line(54,784,946,784)
figtitle(54,834,'测绘图纸 13 的明间局部','供辨认两缝及中轴位置，视向与上图不同。',432)
picture('refs/mid13.png',54,897,428,228)
figtitle(513,834,'从檐下看补间','斜顶枋下的斗已补入，椽面高度保持不变。',433)
picture('renders/Infill.png',513,897,433,228,fit='cover')
lines(54,1174,['复核图纸 19 后，修正了初稿把外转枋和斜顶枋直接叠放的做法。南北檐各补三只斗，分别放在','两处柱头和一处补间的轴线上。每只斗都同时与上下枋接触，横向数量仍为试拟。'],19,K,33)
page()
header(3,'补间侧视','头跳收短，二跳伸入殿内','左为檐外，右为殿内。两图都看南侧补间。左图用于看轮廓，右图沿中轴剖开看交接。')
figtitle(54,266,'图纸 19 与模型的投影','青线为回读模型的外轮廓，底图为原书侧立面。',432)
figtitle(515,266,'南檐补间的实际模型剖面','蓝绿为二跳华栱，浅褐为贯穿两榀的长材。',431)
boxdim=(54,337,430,416);rect(*boxdim,white)
x0,y0,zs=picture('refs/side19.png',*boxdim)
ox,oy=outline['origin'];ss=outline['scale']
for pts in outline['paths']:
 c.saveState();c.setLineWidth(1.72);c.setStrokeColor(col('#009989'));p=c.beginPath()
 for i,(yy,zz) in enumerate(pts):
  xx=x0+zs*(ox+ss*yy);y=y0+zs*(oy-ss*zz)
  (p.moveTo if not i else p.lineTo)(xx,H-y)
 c.drawPath(p,fill=0,stroke=1);c.restoreState()
def proj(y,z):return 739+y*2.52,765-z*2.52
rect(514,337,432,486,'#f3eee5')
for k,row in S.items():
 if not (k.startswith('I_') or k.startswith('X_F0') or k=='X_P02'):continue
 fc=T if k=='I_H2' else '#dfbe92' if k.startswith('X_') else '#83422e' if k in ['I_H1','I_Y'] else '#ae6c4d' if row['paint']=='block' else '#cb8a5d'
 draw(k,proj,fc,'#50362d',.9)
for k,x,z,u,v,s,dir in [('D4A',-48,114,563,421,'上斗','right'),('Y',-60,79,559,547,'耍头','right'),('H1',-20,38,590,690,'头跳','right'),('H2',18,61,879,628,'二跳','left'),('P',0,12,851,735,'蜀柱','left')]:
 leader(*proj(x,z),u,v,s,T if k=='H2' else I,dir)
text(55,794,'比对时省去短柱及示意图未画出的上层通枋。',17,K,limit=430)
text(55,823,'本图只检验轮廓，不用于判定实物尺寸。',17,K)
line(54,855,946,855)
for j,(t,desc) in enumerate([('01   下部','底斗直接落在斗子蜀柱上，头跳华栱向外出半截。短柱的高度、截面与上下直榫均为试拟。'),('02   中部','二跳华栱穿过中线，内端作里转第一跳。上方批竹式耍头再向内伸出，形成里转第二跳。'),('03   上部','外侧补间借外转枋和上斗接至斜顶枋。檐槫由柱头托住，补间没有直接托住檐槫。')]):
 yy=911+j*74;text(54,yy,t,20,T,1);ptext(196,yy,desc,750,19,0,I)
rect(54,1112,892,118,D)
text(76,1153,'仍需核对的分件',21,R,1)
lines(76,1186,['补间慢栱与柱心下枋、里转令栱与里转枋各按一根木料刻出轮廓试装，原件如何分段仍未知。','每朵里侧上层保留三只斗，斗口上方暂空，未自行补设穿过上六椽栿的横枋。'],18,I,28,844)
page()
header(4,'测绘核对与结果','模型接通了，槫心仍高于图线','以前后柱顶两点做等比定位，未用槫心反调模型。下面的青圆来自模型，黑色圆环来自原图。')
labels=['南檐槫','下平槫','上平槫','脊槫','上平槫','下平槫','北檐槫']
for j,label in enumerate(labels):text(219+j*109,264,label,17,I,1,'mid')
for row,fi in enumerate([11,12]):
 rec=Dg[str(fi)];yy=290+row*169
 text(55,yy+32,'图纸 '+str(fi),20,T,1)
 text(55,yy+68,('明间东缝','明间西缝')[row],18,I)
 for j in range(7):
  x=219+j*109;size=100
  qx,qy,q=picture('refs/p%02d_%d.png'%(fi,j),x-50,yy,size,size)
  rx,ry=rec['projected_centres'][j];gx,gy=rec['seed_pixels'][j]
  cx=qx+(rx-round(gx)+44)*q;cy=qy+(ry-round(gy)+44)*q
  a,b=np.array(rec['pillar_pixels']);r=9*np.linalg.norm(b-a)/700*q
  circle(cx,cy,r,'',T,1.9);circle(cx,cy,2,T)
  text(x,yy+129,'+%.1f'%(-rec['model_minus_drawing_px'][j][1]),18,T,1,'mid')
lines(54,642,['图下注记为模型高出原图的像素数。东缝平均高 8.43 像素，西缝平均高 11.93 像素。按各图柱距','粗折约 49 和 64 毫米。两图同出一份报告，选点、线宽和标高基准均会影响结果，不能当成实测误差。'],19,K,32)
line(54,709,946,709)
badge(54,758,'几何装配检查通过')
rows=[('南檐先试','140 件、231 处指定接触全部检出。移除短蜀柱后，底斗等 7 件失去向下通路。'),('整架回读',f'{n} 件均为单一闭合网格。指定接触 {V["specified"]:,} 处全部保留，另检出 {V["found"]-V["specified"]} 处接触。'),('落座与次序','七道槫共 14 处替木支座。每坡 27 行，共 324 处椽端落座，竖直落位顺序无循环。'),('计算容差','接触投影至少 100 平方毫米，缝差小于 0.003 毫米。回读最大压入约 0.00162 毫米。')]
for i,(t,sub)in enumerate(rows):
 y=806+i*53
 text(54,y,t,19,T,1);ptext(196,y,sub,750,19)
line(54,1000,946,1000)
badge(54,1047,'保留的差异与依据',R)
lines(54,1086,['面阔取图纸 13 的 4,437 毫米，表 2-4 的实测均值为 4,481.3 毫米。西缝 14 件长度取附件记录。','檐槫沿用东端直线。依附件 1-4 右侧测线，模型第三、四跳合计较西端记录南多 9、北少 14 毫米。'],18,I,31)
lines(54,1165,['资料依据　刘畅、廖慧农、李树盛《山西平遥镇国寺万佛殿与天王殿精细测绘报告》，图 2-27、图纸 10 至 13','及 19，表 2-3 至 2-5、2-25、2-28、2-43，附件 1-2 至 1-4、1-6、1-8、1-9。图版为用户所供扫描件局部。'],16,K,25)
text(54,1226,'形制参照　山西文物数字博物馆《万佛殿》铺作部分    szbwgvue.chwhyun.cn/wanfodian/',16,T)
c.linkURL('https://szbwgvue.chwhyun.cn/wanfodian/',(32,58,555,80),relative=0)
page();c.save()
