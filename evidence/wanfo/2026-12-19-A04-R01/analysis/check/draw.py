from geom import *
import html
W,H=1200,1280
out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="100%" height="100%" fill="#FAF9F5"/>']
ink='#162F3B'; sub='#4D6068'; pale='#D7DEDC';teal='#006D70'; amber='#AF5811'; red='#B62E26';violet='#574DA1'
def t(x,y,s,size=26,fill=ink,weight=400,align="start"):
 out.append(f'<text x="{x}" y="{y}" fill="{fill}" font-family="Noto Sans CJK SC" font-size="{size}" font-weight="{weight}" text-anchor="{align}">{html.escape(str(s))}</text>')
def line(x1,y1,x2,y2,color=pale,width=1.5,dash=''):
 out.append(f'<path d="M {x1} {y1} L {x2} {y2}" stroke="{color}" stroke-width="{width}" stroke-dasharray="{dash or "none"}" />')
def rect(x,y,w,h,col):
 out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/>')
def dot(x,y,r,col,stroke='none',sw=0):
 out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{stroke}" stroke-width="{sw}"/>')
def marker(x,y,s):
 dot(x,y,17,red,'#faf9f5',2)
 t(x,y+7,s,20,'white',700,'middle')
def connector(xy):
 out.append('<polyline points="'+' '.join(f'{x:.2f},{y:.2f}' for x,y in xy)+f'" fill="none" stroke="{red}" stroke-width="2"/>')
 dot(*xy[0],6,'white',red,3)
def trans(y,z): return (600+y*.092,216+(9050-z)*.092)
def poly(n,stroke,fill,op):
 rings=meshsection(n,2218.5)
 path=''
 for ring in rings:
  path+='M'+' L'.join('%.3f,%.3f'%trans(*p) for p in ring)+' Z '
 if path:out.append(f'<path d="{path}" fill="{fill}" fill-opacity="{op}" fill-rule="evenodd" stroke="{stroke}" stroke-width="1.7" stroke-linejoin="round"/>')
t(52,48,'平遥镇国寺万佛殿    /    V003 C02',23,teal,700)
t(1148,48,'明间东缝  ·  单位为毫米',22,sub,400,'end')
line(52,68,1148,68,sub,1.8)
t(50,130,'原有梁架和临时示意梁占了同一块空间',48,ink,700)
for xx,label,c in [(53,'原局部梁架及三道槫',teal),(435,'C02 新增示意梁架',amber),(815,'V003 临时槫位',violet)]:
 rect(xx,165,29,14,c);t(xx+42,183,label,24,c,700)
rect(50,208,1100,559,'#FFFFFF')
xcut=2218.5
for y in [-5355,0,5355]:
 line(*trans(y,8980),*trans(y,3290),pale,1.6,'7 5')
for n in M:
 if D[n].get('approval')=='D-285' and not n.startswith('west:'):poly(n,teal,'#95D4CB',.89)
for n in M:
 if n.startswith('C02_BENT_E_') or n.startswith('C02_E_'):
  poly(n,amber,'#F6AC56',.63)
 if n.startswith('V003_PURLIN_'):poly(n,violet,'#B9B0F2',.88)
for ny in [-5355,5355]:
 x,y=trans(ny,3300)
 t(x,752,'柱轴',19,sub,400,'middle')
t(604,752,'脊线',19,sub,400,'middle')
# source intersections determined by triangle intersections, not projected bounds
p1=zcuts('RIDGE_PURLIN',xcut,0);p2=zcuts('C02_BENT_E_FOUR_CHUANFU',xcut,0)
q1=zcuts('east:PINGLIANG',xcut,0);q2=zcuts('C02_BENT_E_UPPER_SIX_CHUANFU',xcut,0)
def cover(p,q):return min(p[1],q[1])-max(p[0],q[0])
gaps=zcuts('C02_E_PING_SUPPORT_1',xcut,1320)
low=gaps[0]-p2[1];up=zcuts('C02_BENT_E_PINGLIANG',xcut,1320)[0]-gaps[1]
assert round(low,1)==25 and round(up,1)==20
connector([trans(0,(p1[0]+p2[1])*.5),(455,335),(128,335)])
marker(99,261,'1');t(127,270,'脊槫与示意四椽栿',24,ink,700)
t(127,308,'重合 %.1f 毫米'%cover(p1,p2),25,red,700)
connector([trans(0,(q1[1]+q2[0])*.5),(414,562),(112,562)])
marker(86,486,'2');t(111,494,'平梁与上六椽栿',23,ink,700)
t(111,536,'重合 %.1f 毫米'%cover(q1,q2),25,red,700)
connector([trans(1320,(gaps[1]+7370)/2),(771,284),(813,284)])
connector([trans(1320,(6245+gaps[0])/2),(771,329),(813,329)])
marker(833,238,'3');t(861,247,'示意支柱两端留空',24,ink,700)
t(832,292,'上端距平梁 %.0f 毫米'%up,24,red,700)
t(832,337,'下端距四椽栿 %.0f 毫米'%low,24,red,700)
t(616,246,'临时脊槫',19,violet,700)
t(53,801,'截面取自同版三维网格，选绘相关构件。①② 为脊线处竖向重合长度，③ 为支柱中心线处间隙。',21,sub)
line(52,833,1148,833)
t(50,893,'上平槫的水平位置也相差 1,377 毫米',40,ink,700)
t(52,940,'从屋脊中心线向一侧量，到第一道槫的轴线为止。三行采用相同比例。',24,sub)
orig=abs((M['UPPER_PURLIN_FRONT'][:,:,1].min()+M['UPPER_PURLIN_FRONT'][:,:,1].max())/2)
guide=abs(M['V003_PURLIN_04'][:,:,1].mean())
assert round(orig,2)==1836 and round(guide,2)==3213
x0=372;scale=.194
line(x0,969,x0,1141,sub,2)
line(x0+orig*scale,970,x0+orig*scale,1141,'#ACB8B7',1.8,'5 5')
for y,label,v,c in [(993,'测绘报告 · 图纸 10',1836,ink),(1052,'原局部梁架',orig,teal),(1111,'整殿临时槫位',guide,violet)]:
 t(55,y+8,label,24,c,700); xx=x0+scale*v
 line(x0,y,xx,y,c,5)
 dot(xx,y,8,c)
 t(xx+24,y+9,format(round(float(v)),','),26,c,700)
line(52,1160,1148,1160,sub)
t(53,1204,'依据    《山西平遥镇国寺万佛殿与天王殿精细测绘报告》图纸 10–12（书页 276–278）',21,sub)
t(53,1245,'模型    WANFO_V003_C02_FULL.glb  ·  东缝 X = 2,218.5 mm  ·  仅核查模型几何与图示位置',21,sub)
out.append('</svg>')
open('check/c02.svg','w').write(''.join(out))
