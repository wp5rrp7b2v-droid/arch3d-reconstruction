from pathlib import Path
import zipfile,hashlib,csv,json,fitz
from PIL import Image
root=Path(__file__).resolve().parents[1]
files=[root/p for p in ('README.md','parts.csv','contacts.csv','Wanfo_A04.blend','Wanfo_A04_View.html','Wanfo_A04.png','Wanfo_A04_Frame.png','Wanfo_A04_Walkthrough.mp4','Wanfo_A04_Check.pdf')]
for n in ['src','refs','renders']:files+=[p for p in sorted((root/n).iterdir()) if p.is_file() and p.suffix in {'.png','.py','.json','.txt','.sh','.tpl'}]
assert all(f.is_file()and f.stat().st_size for f in files)
for f in files:
 if f.suffix=='.png':
  with Image.open(f)as im:im.verify()
 if f.suffix=='.csv':
  n=len(list(csv.reader(f.open(encoding='utf-8-sig'))))-1
  assert n=={'parts.csv':719,'contacts.csv':1454}[f.name]
 if f.suffix=='.json':json.loads(f.read_text())
 if f.suffix=='.pdf':
  doc=fitz.open(f)
  assert len(doc)==4 and '719' in doc[0].get_text() and '1,334' in doc[3].get_text()
 if f.suffix=='.html':
  t=f.read_text();assert '__DATA__' not in t and '713 / 713' not in t and '719 / 719' in t and '<script src' not in t
assert len([p for p in files if p.parent.name=='renders'])==3
d={str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest()for p in files}
p=root/'Wanfo_A04_Kit.zip'
with zipfile.ZipFile(p,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7)as z:
 for q in files:z.write(q,'Wanfo_A04/'+str(q.relative_to(root)))
 z.writestr('Wanfo_A04/SHA256SUMS.txt',''.join(val+'  '+name+'\n'for name,val in d.items()))
with zipfile.ZipFile(p,'r')as z:
 assert not z.testzip()
 for name,val in d.items():assert hashlib.sha256(z.read('Wanfo_A04/'+name)).hexdigest()==val
 print('A04',len(z.namelist()),'files',len(d),'verified hashes, bytes',p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest())
