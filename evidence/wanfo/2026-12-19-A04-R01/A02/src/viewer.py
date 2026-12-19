import json,base64
from restore_refs import ensure_scans
ensure_scans()
from pathlib import Path
def read(n):return json.loads(Path(n+'.json').read_text())
def im(n):return base64.b64encode(Path(n).read_bytes()).decode()
J=read('reopen_check')
assert J['order']==read('baseline_check')['order']
def package(t):
 return json.dumps([dict(id=k,**t[k])for k in J['order']],ensure_ascii=False,separators=(',',':'))
Path('../Wanfo_A02_View.html').write_text(Path('viewer.tpl').read_text().replace('__DATA__',package(read('reopen'))).replace('__OLD__',package(read('baseline'))).replace('__OLDPIC__',im('../renders/A01Matched.png')).replace('__MATCH__',im('../renders/Matched.png')).replace('__PHOTO__',im('../scan/c73_417.png')))
