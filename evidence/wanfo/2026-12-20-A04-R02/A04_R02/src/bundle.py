from pathlib import Path
import hashlib,csv,zipfile,fitz,subprocess,json
from PIL import Image
root=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
base='Wanfo_A04_R02'
files=[root/(base+x)for x in ['.blend','.mp4','_View.html','_Check.pdf','.png','_Bay.png']]
files+=[root/'README.md']
for tag,n in [('parts',727),('contacts',1470),('delta_contacts',9),('north_dou',25)]:
 p=root/(tag+'.csv');files.append(p);assert len(list(csv.reader(p.open(encoding='utf-8-sig'))))==n+1
files+=sorted(p for p in (root/'src').iterdir()if p.is_file()and p.suffix in ['.py','.sh','.tpl','.json','.txt'])
files+=[root/'renders'/(k+'.png')for k in ['Face','Before','Exploded','Stack','All','Inner','North','Reveal','Hall']]
files+=[root/'refs'/(k+'.png')for k in ['side19','front','mid13','plan','plan2','axon','north03','rear47','widths','lengths','jumpR','jumpL']]
for p in files:
 assert p.is_file() and p.stat().st_size,p
 if p.suffix=='.png':
  im=Image.open(p);im.verify()
 if p.suffix=='.json':json.loads(p.read_text())
 if p.suffix=='.pdf':
  d=fitz.open(p);assert len(d)==6
  for pg,txt in zip(d,['各补一对斗','同一视角','北明补','七只斗','90.6%','727']):
   assert txt in pg.get_text() and '�' not in pg.get_text()
   for x,y,u,v,*_ in pg.get_text('blocks'):
    assert x>0 and y>0 and u<=pg.rect.width+1 and v<=pg.rect.height+1
 if p.suffix=='.html':
  t=p.read_text();assert '<script src' not in t and '__DATA__' not in t and 'NI_D5E' in t and 'NI_D4LW' in t
 if p.suffix=='.mp4':
  x=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,nb_frames,duration','-of','json',str(p)]))['streams'][0]
  assert (x['codec_name'],x['width'],x['height'],int(x['nb_frames']),float(x['duration']))==('h264',1080,1350,360,15.)
assert all(json.loads((root/'src'/(n+'_verified.json')).read_text())['pass'] for n in ['pilot','stock','reopen'])
assert len(json.loads((root/'src/ui_result.json').read_text()))==3
assert json.loads((root/'src/seating.json').read_text())['passed']
assert json.loads((root/'src/north_check.json').read_text())['scale_ok']
manifest={q[66:]:q[:64] for q in (root/'src/R01_manifest.txt').read_text().splitlines()}
assert len(manifest)==74
for a,b in [('R01','stock'),('R01_check','stock_check'),('R01_back','reopen'),('R01_back_check','reopen_check')]:
 assert sha(root/'src'/(a+'.json'))==manifest['src/'+b+'.json']
assert all(not a['errors'] and a['external_requests']==0 for a in json.loads((root/'src/ui_result.json').read_text()))
d={str(p.relative_to(root)):sha(p)for p in files};assert len(d)==len(files)
archive=root/(base+'_Kit.zip')
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7)as z:
 for k in d:z.write(root/k,base+'/'+k)
 z.writestr(base+'/SHA256SUMS.txt',''.join(v+'  '+k+'\n'for k,v in d.items()))
with zipfile.ZipFile(archive) as z:
 assert not z.testzip() and len(z.namelist())==len(d)+1
 assert all(hashlib.sha256(z.read(base+'/'+k)).hexdigest()==v for k,v in d.items())
 print(len(d),'hashes',len(z.namelist()),'entries',archive.stat().st_size,sha(archive))
