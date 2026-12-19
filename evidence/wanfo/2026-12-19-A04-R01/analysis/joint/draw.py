from geom import *
from pathlib import Path
import html,base64
W,H=1200,1312
paper='#F8F7F2';ink='#162F37';sub='#42575F';pale='#D2DBD8';teal='#116D68';amber='#AD5718';red='#B52728';stone='#6A685D'
out=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{paper}"/>']
def t(x,y,s,size=26,fill=ink,weight=400,align='start'):
 out.append(f'<text x="{x}" y="{y}" fill="{fill}" font-family="Noto Sans CJK SC" font-size="{size}" font-weight="{weight}" text-anchor="{align}">{html.escape(str(s))}</text>')
def line(x1,y1,x2,y2,color=pale,width=1.5,dash='none'):
 out.append(f'<path d="M {x1} {y1} L {x2} {y2}" stroke="{color}" stroke-width="{width}" stroke-dasharray="{dash}" />')
def rect(x,y,w,h,c,op=1):
 out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" fill-opacity="{op}"/>')
def dot(x,y,r,col,stroke='none',sw=0):
 out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{stroke}" stroke-width="{sw}"/>')
def pic(x,y,w,h,f):
 src=base64.b64encode(Path('joint/'+f+'.png').read_bytes()).decode()
 out.append(f'<image x="{x}" y="{y}" width="{w}" height="{h}" xlink:href="data:image/png;base64,{src}"/>')
def cap(x,y,id,s):
 t(x,y,id,27,teal,700);t(x+51,y,s,28,ink,700)
def label(x,y,s,c,x1,y1,x2,y2):
 t(x,y,s,24,c,700);line(x1,y1,x2,y2,c,1.7);dot(x2,y2,4.5,'#fff',c,2)
t(47,53,'平遥镇国寺万佛殿     /     V003 C02',24,teal,700)
t(1150,53,'明间东缝  ·  模型节点复核',23,sub,400,'end')
line(48,74,1152,74,sub,1.5)
t(46,137,'华栱和令栱能扣合，临时梁却穿过了接头',46,ink,700)
rect(44,176,493,871,'#FFFFFF');rect(552,176,604,494,'#FFFFFF');rect(552,685,604,362,'#FFFFFF')
cap(69,222,'01','拆开看槽口')
cap(579,222,'02','四件合拢')
cap(579,732,'03','加回 C02 临时下六椽栿')
x=84;y=250;h=775;w=h*1695/3201;cx=x+w/2
line(cx,y+48,cx,y+h-42,'#9BB1B0',1.7,'5 5')
pic(x,y,w,h,'explode')
label(71,326,'上方的斗',stone,174,317,215,317)
label(391,449,'令栱',amber,381,441,319,507)
label(74,700,'华栱',teal,138,693,199,766)
label(71,943,'栌斗',stone,139,935,203,935)
for pos in [411,630,848]:
 out.append(f'<path d="M{cx-6},{pos-8} l6,7 6,-7" fill="none" stroke="#76928F" stroke-width="2.5"/>')
pic(581,238,541,541*1175/1695,'fitted')
t(854,644,'两栱的水平接触面为 153 × 149 毫米',24,teal,700,'middle')
# Through the actual GLB in the XZ plane at y=1836 mm. Same scale in X and Z.
def tr(x,z):return 854+(x-2218.5)*.528, 887-(z-4135.8)*.528
def section(n,color,stroke):
 M['tmp']=M[n][:,:,[1,0,2]]
 paths=meshsection('tmp',1836)
 assert paths and all(q[0]==q[-1] for q in paths)
 path=''.join('M'+' L'.join('%.3f,%.3f'%tr(*p) for p in q)+'Z' for q in paths)
 out.append(f'<path d="{path}" fill="{color}" fill-rule="evenodd" stroke="{stroke}" stroke-width="1.35" stroke-linejoin="round"/>')
for a,c,b in [('LUDOU','#C7C6BB',stone),('HUAGONG','#56AFA6',teal),('LINGGONG','#F0AB62',amber),('CENTRE_DOU','#C7C6BB',stone)]:section('east:'+a+'_FRONT',c,b)
n='C02_BENT_E_LOWER_SIX_CHUANFU'
M['tmp']=M[n][:,:,[1,0,2]]
loop=meshsection('tmp',1836)[0]
mn=np.min(loop,axis=0);mx=np.max(loop,axis=0)
assert np.allclose(mn,[2066,4047.5],atol=.01) and np.allclose(mx,[2371,4352.5],atol=.01)
x1,y1=tr(mn[0],mx[1]);x2,y2=tr(mx[0],mn[1])
out.append('<defs><pattern id="h" patternUnits="userSpaceOnUse" width="10" height="10" patternTransform="rotate(35)"><path d="M 0,0 V10" stroke="#BB1C20" stroke-width="3.6"/></pattern></defs>')
rect(x1,y1,x2-x1,y2-y1,'#F76E67',.24)
out.append(f'<rect x="{x1}" y="{y1}" width="{x2-x1}" height="{y2-y1}" fill="url(#h)" stroke="{red}" stroke-width="2.5"/>')
t(579,795,'沿令栱剖切',21,sub,400)
line(x2+1,799,972,799,red,1.7);t(981,806,'临时梁截面',23,red,700)

out.append(f'<polyline points="854,860 900,965 965,965" fill="none" stroke="{red}" stroke-width="2"/>')
dot(854,860,5,'white',red,2)
t(977,976,'与令栱重叠',23,red,700)
t(975,1012,'106.5 毫米',23,red,700)
t(579,1020,'从交点中心剖开',21,sub)
line(48,1081,1152,1081,sub,1.4)
t(49,1132,'测绘记录',24,teal,700)
t(205,1132,'华栱截面 221 × 153 毫米，令栱截面 213 × 149 毫米。',25)
t(49,1180,'模型推定',24,amber,700)
t(205,1180,'交叉处上下各留 106.5 毫米。测绘表未列槽深，原殿做法待核。',25)
t(49,1236,'图中红色斜线表示示意梁，其截面在中心处覆盖了令栱所留的全部高度。',21,sub)
t(49,1279,'依据  ·  《山西平遥镇国寺万佛殿与天王殿精细测绘报告》附件 1-9，第 332 页，及 C02 模型网格。',20,sub)
out.append('</svg>')
Path('joint/diagram.svg').write_text(''.join(out))
