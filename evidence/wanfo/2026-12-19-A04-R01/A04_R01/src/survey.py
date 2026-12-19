"""Extract matching crops from an owner's copy; the PDF is not needed for normal verification."""
from pathlib import Path
from PIL import Image
import io,sys,fitz
d=fitz.open(sys.argv[1]);out=Path('../refs');out.mkdir(exist_ok=True)
def extract(k):
 p=d[k-1];l=max(p.get_images(),key=lambda q:q[2]*q[3])
 im=Image.open(io.BytesIO(d.extract_image(l[0])['image'])).convert('RGB')
 return im.transpose(Image.Transpose.ROTATE_270) if im.width<im.height else im
a=extract(302);assert a.size==(3226,2225)
for nm,rect in [('front',(490,440,1050,1060)),('side19',(2130,500,2740,1060)),('plan',(1250,0,1900,490)),('plan2',(1240,1190,1860,1740)),('axon',(1270,510,1925,1120))]:
 a.crop(rect).save(out/(nm+'.png'))
extract(294).crop((1145,595,2320,1212)).save(out/'mid13.png')
