"""Optional: recover proportional reference windows from the owner's local fine survey PDF."""
from pathlib import Path
from PIL import Image
import io,sys,fitz,json
d=fitz.open(sys.argv[1]);out=Path('../refs');out.mkdir(exist_ok=True)
def extract(k):
 p=d[k-1];l=max(p.get_images(),key=lambda q:q[2]*q[3])
 im=Image.open(io.BytesIO(d.extract_image(l[0])['image'])).convert('RGB')
 return im.transpose(Image.Transpose.ROTATE_270) if im.width<im.height else im
for fi,(heads,guess) in json.load(open('pick.json')).items():
 im=extract(281+int(fi)).convert('L');assert im.size==(3226,2225),im.size
 for i,(x,y) in enumerate(guess+heads):
  x,y=round(x),round(y);im.crop((x-44,y-44,x+44,y+44)).save(out/('p%02d_%d.png'%(int(fi),i)))
extract(302).crop((2130,500,2740,1060)).save(out/'side19.png')
extract(294).crop((1145,595,2320,1212)).save(out/'mid13.png')
