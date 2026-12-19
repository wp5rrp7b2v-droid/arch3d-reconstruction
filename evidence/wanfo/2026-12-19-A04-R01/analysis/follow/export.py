import fitz,sys,os,json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess
def exp(k):
 subprocess.run(['inkscape',f'follow/page{k}.svg','--export-type=pdf','-o',f'follow/page{k}.pdf'],stderr=subprocess.DEVNULL,check=True)
with ThreadPoolExecutor(max_workers=4) as t:
 list(t.map(exp,range(1,6)))
out=fitz.open()
for k in range(1,6):
 doc=fitz.open('follow/page%d.pdf'%k)
 out.insert_pdf(doc)
out.set_metadata({'title':'镇国寺万佛殿 V003 C02 整殿模型复核 R2','subject':'已定位的问题、简化和待核事项','author':'万佛殿模型复核'})
out.set_toc([[1,t,k]for k,t in enumerate(['整殿连通性','10 类已定位问题','5 类简化和 7 类待核事项','补间剖面、立面与检测方法','短木与二昂剖面、南北标注核对'],1)])
out.embfile_add('mesh.json',Path('follow/mesh.json').read_bytes(),filename='mesh.json',desc='C02 mesh groups and sample coordinates')
path='out/Wanfo_C02_Audit_R2.pdf'
out.save(path,garbage=4,deflate=True);out.close()
doc=fitz.open(path)
r=json.loads(doc.embfile_get('mesh.json'))
assert len(r['网格分组'])==595 and len(r['明细'])==765 and len(doc)==5
for k,p in enumerate(doc):
 boxes=[a for a in p.get_text('blocks') if a[6]==0]; print(k+1,round(max(a[2] for a in boxes)),p.rect,len(p.get_text()),p.get_text()[:49])
 p.get_pixmap(matrix=fitz.Matrix(.86,.86)).save('follow/report%d.png'%(k+1))
 assert max(a[2] for a in boxes)<=p.rect.x1-26
