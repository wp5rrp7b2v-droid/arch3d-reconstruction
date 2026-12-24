import glob,fitz,io,hashlib
from PIL import Image
from pathlib import Path
p=Path(glob.glob('recovered/*/山*pdf')[0])
assert hashlib.sha256(p.read_bytes()).hexdigest()=='94c2fedef64fd81ce225e04da4757d33ada34b9413b01baaf023fa72baed3472'
d=fitz.open(p)
def page(n):
 p=d[n-1];l=max(p.get_images(),key=lambda q:q[2]*q[3])
 return Image.open(io.BytesIO(d.extract_image(l[0])['image'])).convert('RGB')
def crop(n,box,name,rot=False,z=1):
 im=page(n)
 if rot:im=im.transpose(Image.Transpose.ROTATE_270)
 im=im.crop(box)
 if z!=1:im=im.resize(tuple(int(a*z)for a in im.size))
 im.save('W02/ref/'+name+'.png')
crop(294,(1860,465,3010,1240),'section13',True)
crop(290,(186,740,745,1280),'plan09',False,1.5)
crop(84,(315,240,1720,1195),'photo42',False,.7)
crop(343,(271,1845,2040,2251),'table',False,0.7)
