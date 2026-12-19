from pathlib import Path
import zipfile,hashlib,csv,json
from PIL import Image
root=Path(__file__).resolve().parents[1]
files=[root/p for p in ('README.md','parts.csv','contacts.csv','Wanfo_A03.blend','Wanfo_A03_View.html','Wanfo_A03.png','Wanfo_A03_Frame.png','Wanfo_A03_Walkthrough.mp4','Wanfo_A03_Check.pdf')]
for n in ['src','refs','renders']:files+=[p for p in sorted((root/n).iterdir()) if p.is_file() and p.suffix in {'.png','.py','.json','.txt','.sh','.tpl'} and p.name!='A02_check.json']
assert all(f.is_file()and f.stat().st_size for f in files)
for f in files:
 if f.suffix=='.png':
  with Image.open(f)as im:im.verify()
 if f.suffix=='.csv':
  n=len(list(csv.reader(f.open(encoding='utf-8-sig'))))-1
  assert n=={'parts.csv':311,'contacts.csv':593}[f.name]
 if f.suffix=='.json':json.loads(f.read_text())
assert (root/'Wanfo_A03_Frame.png').read_bytes()==(root/'renders/Frame.png').read_bytes()
assert len([p for p in files if p.parent.name=='renders'])==7
d={str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest()for p in files}
p=root/'Wanfo_A03_Kit.zip'
with zipfile.ZipFile(p,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7)as z:
 for q in files:z.write(q,'Wanfo_A03/'+str(q.relative_to(root)))
 z.writestr('Wanfo_A03/SHA256SUMS.txt',''.join(val+'  '+name+'\n'for name,val in d.items()))
with zipfile.ZipFile(p,'r')as z:
 assert not z.testzip()
 for name,val in d.items():assert hashlib.sha256(z.read('Wanfo_A03/'+name)).hexdigest()==val
 print('ZIP CRC and SHA-256 verified',len(z.namelist()),'items',p.stat().st_size)
