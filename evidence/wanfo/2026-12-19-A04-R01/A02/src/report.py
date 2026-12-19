"""Typeset the study. Uses readback geometry and local reference extracts from the survey, p58, p107, p111 and p319."""
from pathlib import Path
import json,subprocess,html,base64
import numpy as np,manifold3d as m,fitz
from PIL import Image
from shoulder import in_page,silhouette,raw
from restore_refs import ensure_scans
ensure_scans()
S=json.load(open('reopen.json'));J=json.load(open('reopen_check.json'))
Q={k:m.Manifold(m.Mesh64(np.array(d['v']),np.array(d['f'],np.uint64)))for k,d in S.items()}
I='#262e30';K='#546260';R='#a43f2b';T='#076862';G='#beb6a6';B='#f9f7f2';C='#ae7540'
sans='Noto Sans CJK SC';ser='Noto Serif CJK SC'
def rect(x,y,w,h,color):
 t.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>')
def line(x,y,xx,yy,c=G,w=1.1,dash=''):
 t.append(f'<path d="M{x},{y} L{xx},{yy}" fill="none" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash or "none"}"/>')
def txt(x,y,val,size=22,c=I,b=0,align='start',font=sans,space=0):
 t.append(f'<text x="{x}" y="{y}" font-family="{font}" font-weight="{700 if b else 400}" fill="{c}" font-size="{size}" letter-spacing="{space}" text-anchor="{align}">{html.escape(str(val))}</text>')
def lines(x,y,ll,size=21,c=I,leading=36,bold=0):
 for i,val in enumerate(ll):txt(x,y+i*leading,val,size,c,bold)
def img(f,x,y,w,h,box=None):
 if not Path(f).is_file():
  f=next(p for p in (Path('..')/f,Path('../renders')/f) if p.is_file())
 a=base64.b64encode(Path(f).read_bytes()).decode()
 wi,hi=Image.open(f).size
 l,u,r,b=box or (0,0,wi,hi);s=min(w/(r-l),h/(b-u))
 x0=x+(w-s*(r-l))/2-l*s;y0=y+(h-s*(b-u))/2-u*s
 id='c'+str(len(t))
 t.append(f'<clipPath id="{id}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{id})"><image x="{x0}" y="{y0}" width="{wi*s}" height="{hi*s}" xlink:href="data:image/png;base64,{a}"/></g>')
 return x0,y0,s
def paths(key,x,y,s,face='side',fill='none',stroke=I,sw=1.6,alpha=1):
 M=Q[key].transform(((0,1,0,0),(0,0,1,0),(1,0,0,0))) if face in ('side','cut') else Q[key].transform(((1,0,0,0),(0,0,1,0),(0,-1,0,0)))
 z=M.slice(.05)if face=='cut'else M.project()
 d=' '.join('M'+' L'.join('%.3f,%.3f'%(x+s*a,y-s*b) for a,b in p)+'Z' for p in z.to_polygons())
 if not d:return
 t.append(f'<path d="{d}" fill="{fill}" fill-rule="evenodd" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" opacity="{alpha}"/>')
def start(p,label,title,sub):
 global t
 t=['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="210mm" height="282.545mm" viewBox="0 0 1100 1480">']
 rect(0,0,1100,1480,B)
 rect(60,46,9,23,R)
 txt(84,66,'山西平遥  /  镇国寺万佛殿',18,K,1,space=2)
 txt(1040,66,'A02     /     '+label,18,K,1,'end',space=1.6)
 line(60,88,1040,88)
 txt(60,166,title,52,I,1,font=ser)
 txt(62,219,sub,22,K)
 line(60,1393,1040,1393)
 txt(60,1435,'镇国寺万佛殿    /    南东头单柱试装',17,K);txt(550,1435,'局部试拟   ·   不用于施工',17,K,0,'middle')
 txt(1040,1435,f'0{p}   /   07',18,I,1,'end')
def finish(i):
 if wanted and i not in wanted:return
 t.append('</svg>');Path('sheet%d.svg'%i).write_text(''.join(t))
 subprocess.run(['inkscape',f'sheet{i}.svg','--export-type=pdf','-o',f'sheet{i}.pdf'],check=True)
def legend(x,y,s,c):
 line(x,y-7,x+30,y-7,c,5);txt(x+42,y,s,19,I)
import sys
wanted=set(map(int,sys.argv[1:]))
past=json.load(open('baseline.json'))
tr=json.load(open('traces.json'))
trial=json.load(open('trials.json'))
cream='#fffefa';blue='#08706b';gold='#efb450';clay='#a54029';pale='#e8efea'
def row(xy,xx,vals,size=21,fg=I,b=0,al=None):
 for i,(x,v)in enumerate(zip(xx,vals)):
  col=fg[i] if type(fg)==list else fg
  txt(x,xy,v,size,col,b,al[i] if al else ('start'if i==0 else 'end'))
def dot(x,y,r,fill,stroke='none',sw=0):
 t.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def group(x,y,w,h):
 z='bound'+str(len(t));t.append(f'<clipPath id="{z}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{z})">')
def close():t.append('</g>')
def pol(points,c,sw=2,dash='none',alpha=1):
 d='M'+' L'.join('%.3f,%.3f'%(a,b)for a,b in points)
 t.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round" stroke-dasharray="{dash}" opacity="{alpha}"/>')
def banner(y,main,sub,col=T):
 rect(60,y,980,96,pale if col==T else '#f3e9e1');rect(60,y,6,96,col)
 txt(85,y+36,main,23,col,1);txt(85,y+73,sub,19.4,I)
def tag(x,y,msg,w,color=I):
 rect(x,y,w,39,color);txt(x+14,y+27,msg,19,'#ffffff',1)
def subhead(x,y,val):txt(x,y,val,25,I,1)
def sheet1():
 start(1,'实拍对照','南东头柱头铺作','先看两根斜木之间的凹转，再看三个端头。模型可试装，南东头现状仍未完全复原。')
 for y,path,label in [(246,'scan/c73_417.png','实拍   /   图 2-27 局部'),(784,'Matched.png','模型   /   A02 近似机位')]:
  x0,y0,k=img(path,60,y,980,516)
  tag(x0,y+5,label,236 if y<500 else 247,I if y<500 else T)
  # Avoid obscuring the shoulder. Small pointers in the open air only.
  for j,(px,py) in enumerate(([(354,614),(151,561),(104,349)] if y<500 else [(354,634),(167,560),(113,341)])):
   a=x0+k*px;b=y0+k*py
   dot(a,b,10,'none','#242a28',4.5);dot(a,b,10,'none','#f5cf7a',2.5)
 txt(60,1339,'金圈为头昂、二昂及耍头的端点。实拍未注明具体柱位，仅作形态对照。',20,I,1)
 txt(60,1373,'资料取自刘畅、廖慧农、李树盛《山西平遥镇国寺万佛殿与天王殿精细测绘报告》第 58 页。',17.5,K)
 finish(1)
sheet1()
# 2
start(2,'头昂外轮廓','两根昂之间，收口在哪里','上排为同机位、同裁幅。下排把两版头昂的外轮廓分别投到右、左两幅扫描图上。')
for i,(f,label)in enumerate([('A01Matched.png','A01 版'),('scan/c73_417.png','实拍'),('Matched.png','A02 版')]):
 x=60+333*i
 img(f,x,259,314,262,(290,234,704,579))
 tag(x,259,label,114 if i!=1 else 78,T if i==2 else I)
txt(60,565,'A01 在凹转处留出的空隙偏大。A02 延长头昂上缘，调整凹口，保留下棱和尖端。',21,I)
legend(60,625,'A01 轮廓',gold);legend(259,625,'A02 轮廓','#0ba99c')
dot(484,618,5,'white',I,1.9);txt(499,625,'各侧 6 个轮廓读点',19,I);txt(1040,625,'附件 1-5  /  第 319 页',18,K,0,'end')
for i,(side,f,box) in enumerate([('R','scan/c334_1330.png',(735,291,1015,510)),('L','scan/c334_2145.png',(399,280,679,499))]):
 x=60+498*i;y=651
 ix,iy,r=img(f,x,y,482,377,box);group(x,y,482,377)
 for data,c,dsh in [(past,gold,'8 5'),(S,'#18d4bb','none')]:
  for ln in silhouette(data):
   p=in_page(side,ln)*r+[ix,iy];pol(p,'#132f29',5,dsh,.8);pol(p,c,3,dsh)
 for p in raw[side]:
  dot(ix+p[0]*r,iy+p[1]*r,5.6,'white',I,1.9)
 close();tag(x,y,'右 R · 拟合' if not i else '左 L · 复核',144)
txt(60,1076,'六个读点到轮廓的最近距离，取均方根',23,I,1)
txt(1040,1076,'图上换算  /  毫米',18,K,0,'end')
data=json.load(open('shoulder.json'))
for i,(s,n)in enumerate([('R','右侧'),('L','左侧')]):
 x=60+i*498
 rect(x,1102,482,92,pale)
 txt(x+24,1159,n,23,K,1);txt(x+143,1162,'%.1f'%data['A01'][s]['rms_mm'],35,I,1)
 txt(x+261,1159,'→',30,K);txt(x+350,1162,'%.1f'%data['A02'][s]['rms_mm'],35,T,1)
lines(60,1245,['按右图试拟弧线，左图只作同源交叉核对。两幅图均已看过，且共用相似的对位方法。','图上边缘受印刷、勾线和取点影响。这里的距离只描述这六点，无法代表整根头昂的现场误差。','凹转暂按同一块木料、沿宽度不变处理。照片中的深色接缝是否对应另一块木料，仍待查明。'],19.8,I,40)
finish(2)
start(3,'左右测线','二昂缩短，头昂尖端保留','附图中的红色斜线取自原书。下图用局部标注换算长度，沿斜线投影，保留纸面倾斜。')
for i,(side,f,cap)in enumerate([('R','scan/c334_1330.png','右侧 R'),('L','scan/c334_2145.png','左侧 L')]):
 y=255+i*348;ix,iy,r=img(f,60,y,682,334);d=tr['control'][side];w=tr['result'][side]
 for j in [0,1]:
  base=np.array(w['AB'[j]]);v=np.array(w[['head_axis','upper_axis'][j]])
  pt=np.array(d['t'+str(j+1)]);foot=base+np.dot(pt-base,v)*v
  a,b,c=np.array([base,pt,foot])*r+[ix,iy]
  pol([a,c],'#ffce72',2.8);pol([c,b],'white',1.9,'4 3')
  for xq,yq in (a,b):dot(xq,yq,5,'#ffcf69',I,1.7)
  tx=a[0]-21 if side=='R' else a[0]+19;ty=a[1]-14
  dot(tx,ty,13,'#fffaf0');txt(tx,ty+6,'AB'[j]+'′',15,I,1,'middle')
 txt(770,y+34,cap,25,I,1)
 rowY=y+81
 for k,lb,val in [(0,'头昂',w['along1']),(1,'二昂',w['along2']),(2,'夹角',w['delta_deg'])]:
  row(rowY+43*k,[770,1036],[lb,('%.1f mm'%val if k<2 else '%.2f°'%val)],21,[K,I],1)
 line(770,y+190,1040,y+190)
 lines(770,y+228,(['703 毫米见斜置的尺寸线。','先按等厚横材的间距试装。'] if i==0 else ['700 毫米见附件 1-4。','此图用于复核端部轮廓。']),18,K,34)
txt(60,973,'A′、B′ 是红斜线与相邻引线的交点。金线表示投影长度，白虚线把二昂端点投到上缘线。',18.4,K)
xx=[61,375,524,675,829,1035]
row(1027,xx,['沿线伸出量  /  毫米','A01','右图取整','左图读数','A02','左侧绝对差'],19,K,1)
for i,vals in enumerate([['头昂下棱','601.6','630','614.0','601.6','12.4 → 12.4'],['二昂上缘投影','357.0','315','321.1','315','35.9 → 6.1']]):
 y=1044+58*i;line(60,y,1040,y)
 row(y+39,xx,vals,20.5,[I,I,K,K,T,T],1 if i else 0)
lines(60,1203,['右图按最接近的 5 毫米取整。头昂若改为 630，左侧差值将增至 16.0 毫米，故仅调整二昂。','读点扰动试验中，左侧二昂有九成结果在 311 至 332 毫米之间。该范围未包含所有测绘误差。'],19.6,I,36)
banner(1280,'仍有差异  /  模型两条基准线平行，图上并不平行','图上夹角约 3.54° 和 4.19°。扫描投影、构件变形和勾线选择都可能影响读数，不能据此指定三维夹角。',R)
finish(3)
start(4,'出跳与节点','外侧收回 16.1 毫米','剖面取自保存后的实体网格。模型把外侧两道横材的轴距作为第三、四跳合计的近似量。')
rect(60,250,980,570,cream)
x0=603;y0=771;sc=2.74
def sx(y):return x0+y*sc
def sy(z):return y0-z*sc
def cutbody():
 fills={'A01':'#c9664b','A02':'#eda183','Y01':'#e5c183','Y02':'#c39550','B01':'#bcd4ce','B02':'#bcd4ce','P03':'#e29f36','R05':'#d2c4ac','P01':'#dec9a9','D20S':'#6da59f','G02S':'#88c1b5'}
 for k in J['order']:
  if k.startswith('R')and k!='R05':continue
  paths(k,x0,y0,sc,'cut',fills.get(k,('#efdebf'if k.startswith('D') else '#e2d1b7' if k.startswith(('F','M','L','G')) else '#f3ead7')),'#554334',1.2)
group(66,265,966,531);cutbody();close()
ext=-48-703/15.3
for y in (ext,-48,0):line(sx(y),318,sx(y),sy(0)+10,T,1.55,'7 5')
for a,b,lab in [(ext,-48,'703.0'),(-48,0,'734.4')]:
 ax=sx(a);bx=sx(b);line(ax,318,bx,318,T,2)
 for p in [ax,bx]:line(p-5,325,p+5,311,T,2)
 txt((ax+bx)/2,299,lab,24,T,1,'middle')
txt(90,298,'檐外',20,K,1);txt(1010,298,'殿内',20,K,1,'end')
txt(91,475,'撩风槫',20,I);pol([(167,468),(251,468),(sx(ext),sy(120))],K,1.5)
txt(95,605,'二昂',20,R,1);pol([(147,598),(212,598),(sx(-100),sy(59))],R,1.5)
txt(121,692,'头昂',20,R,1);pol([(174,685),(268,685),(sx(-80),sy(50))],R,1.5)
txt(1010,731,'下六椽栿',20,I,0,'end');pol([(906,724),(852,724),(sx(73),sy(72))],K,1.5)
txt(1010,337,'上六椽栿',20,I,0,'end');pol([(912,330),(842,330),(sx(70),sy(131))],K,1.5)
txt(92,791,'近柱心纵剖    /    向西看',17,K);txt(1010,791,'单位   毫米',17,K,0,'end')
xx=[64,403,568,717,867,1036]
row(866,xx,['出跳区段','A01','A02','表列 R','表列 L','A02 减 L'],20,K,1)
for i,vals in enumerate([['第一、二跳','734.4','734.4','733','734','+0.4'],['第三、四跳','719.1','703.0','703','700','+3.0'],['四跳合计','1,453.5','1,437.4','1,436','1,434','+3.4']]):
 y=886+i*56;line(60,y,1040,y);row(y+37,xx,vals,21,[I,I,T,I,I,T],1 if i==1 else 0)
lines(60,1094,['附件 1-4 的右侧数值参与建模，左侧已事先看过。单段差在试验限 15.3 毫米内。','原图的尺寸线有倾斜，尚不能确认它等同于模型轴距。A01 取 47 分，与个体实测值有差异。'],19.7,I,36)
rect(60,1170,980,198,'#e8eeea')
txt(83,1211,'第二跳外斗    /    外棱差增加 7.65 毫米',23,T,1)
lines(83,1251,['第 64 页按斗深 17 分、瓜子栱厚 10 分推算。居中相差 3.5 分，即 53.55 毫米。','A01 的斗深为 16 分，外棱差 45.90 毫米。A02 将此斗的平面长短方向调换。','调整后华栱、外斗、瓜子栱和头昂仍能接触。十字斗口的开向与深度仍按假设建模。'],19.8,I,36)
finish(4)
# 5
start(5,'C 点试装','若只抬高二昂，会碰到什么','表 2-36 记录南东头左右两侧 A、B 吻合，C 略高，均见修补痕迹。表中没有给出抬高量。')
rect(60,255,980,450,cream)
# Detail slice, same geometry as page 4. Show pivots in YZ.
x0=945;y0=995;sc=6.45
group(72,268,956,424)
for k in ['H02','A01','A02','D50S','Y01','M02S','L01','Y02','D20S','D30S','D40S','G02S','D51','F03','D40O','F02','B01','D60','F04','T01']:
 paths(k,x0,y0,sc,'cut',{'A01':'#cb745a','A02':'#eca783','Y02':'#c39550','Y01':'#ead09c','B01':'#bcd4ce'}.get(k,'#e6dac2'),'#5a4633',1.4)
close()
def mark(lab,Y,Z,x,y):
 xp,yp=sx(Y),sy(Z);col=R if lab=='C' else T
 pol([(xp,yp),(x,y)],col,2.2)
 dot(xp,yp,7,'white',col,3);dot(x,y,19,col)
 txt(x,y+7,lab,21,'white',1,'middle')
mark('A',-56.5,54,524,670)
mark('B',ext-5,68,234,582)
mark('C',-53,89,511,359)
txt(90,309,'局部纵剖',21,K,1)
txt(90,360,'固定 B 点',24,T,1);txt(90,398,'只转动二昂',22,I)
txt(462,307,'C 点随之移动',23,R,1)
txt(90,671,'檐外',17,K)
txt(1011,671,'殿内',17,K,1,'end')
txt(60,754,'两个抬高量均为试验假设。其余 69 件固定，逐件计算与二昂的相交体积。',21,I)
xx=[64,362,565,764,1036]
row(814,xx,['C 抬高量','转角','相交件数','最大相交体积','所在部位'],19,K,1)
for i,vals in enumerate([['0 毫米','0°','0','0.0035 cm³','数值残差'],['7.65 毫米','0.625°','8','1,399 cm³','上六椽栿'],['15.30 毫米','1.253°','7','2,639 cm³','上六椽栿']]):
 y=838+i*60;line(60,y,1040,y);row(y+39,xx,vals,21,[I,I,R if i else T,I,I],0)
lines(60,1052,['计数只取相交体积超过 10 立方毫米的构件。抬高一分时，柱心横枋与二昂脱开，','所以相交件数减少，但与上六椽栿及试拟斜垫的相交体积继续增加。两次试装均失败。'],20,I,35)
line(60,1125,1040,1125)
subhead(60,1173,'另一次试装也未采用')
lines(60,1214,['若把斜率也从 21/47 改为抬高 21 分、水平收至 703 毫米，二昂与试拟斜垫穿插约 7.1 毫米。','重切斜垫后可以装入，但柱心交互斗与二昂失去一处附带接触。现版保留 21/47。'],19.5,I,34)
banner(1280,'结论  /  保留 C 点现有位置，实物高差仍待测','这项试验只排除其余木件不动、单独转二昂的做法。修补、下垂、局部开槽的影响尚未分清。',R)
finish(5)
# 6
start(6,'构件逐项核对','尺寸接近，外形仍有差异','灰色为书中点云投影，黑色为设计推定线。彩线来自 A02 网格正投影，未消除遮挡。')
def overlay(f,frame,crop,origin,scale,keys,face):
 ix,iy,factor=img(f,*frame,crop)
 group(*frame)
 for k in keys:
  color=R if k in ['A01','A02','Y01'] else C if k=='Y02' else T
  paths(k,ix+factor*origin[0],iy+factor*origin[1],factor*scale,face,'none',color,1.9,.96)
 close()
rect(60,247,980,398,'#fff')
overlay('scan/c122_135.png',(65,253,970,386),(237,274,1124,865),(656.3,801.1),149/54,
 ['D00','H01','H02','G02S','G02N','Y01','A01','A02','L01','T02','Y02'],'side')
txt(79,287,'侧向   /   图 2-83',18,I,1)
legend(83,337,'下昂与耍头',R);legend(83,376,'栌斗及栱等',T)
txt(1019,620,'第 107 页',17,K,0,'end')
rect(60,666,449,409,'#fff')
overlay('scan/c126_135.png',(62,678,444,390),(112,91,913,833),(508,746),190/33,['D00','G01','M01','G02S','M02S','L01','T01'],'front')
txt(76,1053,'正向   /   图 2-92   ·   第 111 页',17.5,I,1)
xx=[537,877,1038]
row(703,xx,['对照部位  /  毫米','模型','报告'],18.6,K,1)
for i,v in enumerate([('一、二跳华栱广','321 / 321','313 / 321'),('外转瓜子栱广','214.2','212'),('外转慢栱广','214.2','212'),('外檐令栱广','214.2','210'),('头昂、二昂斜广','279 / 188','279 / 189'),('替木长','1,759.5','1,757')]):
 y=719+i*50;line(535,y,1040,y);row(y+34,xx,v,19.8,[I,T,I])
txt(537,1054,'附件 1-2、表 2-47，成对列值取整。',17.5,K)
for i,(a,b) in enumerate([('栌斗','上口宽按文字取 32 分，正向黑线估读约 30 分。缺少该柱位的直接宽度。'),('华栱、慢栱','截面广与厚可以比较，卷杀曲线、栱眼、端部转折仍沿用试拟形状。'),('下昂','二昂最外缘比侧向黑线内缩约 3.4 分。黑线和个体扫描给出的目标有差异。'),('耍头','与下昂相接的外露段按侧影建模。后段是否分件，以及底部开槽，尚未证实。')]):
 y=1111+61*i;line(60,y,1040,y);txt(61,y+39,a,20,T,1);txt(226,y+39,b,19.2,I)
finish(6)
# 7
start(7,'装配及适用范围','能装起来，仍需核对实物','70 件实体均已从 Blender 重新读出。以下测试针对零间隙的几何模型，只尝试竖直落入。')
img('Exploded.png',60,254,405,567)
tag(60,254,'柱顶六件   /   拆开',205,T)
subhead(505,290,'保存后的装配结果')
for i,(a,b)in enumerate([('闭合单实体','70 / 70'),('指定面接触','121 / 121'),('保留附带接触','16 / 16'),('能经接触连至檐柱','70 / 70'),('出现竖向阻挡','0 对')]):
 y=316+54*i;line(505,y,1040,y);row(y+36,[505,1035],[a,b],21,[I,T],1)
lines(504,636,['共筛查 2,415 对，其中 605 对平面投影重叠。','最小指定接触投影面积为 4,681.8 平方毫米。','回读后最大布尔相交体积约 3.51 立方毫米，','保留单精度残差，未发现超限穿插。'],19.6,I,34)
txt(504,796,'方销与销孔是试拟，尚无该位置直接证据。',19.5,R,1)
subhead(60,884,'三个端点的照片复核')
txt(1040,884,'照片与模型均为 1,357 × 780 像素',18,K,0,'end')
xx=[63,406,708,1038];row(939,xx,['端点偏差  /  像素','头昂','二昂','耍头'],19.5,K,1)
for i,key in enumerate(['A01','A02']):
 y=958+i*56;line(60,y,1040,y)
 row(y+38,xx,[key]+['%.1f'%p['px']for p in trial['camera'][key]['other_landmarks']],22,[I,I,T if i else I,R if i else I],1 if i else 0)
lines(60,1115,['用 A、B、C 与三处栱端位置拟合 A02 的相机，六点均方根误差约 9 像素。两版共用该机位。','上表三个端点未参与机位拟合，二昂更接近照片，耍头偏差增加。照片未证实拍摄的是南东头，','端点还受遮挡及人工取点影响。两版三个端点的均方根误差约为 16.9 和 16.4 像素。'],19.4,I,35)
line(60,1225,1040,1225)
txt(60,1274,'下一步先查同一柱位的二昂与耍头交接',25,T,1)
lines(60,1317,['优先取得保留比例和方向的南东头剖切点云，量出 B、C 高差并查清昂尾与梁端的位置。','暗槽和销孔仍需修缮拆检资料。现阶段保留这一组，尚不据此复制整殿。'],19.5,I,34)
finish(7)
if not wanted:
 out=fitz.open()
 titles=['南东头柱头铺作','头昂外轮廓','左右测线','出跳与节点','C 点试装','各构件核对','装配及适用范围']
 for n in range(1,8):
  with fitz.open('sheet%d.pdf'%n)as f:out.insert_pdf(f)
 out.set_toc([[1,x,i+1]for i,x in enumerate(titles)])
 out.set_metadata(dict(title='镇国寺万佛殿 · 南东头柱头铺作 A02',subject='局部测线、外形与几何装配的核对',author='万佛殿复原研究 / A02'))
 out.save('../Wanfo_A02_Check.pdf',garbage=4,deflate=True)
 out.close()
 with fitz.open('../Wanfo_A02_Check.pdf')as f:
  for page,name in [(0,'Compare'),(1,'Profile')]:
   p=f[page];p.get_pixmap(matrix=fitz.Matrix(1440/p.rect.width,1440/p.rect.width)).save('../Wanfo_A02_'+name+'.png')
