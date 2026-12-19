from summary import *
import html,base64
import fitz
from PIL import Image
W,H=1120,1536
ink='#142F38';slate='#445F66';teal='#066C66';navy='#2C4C78';amber='#A04914';verm='#B43821';rose='#BD2541';pale='#CFDCD9';paper='#F8F8F4';white='#FFFFFF'
out=[];page=0
def txt(x,y,s,sz=24,c=ink,b=0,align='start',space=0):
 out.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, Noto Sans CJK SC" font-size="{sz}" font-weight="{700 if b else 400}" fill="{c}" text-anchor="{align}" letter-spacing="{space}">{html.escape(str(s))}</text>')
def line(x1,y1,x2,y2,c=pale,w=1.6,dash='none'):
 out.append(f'<path d="M {x1} {y1} L {x2} {y2}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}" />')
def rect(x,y,w,h,c):
 out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" />')
def dot(x,y,r,c):out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def pic(x,y,w,h,fn):
 r=base64.b64encode(Path(fn).read_bytes()).decode()
 out.append(f'<image x="{x}" y="{y}" width="{w}" height="{h}" xlink:href="data:image/png;base64,{r}" preserveAspectRatio="xMidYMid meet"/>')
def start(p,sub,title):
 global page,out
 page=p
 out=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
 rect(0,0,W,H,paper);rect(0,0,W,10,teal)
 txt(56,62,'平遥镇国寺万佛殿    /    V003 C02',24,teal,1)
 txt(1064,62,sub,23,slate,0,'end')
 line(56,86,1064,86,ink,1.6)
 txt(54,158,title,46,ink,1)
def finish(msg):
 txt(56,1443,msg,19.5,slate)
 line(56,1467,1064,1467,slate,1.3)
 txt(56,1507,'整殿模型复核   R2     ·     2026 年 12 月 13 日',20,slate)
 txt(1064,1507,f'{page:02d}    /    05',21,teal,1,'end')
 out.append('</svg>');Path(f'follow/page{page}.svg').write_text(''.join(out))
def row(i,y,h,name,lines,clr=teal,ww=321,sz=22.5):
 line(56,y,1064,y)
 txt(57,y+h/2+9,f'{i:02d}',25,clr,1)
 txt(116,y+h/2+9,name,24.5,ink,1)
 for j,t in enumerate(lines):
    txt(ww,y+h/2+8+(j-(len(lines)-1)/2)*34,t,sz,slate)
def lab(x,y,t,c):rect(x,y-18,21,21,c);txt(x+35,y,t,21.5,ink,1)
start(1,'整体结果   /   只读检查','屋顶和柱架在模型里没有接上')
txt(56,215,'本次共归纳出 22 类事项。同一个问题在多处重复出现，只计一次。',25,slate)
for x,k,c,l,detail in [(56,'10',verm,'已定位的问题','几何相冲突或与图纸不符'),(406,'05',amber,'缺件或简化','只有外包形状或缺少实物细节'),(763,'07',teal,'待核实事项','仍需补证据或做装配试验')]:
 txt(x,307,k,59,c,1);txt(x+95,303,l,25,ink,1);txt(x,351,detail,21.5,slate)
line(56,387,1064,387)
rect(56,411,1008,518,white);pic(64,422,992,490,'audit/iso.png')
lab(62,973,'柱架组  291 件',teal);lab(293,973,'屋顶组  276 件',navy);lab(524,973,'补间下部  6 组 × 4 件','#CC501F');lab(850,973,'孤立支托  4 件',rose)
txt(56,1021,'按几何连通性着色。为看清内部，图中隐藏了墙、门窗、屋面外壳和部分檐脊。数量按全部网格计。',19.2,slate)
line(56,1054,1064,1054)
txt(56,1110,'595 个网格分成 12 个互不接触的部分',31,ink,1)
txt(56,1161,'即使把相互穿插也视为接通，屋顶组仍无法连到柱架组。南北檐的六组补间下部',24,slate)
txt(56,1201,'各自悬空，另有四个平梁支托完全孤立。将容差从 0.01 放宽到 1 毫米后，分组仍相同。',24,slate)
rect(56,1242,1008,140,'#E4F0EC');rect(56,1242,7,140,teal)
txt(82,1292,'优先验证从柱架到屋顶能否逐层接上。',27,teal,1)
txt(82,1340,'选一榀梁架连同邻近补间和檐口，校核位置、形制和搭接，再决定能否复制到别处。',22.5,ink)
finish('本次只核对 C02 数字模型。网格数量不等于原殿木件数量，几何连通也不能证明真实承载。')
start(2,'已定位的问题   /   01 – 10','哪些问题已经有证据？')
txt(56,211,'尺寸单位为毫米。数值来自原始网格、测绘表或同向剖面对照，不能作为施工尺寸。',23,slate)
q=[
('柱头到屋顶',['柱头上方的 16 根临时短木均只碰到二昂，另一端未接到','上部构件。屋面组与柱架组之间缺少连续的几何连接。']),
('两套梁架重叠',['6 根临时梁与保留梁架测得 62 对重叠，涉及 51 件保留构件。','东缝脊槫与临时四椽栿在中心竖线上重叠约 208.7。']),
('平梁与蜀柱',['4 根平梁支托下端悬空 25、上端悬空 20。两根临时蜀柱','距临时平梁 10，距临时脊槫 17.5，柱身另与叉手相交。']),
('七道槫的位置',['以脊顶为基准，图纸 11、12 的 12 个非脊检验点均偏离','临时槫顶约 591 至 1,393。此前通过粗筛的只有骨架试验。']),
('椽段与临时槫',['120 段椽与 7 条临时槫共测得 210 对重叠。七道槫各有','30 对，不能只移动最上面一条或只修屋面外壳。']),
('外檐下昂',['正向 16 组头昂、二昂的外端均高于内端，与图 2-27 和','图纸 11 的方向相反。只反转角度后，样本仍有重叠。']),
('华栱截面',['52 件外檐华栱均为竖高 153、横厚 214.2。表 2-7、2-8','区分单材与足材，实测厚 150 至 166。须查截面方向和材别。']),
('补间铺作层次',['12 组补间每组只建了一件华栱，未表达报告所列一、二跳。','东西两侧 6 组令栱和华栱还被摆成平行，需据方位复位。']),
('补间上下接口',['12 组令栱上方均留空 81.4。南北 6 组下部各自脱开，','东西 6 组的侧向临时梁又穿过华栱，详见第 4 页。']),
('南北门窗',['南北各画了两扇窗，北立面图 03 的两侧为实墙。南面两扇','窗后也都是整块墙板，没有开窗洞。两面门洞均缺门扇。'])]
for idx,(n,tt) in enumerate(q):row(idx+1,249+idx*113,113,n,[t.replace('东缝的','东缝的') for t in tt],verm,328,22.3)
line(56,1379,1064,1379)
finish('复核范围含临时示意件。这里指出的是用作整殿复原时会出现的问题，不改变已批准的局部外形。')
start(3,'简化与待核实事项   /   11 – 22','哪些还缺细节，哪些仍需核实？')
txt(56,218,'5 类缺件或简化',28,amber,1)
q2=[
('斗的轮廓',['12 个柱头栌斗只有上下两层边框，侧面没有分段。32 个小斗','与 12 个补间斗为方块。表 2-26 记录了栌斗平高、欹高。']),
('梁与槫的截面',['下、上六椽栿示意梁分别为 305、285 见方。表 2-38 所列材广','均值为 493.5 和 334。7 条临时槫也都用方截面代替。']),
('东西山短梁',['报告第 69 页表 2-41 前的说明记载东西山各有两根短梁。','C02 没有可逐件核对的对应实体，需补查是否被合并表达。']),
('屋面细节',['图纸 02、03 中能看到正脊、脊端装饰和瓦垄。模型主要靠','连续屋面和檐脊示意段表达，这些细节尚未逐件建立。']),
('台基与柱脚',['在 C02 原文件里，未找到独立的台基、踏步和柱础网格。','此前外观渲染中另加的展示底座，不属于原有建筑模型。'])]
for j,(n,tt) in enumerate(q2):row(j+11,243+j*93,93,n,tt,amber,338,21.4)
line(56,708,1064,708)
txt(56,761,'7 类仍需查证或验证，其中第 16 类已有部分依据',28,teal,1)
q3=[
('前后与实物对应',['局部与整殿前后标注相反，已有局部尺寸可对照。63 件保留','网格尚未逐一绑定实物编号。不能仅凭名称判定装反，见第 5 页。']),
('柱网与角柱生起',['模型 12 根柱等高，表 2-6 记录了柱头高差。需区分实测变形','与原设计推定，不能据均值统一抬高四角。']),
('构件可见轮廓',['优先核后端二跳华栱实物对应、昂头、驼峰、栱端与垫木。','外形证据须来自相同部位，已能扣合不代表曲线准确。']),
('四角转角铺作',['四角八件斜向昂的外端也较高。其真实身份、方向、角梁及','邻件关系仍需对照转角详图，不直接套正身做法。']),
('屋顶整体外形',['按测绘图分别复核出檐、起翘、山面收分、脊线和四个立面。','七道槫位置试验不能替代整殿轮廓对照。']),
('隐蔽榫卯',['按节点区分直接记录、推定做法和未知部位。已有四组局部','搭接通过几何试装，内部槽深仍缺同部位实测证明。']),
('整段装配路径',['修正后检查每一处预期落点和安装顺序，排除悬空、穿插和','邻件阻挡。现有结果不支持整殿装配通过。'])]
for j,(n,tt) in enumerate(q3):row(j+16,785+j*87,87,n,tt,teal,338,21.4)
line(56,1394,1064,1394)
finish('复核顺序建议先统一方向与标高，再核对接头和构件轮廓。隐蔽做法缺乏实测依据时，保留推定标记。')
start(4,'剖面取样   /   测绘依据','同一层补间铺作，两种不同的冲突')
txt(56,211,'剖面均取自 C02 网格，檐外在左。红线标出空隙，红色斜纹标出侧梁穿入的位置。',23,slate)
out.append('<defs><pattern id="hatch" patternUnits="userSpaceOnUse" width="10" height="10" patternTransform="rotate(40)"><path d="M0 0 V10" stroke="#BA291F" stroke-width="5"/></pattern></defs>')
for x0,suf,title in [(56,'S_0','负 Y 侧一组'),(570,'E_0','东檐一组')]:
 rect(x0,244,494,450,white);txt(x0+23,288,title,25,ink,1)
 txt(x0+465,287,'下部悬空' if suf=='S_0' else '侧梁穿入',22,verm,1,'end')
 d=suf=='E_0'
 def proj(y,z):return x0+246+(.26*((5737.5-y) if d else (y+5355))),331+.26*(4675-z)
 def poly(n,fill,stroke,op=1.):
    if d:M['helper']=M[n][:,:,[1,0,2]]
    rg=meshsection('helper' if d else n,-3595.5 if d else -3978)
    assert rg and all(w[0]==w[-1]for w in rg)
    dd=''.join('M'+' L'.join('%.3f,%.3f'%proj(*p) for p in ring)+'Z ' for ring in rg)
    out.append(f'<path d="{dd}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="1.5" />')
 out.append(f'<clipPath id="bx{suf}"><rect x="{x0+30}" y="314" width="435" height="306"/></clipPath><g clip-path="url(#bx{suf})">')
 for role in ['BEAM_BASE','DOU','HUA','LING','UPPER_TIE']:
    col=navy if role=='UPPER_TIE' else teal if d else '#A64414'
    fill='#9AB2CF' if role=='UPPER_TIE' else '#81BFB5' if d else '#F2BD90'
    poly('V003_INFILL_'+role+'_'+suf,fill,col)
 if d:
    poly('V003_OUTER_BENT_LOWER_E','#E78170',verm,.26)
    poly('V003_OUTER_BENT_LOWER_E','url(#hatch)',verm)
 out.append('</g>')
 yy1=proj(0,4434.3)[1];yy2=proj(0,4352.9)[1];x=x0+246
 line(x,yy1,x,yy2,verm,3)
 for yy in [yy1,yy2]:line(x-8,yy,x+8,yy,verm,2.5)
 line(x+1,(yy1+yy2)/2,x+75,(yy1+yy2)/2,verm,1.8,'5 3')
 txt(x+87,(yy1+yy2)/2+7,'81.4 mm',22,verm,1)
 txt(x0+247,662,'四件连在一起，整组却未接入柱架。' if not d else '侧梁穿过华栱，且与令栱重叠约 27 mm。',20.5,slate,0,'middle')
txt(56,752,'南北立面不能直接镜像',29,ink,1)
for x,pg,t1 in [(56,283,'图纸 02   南面次间有窗'),(570,284,'图纸 03   北面次间为实墙')]:
 pic(x,782,494,205,f'audit/face{pg}.png')
 txt(x+247,1023,t1,22,slate,1,'middle')
line(56,1051,1064,1051)
txt(56,1100,'检查范围与限制',28,ink,1)
for k,(t,label) in enumerate([
('连通','对 595 个网格的 176,715 种配对先按外包框筛查，再查三角面相交和实体包含。'),
('复核','以 0.01 和 1 毫米分别检测，分组相同。对跨组外包框接近的 33 对另用 VTK 复查。'),
('穿插','首轮见 713 对。加密测线多见 36 对，另查狭窄边缘多见 16 对，合计至少 765 对。'),
('口径','每对均复核到竖向重叠超过 1 毫米的测线。含临时件和接合细节，不能逐对算作错误。'),
('依据','《山西平遥镇国寺万佛殿与天王殿精细测绘报告》表 2-6 至 2-8、2-26、2-38、2-41，'),
('','图 2-27、图纸 02、03、08、10 至 12、附件 1-9 及项目 PR #94 的模型与生成记录。')]):
 yy=1154+k*44
 txt(56,yy,t,21,teal,1);txt(143,yy,label,21.5,slate)
finish('PDF 附件 mesh.json 含网格分组与测点，供技术复查。网格未经修改，本次未检验真实承载或抗震性能。')
start(5,'补查   /   第 01、04、16 类','短木的边缘穿入二昂，中心却悬空')
txt(56,211,'从东缝取一个柱头剖面，沿同一根短木测两次。16 根临时短木都出现了同样的现象。',23,slate)
rect(56,240,1008,418,white)
def project(y,z):return 314+1.45*(y-6005),444+1.45*(4710-z)
out.append('<clipPath id="part"><rect x="78" y="270" width="474" height="314"/></clipPath><g clip-path="url(#part)">')
for n,c,cc in [('V003_ER_ANG_2_3_0_1','#8FC9BE',teal),('V003_TIE_TO_EAVE_2_3_0_1','#B7CBE4',navy)]:
 rings=meshsection(n,2218.5);assert len(rings)==1 and rings[0][0]==rings[0][-1]
 d=''.join('M'+' L'.join('%.3f,%.3f'%project(*p)for p in ps)+'Z ' for ps in rings)
 out.append(f'<path d="{d}" fill="{c}" fill-opacity=".90" stroke="{cc}" stroke-width="2"/>')
for j,off in enumerate([0.,90.]):
 x1,y1=project(6005+off,4710)
 x2,y2=project(6005+off,zcuts('V003_ER_ANG_2_3_0_1',2218.5,6005+off)[1])
 line(x1,330,x1,571,ink,1.4,'6 5')
 line(x1,y1,x1,y2,verm,4.5)
 for v in [y1,y2]:line(x1-10,v,x1+10,v,verm,2.6)
 dot(x1,319,17,verm);txt(x1,326,'AB'[j],19,white,1,'middle')
out.append('</g>')
txt(244,373,'短木',23,navy,1,'middle')
txt(378,555,'二昂',23,teal,1,'middle')
txt(83,625,'东缝  X = 2,218.5 mm',19.5,slate)
txt(543,625,'向檐外 →',20,slate,1,'end')
line(575,269,575,620)
for y,t,k in [(308,'A    短木中心线','留空 36.36 mm'),(453,'B    从中心向檐外移 90 mm','重叠 3.85 mm')]:
 txt(608,y,t,22,slate,1)
 txt(607,y+55,k,32,verm,1)
txt(607,575,'短木上端没有接到屋顶组。',22.5,ink)
txt(607,615,'边缘相交也不能证明下端已安放妥当。',21.3,ink)
txt(56,719,'只加高短木或整体上移梁架，能解决吗？',29,ink,1)
txt(56,770,'在这个剖面，短木与内侧临时横木、外侧临时檐槫的水平净距分别为 427.5 和 618.5 毫米。',21.8,slate)
txt(56,808,'只加高短木碰不到这两件。实际由哪些构件承接，仍要对照铺作详图。',22,slate)
txt(56,855,'保留的上平槫离脊线 1,836 毫米，临时上平槫为 3,213 毫米，水平相差 1,377 毫米。',22,slate)
txt(56,893,'整体上移也消不掉这个差值。须先按图纸 08、10 至 12 核对各道槫的位置。',22,slate)
line(56,930,1064,930)
txt(56,985,'前后方向有两套标注，暂不对调构件',29,ink,1)
for j,(lab1,t1,t2) in enumerate([('比较对象','正 Y 一侧','负 Y 一侧'),('项目方向基准','南','北'),('整殿椽段标签','N（68 段）','S（68 段）'),('东缝上平槫下令栱','前  1,016 × 149 × 213','后  995 × 150 × 217')]):
 y=1015+j*54
 if not j:rect(56,y,1008,54,'#DDEDE8')
 else:line(56,y,1064,y)
 for x,t in zip([76,419,765],[lab1,t1,t2]):
    txt(x,y+36,t,21.7,teal if not j else ink,1 if not j or not(x-76) else 0)
line(56,1231,1064,1231)
txt(56,1277,'东缝两件的长、厚、广与测绘报告第 332 页分别吻合。西缝后件与东缝后件尺寸相同，',22,slate)
txt(56,1314,'但该表中西缝后件三项均记为“未及”。几何相同不能证明实物也相同。',22,slate)
txt(56,1372,'局部的 FRONT 在正 Y，临时正门在负 Y。先统一坐标和图纸方位，再逐件判断放置方向。',21.6,teal,1)
finish('方向仅指项目坐标。依据为 P3.3 设计基准、V003 生成脚本、C02 网格与测绘报告附件 1-9，尺寸单位为毫米。')
