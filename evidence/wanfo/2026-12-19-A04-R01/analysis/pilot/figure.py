from pathlib import Path
import glob,fitz,json,html,base64,numpy as np
result=json.load(open('pilot/results.json'))
pdf=fitz.open(glob.glob('sources/*/*.pdf')[0])
ink='#142E3B';gray='#45606A';green='#007667';red='#C63827';pale='#D9E2DF';blue='#425B93'
W,H=1200,1450
out=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="100%" height="100%" fill="white"/>']
def txt(x,y,s,size=25,fill=ink,bold=0,align='start'):
 out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-family="Noto Sans CJK SC" font-weight="{700 if bold else 400}" text-anchor="{align}" fill="{fill}">{html.escape(str(s))}</text>')
def line(x,y,xx,yy,c=pale,sw=2,dash="none"):
 out.append(f'<path d="M{x},{y} L{xx},{yy}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-dasharray="{dash}"/>')
def rect(x,y,w,h,c):
 out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
def mark(x,y,k):
 if k=='C02':
  for col,sw in [('white',9),(red,5)]:
   line(x-8,y-8,x+8,y+8,col,sw);line(x-8,y+8,x+8,y-8,col,sw)
 elif k=='new':
  for col,sw in [('white',8),(green,4)]:
   out.append(f'<circle cx="{x}" cy="{y}" r="11.2" stroke="{col}" stroke-width="{sw}" fill="none"/>')
  out.append(f'<circle cx="{x}" cy="{y}" r="2.2" fill="{green}"/>')
 else:
  out.append(f'<path d="M{x},{y-10} l10,10 -10,10 -10,-10z" fill="{blue}" stroke="white" stroke-width="2"/>')
def panel(q,start,left,upper,cw,ch):
 p=pdf[q+280]; k=p.rect.height/3226;scale=1120/cw
 rr=fitz.Rect(upper*k,p.rect.height-(left+cw)*k,(upper+ch)*k,p.rect.height-left*k)
 pix=p.get_pixmap(matrix=fitz.Matrix(1/k,1/k).prerotate(90),clip=rr)
 content=base64.b64encode(pix.tobytes("png")).decode()
 t=start+52
 out.append(f'<image x="40" y="{t}" width="{pix.width*scale}" height="{pix.height*scale}" preserveAspectRatio="none" xlink:href="data:image/png;base64,{content}"/>')
 def convert(pts):
  return (pts-np.array([pix.x+3226,pix.y]))*scale+[40,t]
 d=result[str(q)];origin=np.array(d['origin']);R=np.array(d['R']);s=d['scale']
 def xy(c):return convert(origin+np.array(d[c])@R.T*s)
 for k in ['C02','new']:
  for j,(x,y) in enumerate(xy(k)):
   if j==3:continue
   mark(x,y,k)
 mark(*xy("obs")[3],"reference")
 name='明间东缝' if q==11 else '明间西缝'
 maxerr=max(np.delete(d['new_err'],3))
 rect(40,start-1,1120,54,'#EEF3F1')
 txt(56,start+35,f'图纸 {q}    {name}',27,ink,1)
 txt(1140,start+35,f'6 个检验点均通过    最大图面偏差约 {round(maxerr)} 毫米',24,green,1,'end')
 print(q,pix.x,pix.y,xy('obs')[3],t+pix.height*scale)
txt(48,49,'平遥镇国寺万佛殿    /    梁架定位试验',23,green,1)
txt(1153,49,'图纸 08、10 建模     ·     图纸 11、12 复核',21,gray,0,'end')
line(48,70,1152,70)
txt(45,130,'七道槫的位置能对上测绘剖面吗？',48,ink,1)
mark(62,178,'new');txt(88,187,'简化骨架预测的槫顶',24,green,1)
mark(436,178,'C02');txt(460,187,'C02 临时槫顶',24,red,1)
mark(780,178,'ref');txt(806,187,'脊槫定高度，不计分',24,blue,1)
panel(11,222,160,300,2900,1110)
panel(12,728,40,350,3000,1170)
line(47,1237,1153,1237)
txt(50,1281,'对照结果',26,ink,1)
txt(201,1281,'按约 54 毫米粗筛，简化骨架通过 12 / 12，C02 临时槫位通过 0 / 12。',25,ink,1)
txt(50,1327,'每张图以两柱柱头中心定方向和比例，以脊槫顶定相对高度。偏差按剖面中两点间的距离计算。',21,gray)
txt(50,1365,'底图含点云投影，读数取自推算线图。叠图只能核查相对位置，不能证明实物精度或构件接触。',21,gray)
txt(50,1417,'资料    《山西平遥镇国寺万佛殿与天王殿精细测绘报告》书页 277–278    ·    WANFO_V003_C02_FULL.glb',20,gray)
out.append('</svg>');Path("pilot/cross.svg").write_text("".join(out))
