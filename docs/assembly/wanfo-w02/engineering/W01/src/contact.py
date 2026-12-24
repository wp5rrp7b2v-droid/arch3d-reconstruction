import fitz,glob
from PIL import Image,ImageDraw
from pathlib import Path
p=fitz.open(glob.glob('recovered/*/山*pdf')[0])
out=Path('W01')
def sheet(pages,tag):
 w,h=290,450
 im=Image.new('RGB',(w*4,h*((len(pages)+3)//4)), 'white')
 d=ImageDraw.Draw(im)
 for i,n in enumerate(pages):
  pp=p[n-1];px=pp.get_pixmap(matrix=fitz.Matrix(.55,.55));a=Image.frombytes("RGB",[px.width,px.height],px.samples);a.thumbnail((w-8,h-24))
  x=(i%4)*w;y=(i//4)*h;im.paste(a,(x+(w-a.width)//2,y+22));d.text((x+8,y+5),f'PDF p{n}',fill='black')
 im.save(out/(tag+'.jpg'),quality=91)
sheet(list(range(65,81)),'ang')
