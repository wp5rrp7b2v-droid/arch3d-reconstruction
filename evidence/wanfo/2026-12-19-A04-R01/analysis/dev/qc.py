from pathlib import Path
import hashlib,sys
from PIL import Image
src=next(Path("sources").rglob("WANFO_V003_C02_FULL.blend"))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="f22827ea49771dd0df48fecb70f8fb54c22cf99e9c4c293942b2eaf8f3969ace"
for key,name,size,num in (("exterior","Exterior",(1920,1200),595),("skeleton","Timber",(1800,1200),462)):
    if sys.argv[1:] and key not in sys.argv:continue
    log=Path("dev",key+".log").read_text()
    p=Path("out", "Wanfo_C02_"+name+".png")
    assert "Blender quit" in log and "Saved:" in log and "Error:" not in log
    assert next(line for line in log.splitlines() if line.startswith("FRAME ")).endswith(" "+str(num))
    with Image.open(p) as im:
        assert im.size==size and im.format=="PNG" and im.mode=="RGB"
        im.verify()
    with Image.open(p) as im:
        im.load()
        assert min(b-a for a,b in im.getextrema())>100
        print(p.name, im.size,im.mode,p.stat().st_size,'bytes',im.getextrema(), hashlib.sha256(p.read_bytes()).hexdigest())
