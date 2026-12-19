import json
from pathlib import Path
T=json.load(open('reopen.json'));J=json.load(open('reopen_check.json'))
data=[dict(id=k,**T[k])for k in J['order']]
Path('Wanfo_A01_View.html').write_text(Path('viewer.tpl').read_text().replace('__DATA__',json.dumps(data,ensure_ascii=False,separators=(',',':'))))
