"""Typeset the study. Uses readback geometry and two local reference extracts from the survey, p107 and p111."""
from pathlib import Path
import json,subprocess,html,base64
import numpy as np,manifold3d as m,fitz
from PIL import Image
# A copy of each reference figure is embedded in the distributed PDF.
if not Path('c122_135.png').exists() or not Path('c126_135.png').exists():
 with fitz.open('../Wanfo_A01_Check.pdf') as src:
  for f in src[2].get_images():
   name={(1342,939):'c122_135.png',(941,1039):'c126_135.png'}.get(tuple(f[2:4]))
   if name:fitz.Pixmap(src,f[0]).save(name)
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
 txt(1040,66,'A01     /     '+label,18,K,1,'end',space=1.6)
 line(60,88,1040,88)
 txt(60,166,title,52,I,1,font=ser)
 txt(62,219,sub,22,K)
 line(60,1393,1040,1393)
 txt(60,1435,'镇国寺万佛殿    /    南东头单柱试装',17,K);txt(550,1435,'设计推定稿   ·   不用于施工',17,K,0,'middle')
 txt(1040,1435,f'0{p}   /   04',18,I,1,'end')
def finish(i):
 t.append('</svg>');Path('sheet%d.svg'%i).write_text(''.join(t))
 subprocess.run(['inkscape',f'sheet{i}.svg','--export-type=pdf','-o',f'sheet{i}.pdf'],check=True)
def legend(x,y,s,c):
 line(x,y-7,x+30,y-7,c,5);txt(x+42,y,s,19,I)
start(1,'试装结果','南东头柱头铺作','南立面明间东侧檐柱   ·   从柱顶、阑额到撩风槫与局部椽段')
img('Wanfo_A01.png',60,250,980,830.5)
txt(61,1116,'东南仰视   /   Blender · Cycles 正投影。梁、枋与柱身截短，九段椽用于检查承接，木色为示意。',18,K)
line(60,1146,1040,1146)
txt(60,1197,'几何试装通过',32,T,1,font=ser)
txt(551,1197,'未通过南东头实测核对',32,R,1,font=ser)
line(520,1174,520,1336)
lines(61,1245,['70 个独立实体，121 处指定接口均有面接触。','重新打开模型后，可找到一条逐件自上而下','放入的顺序。检验只涉及理想几何。'],20,I,34)
lines(552,1245,['第三、四跳合计比两个实测值分别长 16.1 和','19.1 毫米。隐蔽槽口和分件也未获实证。','保留本次试验，暂不向整殿复制。'],20,I,34)
txt(60,1363,'依据   刘畅、廖慧农、李树盛《山西平遥镇国寺万佛殿与天王殿精细测绘报告》。下文图表号沿用该书。',17,K)
finish(1)
start(2,'剖切与尺寸','偏差集中在外侧两跳','按图 2-27 与表 2-35 建立理想几何。各段均由保存后读回的网格取中心轴量距。')
rect(60,252,980,649,'#fffefa')
x0=611;y0=819;sc=2.98
def sx(y):return x0+y*sc
def sy(z):return y0-z*sc
for k in J['order']:
 if k.startswith('R') and k!='R05':continue
 fills={'A01':'#c7664a','A02':'#df9678','Y01':'#e4c898','Y02':'#ce9d42','B01':'#bed0cc','B02':'#bed0cc','P03':'#c88b31','R05':'#d2c4ac','P01':'#dec9a9'}
 if k in ('P01','P02'):continue
 paths(k,x0,y0,sc,'cut',fills.get(k,('#efdebf'if k.startswith('D') else '#e2d1b7' if k.startswith(('F','M','L','G')) else '#f3ead7')),'#594838',1.35)
# Column and lintel can be cropped below the datum without touching original geometry.
t.append('<clipPath id="col"><rect x="535" y="818" height="45" width="151"/></clipPath><g clip-path="url(#col)">')
paths('P02',x0,y0,sc,'cut','#e2d1b7','#594838',1.35)
paths('P01',x0,y0,sc,'cut','#dec9a9','#594838',1.35)
t.append('</g>');rect(532,864,160,36,'#fffefa')
for y in (-95,-48,0):
 line(sx(y),329,sx(y),sy(0)+11,R if y==-95 else T,1.45,'7 5')
for a,b,v,col in [(-95,-48,'719.1',R),(-48,0,'734.4',T)]:
 ax=sx(a);bx=sx(b)
 line(ax,325,bx,325,col,2)
 for p in [ax,bx]:line(p-5,332,p+5,318,col,2)
 txt((ax+bx)/2,305,v,25,col,1,'middle')
txt(90,294,'檐  外',19,K,1,space=3);txt(1010,294,'殿  内',19,K,1,'end',space=3)
txt(91,444,'撩风槫',20,I);line(164,437,277,437,K);line(277,437,312,476,K)
txt(91,635,'二昂',20,R,1);line(145,628,218,628,R);line(218,628,302,655,R)
txt(113,724,'头昂',20,R,1);line(164,717,259,717,R);line(259,717,374,677,R)
txt(990,740,'下六椽栿',20,I,0,'end');line(882,733,852,733,K);line(852,733,810,620,K)
txt(990,330,'上六椽栿',20,I,0,'end');line(890,325,840,325,K);line(840,325,816,409,K)
txt(92,873,'纵剖面   /   近柱心，向西看',18,K);txt(1010,873,'单位   毫米',18,K,0,'end')
# Measured dimensions table
cols=[76,405,570,729,874,1023]
for c,x in enumerate(cols):txt(x,954,['测量段','模型','实测 R','实测 L','偏差 R','偏差 L'][c],20,K,1,'end' if c else 'start')
for i,row in enumerate([['第一、二跳','734.4','733','734','+1.4','+0.4'],['第三、四跳','719.1','703','700','+16.1','+19.1'],['四跳合计','1,453.5','1,436','1,434','+17.5','+19.5']]):
 yy=974+58*i
 if i==1:rect(60,yy,980,58,'#f5e5db')
 line(60,yy,1040,yy)
 for c,val in enumerate(row):txt(cols[c],yy+39,val,23,R if i==1 else I,i==1,'end' if c else 'start')
line(60,1148,1040,1148)
lines(62,1194,['R、L 沿用附件 1-4（第 317 页）南东头两行。偏差为模型减实测，合计为两段之和。','本次筛查单段限差 15.3 毫米，合计 30.6 毫米。限值为试验自定，不能用作修缮公差。'],20,I,34)
txt(62,1289,'为什么还不能判定成因',23,R,1)
lines(62,1327,['报告的推定设计与实物现状可能有差异。这里按同名出跳比较，尚未从点云重建测线。','模型取值、实物变形或量取基准都可能影响结果。只调整总长，无法判断偏差来自哪一层。'],20,I,33)
finish(2)
start(3,'图形对照','把模型轮廓放回原图','彩色线来自 Blender 读回网格的正投影。黑线为报告的理想模型，灰色为书中实测点云。')
legend(64,277,'华栱、横栱及栌斗等',T);legend(402,277,'下昂、耍头',R);legend(667,277,'拟作斜垫的后段',C)
def overlay(f,frame,crop,origin,scale,keys,face):
 ix,iy,factor=img(f,*frame,crop)
 for k in keys:
  color=R if k in ['A01','A02','Y01'] else C if k=='Y02' else T
  paths(k,ix+factor*origin[0],iy+factor*origin[1],factor*scale,face,'none',color,2.15,.94)
rect(60,310,980,498,'#fff')
overlay('c122_135.png',(64,318,964,478),(191,268,1118,868),(656.3,801.1),149/54,
 ['D00','H01','H02','G02S','G02N','Y01','A01','A02','L01','T02','Y02'],'side')
txt(82,357,'侧向',20,I,1)
txt(82,388,'图 2-83',17,K)
txt(82,416,'第 107 页',17,K)
txt(1019,770,'檐外在左',18,K,0,'end')
rect(60,831,494,464,'#fff')
overlay('c126_135.png',(66,835,482,456),(112,91,913,833),(508,746),190/33,['D00','G01','M01','G02S','M02S','L01','T01'],'front')
txt(586,865,'正向   /   图 2-92，第 111 页',24,I,1)
lines(586,912,['以柱顶中心定位，分别等比缩放。','侧向以柱顶至第二跳上皮 54 分定标，','正向取柱顶至第一跳上皮 33 分。'],19,I,31)
txt(586,1048,'能看出哪些差别',23,T,1)
lines(586,1088,['檐槫及第二跳的轴位读数差均小于 1 分。','栌斗上宽按第 54 页文字取 32 分，正向图','读得约 30 分。栱端曲线也有差异。读图约','有 1 至 2 像素误差，宽度差应再查原件。'],19,I,31)
lines(586,1240,['灰色点云与黑线之间已有偏移。彩线即便','与黑线吻合，也不能证明复原了现状。'],19,R,31)
lines(60,1329,['这里只叠加选定构件的轮廓，未按前后遮挡消线。模型定稿后再做叠图，同源测绘图仅作交叉检查。','原图局部取自《精细测绘报告》图 2-83、2-92。正文的图注、尺寸表及其他铺作图参与过建模。'],17.8,K,31)
finish(3)
start(4,'接口与证据','柱头怎么装，哪些仍是推定','左图把前六件沿竖向拉开。右图显示装至第十八件时的柱头，均取自同一个文件。')
img('Exploded.png',60,252,480,672)
for u,yy,xx,l,code in [(1,75,193,75,'H01'),(1,208,161,75,'G01'),(1,328,181,75,'D00'),(1,416,236,75,'P03'),(0,486,400,441,'P02'),(1,586,207,75,'P01')]:
 y=252+yy*.96
 if u:line(139,y,60+xx*.96,y,K);txt(l,y+6,code,18,R if code=='P03' else K,1)
 else:line(60+xx*.96,y,l+20,y,K);txt(l+26,y+6,code,18,K,1)
img('Joint.png',563,252,477,361.4)
txt(565,669,'柱顶的试装顺序',25,I,1)
lines(565,715,['P01 柱顶留槽，放入 P02 阑额截段。','P03 试设方销，上接 D00 栌斗的底孔。','G01 泥道瓜子栱与 H01 华栱十字搭接。'],20,I,34)
txt(565,842,'P03 的存在及形制没有直接实测依据。',20,R,1)
lines(565,882,['阑额是否贯通、隐蔽榫口的宽深、斗底开孔','及栱端曲线，仍需要节点资料核对。'],19.5,K,31)
line(60,957,1040,957)
txt(60,1008,'模型自身能验证到哪一步',26,T,1)
lines(60,1050,['重新打开文件后，70 个网格均为单一封闭实体。2,415 对组合中，605 对平面投影重叠。','按竖向投影至少 100 平方毫米、面间距小于 0.003 毫米统计，121 处指定接口全部接触，','另有 16 处附带接触。深度超过 0.1 毫米的穿插未检出。零间隙装配不评价木料变形或承载。'],19.8,I,32)
txt(60,1175,'外檐还缺哪一条证据',26,R,1)
lines(60,1216,['若将耍头外露段与后方斜面按同一轮廓连续开槽，试作会断开。本次把 Y02 单独做成斜垫，','能试装，但原图没有证明这里是两件木料。需要同一部位的侧后方细部、拆修记录或节点详图。'],19.8,I,32)
rect(60,1288,980,79,'#efeae0')
lines(80,1321,['下一步只核验外侧两跳。先按附件 1-5 复核测线和二昂落点，再核对耍头后方的分件。','保存的模型中，各件自定义属性列有出处、限定和下方指定件。全套数据见配套文件。'],18.5,I,29)
finish(4)
book=fitz.open()
for i in range(1,5):
 d=fitz.open('sheet%d.pdf'%i);book.insert_pdf(d);d.close()
book.set_toc([[1,n,i]for i,n in enumerate(['单柱试装结果','近柱心剖面与实测','实测图与轮廓对照','柱头装配与未证实部位'],1)])
book.set_metadata({'title':'万佛殿南东头柱头铺作 | A01 试装与实测核对','subject':'镇国寺万佛殿单柱试验','author':'A01'})
book.save('Wanfo_A01_Check.pdf',garbage=4,deflate=True)
for i,p in enumerate(book,1):p.get_pixmap(matrix=fitz.Matrix(1.04,1.04)).save('review%d.png'%i)
