from status import *
import html,base64,fitz
W=1200;HT=1480
paper='#F8F7F2';ink='#152F39';sub='#465E64';pale='#DAE0DD';teal='#116E6B';amber='#AA5F18';red='#B52C26';wood='#595E60';light='#F0F3EF'
out=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{HT}" viewBox="0 0 {W} {HT}"><rect width="{W}" height="{HT}" fill="{paper}"/>']
def txt(x,y,s,sz=25,c=ink,b=0,align='start'):
 out.append(f'<text x="{x}" y="{y}" fill="{c}" font-family="Noto Sans CJK SC" font-size="{sz}" font-weight="{700 if b else 400}" text-anchor="{align}">{html.escape(str(s))}</text>')
def line(x1,y1,x2,y2,c=pale,w=1.6,dash='none'):
 out.append(f'<path d="M {x1} {y1} L {x2} {y2}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}" />')
def rect(x,y,w,h,c):
 out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" />')
def dot(x,y,r,col,stroke='none',sw=0):
 out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{stroke}" stroke-width="{sw}"/>')
def path(d,c,stroke,sw=2):
 out.append(f'<path d="{d}" fill="{c}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" />')
def pic(x,y,w,h,src):
 out.append(f'<image x="{x}" y="{y}" width="{w}" height="{h}" xlink:href="data:image/png;base64,{base64.b64encode(src).decode()}" preserveAspectRatio="xMidYMid meet"/>')
def cut(n,fn):
 rings=meshsection(n,2218.5)
 assert rings and all(p[0]==p[-1] for p in rings)
 return ''.join('M'+' L'.join('%.3f,%.3f'%fn(*p) for p in ring)+'Z' for ring in rings)
def src(pgnum,x0,y0,w,h,rot=False):
 pg=book[pgnum-1];sc=pg.rect.height/3226
 if rot:
  clip=fitz.Rect(y0*sc,pg.rect.height-(x0+w)*sc,(y0+h)*sc,pg.rect.height-x0*sc)
  mat=fitz.Matrix(1.6/sc,1.6/sc).prerotate(90)
 else:
  clip=fitz.Rect(x0*sc,y0*sc,(x0+w)*sc,(y0+h)*sc)
  mat=fitz.Matrix(1/sc,1/sc)
 return pg.get_pixmap(matrix=mat,clip=clip).tobytes("png")
book=fitz.open(glob.glob("sources/*/*.pdf")[0])
txt(47,50,'平遥镇国寺万佛殿    /    V003 C02',24,teal,1)
txt(1153,50,'外檐柱头铺作  ·  构件外形复核',23,sub,0,'end')
line(47,70,1153,70,sub)
txt(45,134,'下昂的方向反了，栌斗的轮廓也有简化',47,ink,1)
txt(47,182,'檐外在左，殿内在右。对照昂伸出檐外的一端，看它相对内端是高还是低。',25,sub)
rect(45,212,544,375,'#fff');rect(609,212,546,375,'#fff')
pic(46,213,542,313,src(73,360,423,1351,780))
pic(610,213,544,313,src(292,333,962,610,351,True))
txt(65,566,'实物照片',24,teal,1);txt(562,566,'报告图 2-27',22,sub,0,'end')
txt(630,566,'明间东缝剖面',24,teal,1);txt(1130,566,'图纸 11  ·  外端向下',22,sub,0,'end')
txt(48,643,'01',28,teal,1);txt(107,643,'只翻转倾角，构件仍然相撞',29,ink,1)
for xx,lb,c in [(721,'二昂','#71BCB1'),(831,'头昂','#EEAE6C'),(945,'华栱','#B8C6CE'),(1052,'重叠','#BD4941')]:
 rect(xx,622,22,22,c);txt(xx+30,643,lb,22,sub,1)
out.append('<defs><pattern id="redh" patternUnits="userSpaceOnUse" width="9" height="9" patternTransform="rotate(32)"><rect width="9" height="9" fill="#E39688"/><path d="M0 0 V9" stroke="#AD241C" stroke-width="5"/></pattern></defs>')
for x0,pfx in [(45,''),(609,'test_')]:
 rect(x0,675,545,418,'#fff')
 txt(x0+23,721,'C02 原模型' if not pfx else '仅翻转倾角的试验',27,ink,1)
 txt(x0+522,721,'外端向上' if not pfx else '外端向下',24,red if not pfx else teal,1,'end')
 def tr(y,z):return x0+92+(y+6455)*.345,747+(4830-z)*.345
 out.append(f'<clipPath id="screen{pfx}"><rect x="{x0+11}" y="739" width="523" height="279"/></clipPath><g clip-path="url(#screen{pfx})">')
 d1=cut(pfx+f1,tr);d2=cut(pfx+f2,tr);d3=cut(H,tr)
 path(d3,'#BCCBD1','#4B6B75');path(d2,'#82C9C0',teal);path(d1,'#F4BF83',amber)
 out.append(f'<clipPath id="cp{pfx}"><path d="{d1}"/></clipPath><g clip-path="url(#cp{pfx})">')
 for s in [d2,d3]:path(s,'url(#redh)',red,1.5)
 out.append('</g>')
 x=tr(-6100,0)[0]
 line(x,741,x,1015,'#2C383C',1.8,'6 5')
 lo,hi=zcuts(pfx+f1,2218.5,-6100)
 a1,a2=zcuts(pfx+f2,2218.5,-6100)
 for y in [a1,hi]:dot(x,tr(-6100,y)[1],4.25,'#fff',red,2.5)
 out.append('</g>')
 line(x0+25,1023,x0+519,1023,pale,1.4)
 txt(x0+22,1069,'测线处两昂重叠',23,sub)
 txt(x0+518,1069,('约 %.1f 毫米'%(hi-a1)),26,red,1,'end')
txt(47,1134,'虚线位于柱心向外 745 毫米处。翻转后，头昂在同一测线处还与下方华栱重叠约 44.6 毫米。',23,sub)
line(47,1162,1153,1162,pale)
txt(47,1212,'02',28,teal,1);txt(105,1212,'柱头栌斗的上下尺寸有依据，侧面缺少转折',29,ink,1)
rect(45,1235,530,141,'#fff')
pic(51,1244,208,119,src(292,625,1250,140,80,True))
txt(302,1315,'图纸 11',20,sub,0,'middle')
def proj(y,z):return 451+(y+5355)*.392,1364-(z-3534.3)*.392
path(cut('V003_COLUMN_DOU_2_0',proj),'#99CFC4',teal)
txt(451,1306,'C02',23,ink,1,'middle')
txt(602,1267,'报告记录了两段高度的实测均值',24,ink,1)
txt(602,1312,'平高 58.75 毫米，欹高 116.2 毫米。',24,sub)
txt(602,1357,'C02 的 12 个柱头栌斗侧面均从上到下一斜到底。',22,sub)
line(47,1399,1153,1399,sub,1.3)
txt(47,1431,'资料    《山西平遥镇国寺万佛殿与天王殿精细测绘报告》表 2-26、图 2-27、图纸 11 及 V003 C02 模型。',19,sub)
txt(47,1462,'说明    照片与图纸仅对照可见形态。试验固定构件原点和外形，只改变俯仰角，未改动原模型。',19,sub)
out.append('</svg>')
Path('contour/compare.svg').write_text(''.join(out))
