"""Report tools. Store CJK outlines as a small embedded TrueType subset. No external fonts needed to view the PDF."""
import io,math,json,os
from pathlib import Path
from fontTools.ttLib import TTFont as CJK
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor as col
from reportlab.lib.utils import ImageReader
from PIL import Image
import numpy as np
import manifold3d as m
def reg(name,style):
 font=Path(os.getenv('CJKDIR','/usr/share/fonts/opentype/noto'))/('Noto'+style+'.ttc')
 src=CJK(font,fontNumber=2)
 chars=set(Path('report.py').read_text()+Path('paper.py').read_text()+''.join(chr(i)for i in range(32,127)))
 cm={ord(i):src.getBestCmap()[ord(i)] for i in chars if ord(i) in src.getBestCmap() and ord(i)<65536}
 keys=['.notdef']+sorted(set(cm.values()))
 fb=FontBuilder(1000,isTTF=True)
 fb.setupGlyphOrder(keys);fb.setupCharacterMap(cm)
 gs=src.getGlyphSet();out={}
 for k in keys:
  pen=TTGlyphPen(None);gs[k].draw(Cu2QuPen(pen,1.05,reverse_direction=True));out[k]=pen.glyph()
 fb.setupGlyf(out)
 fb.setupHorizontalMetrics({k:src['hmtx'][k]for k in keys});fb.setupHorizontalHeader(ascent=880,descent=-120)
 fb.setupNameTable({'familyName':name,'styleName':'Regular','psName':name,'fullName':name})
 fb.setupOS2(sTypoAscender=880,sTypoDescender=-120,usWinAscent=1160,usWinDescent=288)
 fb.setupPost();fb.setupMaxp()
 stream=io.BytesIO();fb.save(stream);stream.seek(0);pm.registerFont(TTFont(name,stream));src.close()
reg('WFText','SansCJK-Regular');reg('WFStrong','SansCJK-Bold');reg('WFTitle','SerifCJK-Bold')
W,H=1000,1340
B='#f9f7f2';I='#222e2d';K='#505e5c';T='#086e66';R='#99432d';G='#c8c4b9';O='#ad7838';P='#e5eeea';D='#f0e6dc';white='#ffffff'
c=canvas.Canvas('../Wanfo_A04_Check.pdf',pagesize=(W*.6,H*.6),pageCompression=1)
c.setTitle('镇国寺万佛殿 · 明间两榀 A04 | 沿面阔的连接与补间铺作');c.setAuthor('镇国寺万佛殿复原研究 · A04')
c.setCreator('万佛殿 A04 · Blender 4.3.2 / ReportLab')
S=json.load(open('reopen.json'));V=json.load(open('reopen_verified.json'));Dg=json.load(open('drawing_check.json'))
polys={}
def cut(k):
 if k not in polys:
  t=S[k];M=m.Manifold(m.Mesh64(np.array(t['v']),np.array(t['f'],np.uint64)))
  polys[k]=M.transform(((0,1,0,0),(0,0,1,0),(1,0,0,0))).slice(.05).simplify(.001).to_polygons()
 return polys[k]
def rect(x,y,w,h,fc):
 c.setFillColor(col(fc));c.rect(x,H-y-h,w,h,stroke=0,fill=1)
def text(x,y,t,size=21,fc=I,bold=0,where='left',limit=None):
 name=['WFText','WFStrong','WFTitle'][bold];ln=pm.stringWidth(t,name,size)
 if limit and ln>limit:size*=limit/ln
 c.setFont(name,size);c.setFillColor(col(fc));fn={'left':c.drawString,'right':c.drawRightString,'mid':c.drawCentredString}[where]
 fn(x,H-y,t)
def line(x,y,u,v,fc=G,w=1,dash=0):
 c.saveState();c.setStrokeColor(col(fc));c.setLineWidth(w)
 if dash:c.setDash([dash,dash])
 c.line(x,H-y,u,H-v);c.restoreState()
def circle(x,y,r,fc,sc='',lw=1):
 c.saveState()
 if fc:c.setFillColor(col(fc))
 if sc:c.setStrokeColor(col(sc))
 c.setLineWidth(lw);c.circle(x,H-y,r,stroke=int(bool(sc)),fill=int(bool(fc)));c.restoreState()
def crop(x,y,w,h):
 c.saveState();a=c.beginPath();a.rect(x,H-y-h,w,h);c.clipPath(a,stroke=0)
def stop():c.restoreState()
def picture(path,x,y,w,h,box=None,fit='contain'):
 f=Image.open('../'+path)
 if box:f=f.crop(box)
 a,b=f.size;q=(min if fit=='contain' else max)(w/a,h/b)
 x0=x+(w-a*q)*.5;y0=y+(h-b*q)*.5
 if not path.startswith('refs/'):
  bio=io.BytesIO();f.convert('RGB').save(bio,'JPEG',quality=94,subsampling=0,optimize=True);bio.seek(0);datum=ImageReader(bio)
 else:datum=ImageReader(f)
 crop(x,y,w,h);c.drawImage(datum,x0,H-y0-b*q,a*q,b*q);stop()
 return (x0-(box[0]if box else 0)*q,y0-(box[1]if box else 0)*q,q)
def draw(k,func,fc=None,sc=I,lw=.9,alpha=1):
 pp=cut(k)
 if not pp:return
 c.saveState();c.setFillAlpha(alpha);c.setStrokeAlpha(alpha)
 if fc:c.setFillColor(col(fc))
 if sc:c.setStrokeColor(col(sc))
 c.setLineWidth(lw);c.setLineJoin(1);p=c.beginPath()
 for q in pp:
  for i,v in enumerate(q):
   x,y=func(*v);(p.moveTo if not i else p.lineTo)(x,H-y)
  p.close()
 c.drawPath(p,stroke=int(bool(sc)),fill=int(bool(fc)),fillMode=0);c.restoreState()
def header(i,label,title,sub):
 c.scale(.6,.6);rect(0,0,W,H,B);rect(54,38,8,22,R)
 text(76,57,'山西平遥     /     镇国寺万佛殿',17,K,1)
 text(946,57,'A04     /     '+label,17,K,1,'right');line(54,77,946,77)
 text(54,146,title,46,I,2,limit=887);text(55,192,sub,21,K,limit=886)
 line(54,1261,946,1261);text(54,1303,'明间两榀木架    /    几何试装',16,K)
 text(500,1303,'按测绘资料推拟   ·   仅供研究展示',16,K,0,'mid')
 text(946,1303,f'0{i}    /    04',17,I,1,'right')
def h(x,y,t):text(x,y,t,25,I,1)
def lines(x,y,ll,size=20,fc=K,step=32,w=887):
 for i,s in enumerate(ll):text(x,y+i*step,s,size,fc,limit=w)
def badge(x,y,msg,color=T):
 rect(x,y-20,8,22,color);text(x+21,y,msg,21,color,1)
def leader(x,y,u,v,l,fc=I,anchor='left'):
 line(x,y,u,v,fc,1.4);circle(x,y,3.9,fc,white,.8)
 line(u,v,u+(14 if anchor=='left' else -14),v,fc,1.4)
 text(u+(21 if anchor=='left' else -21),v+6,l,18,fc,1,anchor)
def page():c.showPage()
