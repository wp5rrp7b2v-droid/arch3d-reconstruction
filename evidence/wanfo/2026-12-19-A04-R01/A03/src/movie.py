"""Generate a silent study movie with the offline mesh viewer's orthographic software rasterizer.
Includes actual read-back solids, no image morphs. Uses the viewer as a rendering component.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import math,base64,os,subprocess,time,sys
root=Path(__file__).resolve().parents[1]
stage=Path('movie').resolve();stage.mkdir(exist_ok=True)
js=(root/'Wanfo_A03_View.html').read_text().split('<script>')[1].split('</script>')[0]
render='function render(){'+js.split('function draw(){')[1].split('function sync(){')[0]
render=render.replace('let r=can.getBoundingClientRect(),q=Math.min(window.devicePixelRatio||1,1650/Math.max(r.width,r.height),2);','let r={width:1620,height:1000},q=1;')
render=render.replace('z+=delta;','z+=delta+rise(base);')
render=render.replace('let k=zoom*Math.min(w*.9/(x1-x0),(h-115*q)*.93/(y1-y0)),cx=(x1+x0)/2,cy=(y1+y0)/2;',"""let cx=(x1+x0)/2,cy=(y1+y0)/2,k=zoom*Math.min(w*.9/(x1-x0),(h-95)*.93/(y1-y0));
 if(sceneId===1 || sceneId===2){cx=350*s;cy=-350*c*b-59*a;k=1.18}
 if(sceneId===3){cx=78*s;cy=-78*c*b-169*a;k=Math.min(5.56,1420/(x1-x0),818/(y1-y0));cx=(x1+x0)*0.5;cy=(y1+y0)*0.5}
 if(sceneId===4){cx=80*s;cy=-80*c*b-173*a;k=5.08;cy=-80*c*b-181*a}
 """)
render=render.replace('+17*q','+0*q').replace('let red=color[0]*L,gr=color[1]*L,bl=color[2]*L;','let red=color[0]*L,gr=color[1]*L,bl=color[2]*L;')
render=render.replace('ctx.putImageData(buf,0,0)','back.putImageData(buf,0,0)')
render=render.replace('if(links&&i!==selected', 'if(sceneId===3 && base.tier<9)continue;if(links&&i!==selected')
render=render.replace('if(solo&&i!==selected)continue;',"""if(solo&&i!==selected)continue;
 if(sceneId===2 && base.tier>=15 && extra>345)continue;""")
render=render.replace('let color=d.cap','if(sceneId===2 && base.tier>=15){col=[165,113,88]}let color=d.cap')
render=render.replace('pix[h+3]=255','pix[h+3]=(sceneId===2&&base.tier>=15?Math.max(0,Math.min(1,(310-extra)/152))*255:255)')
# Lift the resolved roof rows together. Selected joint is then separated in its inverse contact order.
controls="""
let off=document.createElement('canvas');off.width=1620;off.height=1000;let back=off.getContext('2d');
let out=document.createElement('canvas');out.width=1440;out.height=1080;let ctx2=out.getContext('2d',{alpha:false});
let sceneId=0,extra=0;
function rise(d){
 if(sceneId==2)return d.tier>=15?extra:0;
 if(sceneId==4)return d.id==='UZ'?extra:(d.id==='UF'?2*extra:0);
 return 0;
}
const smooth=t=>.5-.5*Math.cos(Math.PI*clamp(t,0,1));
function line2(x,y,u,v,color){ctx2.beginPath();ctx2.strokeStyle=color;ctx2.lineWidth=1.5;ctx2.moveTo(x,y);ctx2.lineTo(u,v);ctx2.stroke()}
function tx(x,y,t,sz,fc,ff='Noto Sans CJK SC',weight=500,align='left'){
 ctx2.font=weight+' '+sz+'px "'+ff+'"';ctx2.fillStyle=fc;ctx2.textAlign=align;ctx2.fillText(t,x,y)
}
function frame(scene,t){
 sceneId=scene;let u=smooth(t);
 mode=scene<=2?0:3;cut=false;links=false;solo=false;zoom=1;lift=0;selected=-1;
 if(scene===1){yaw=47+43*u;pitch=17*(1-u);extra=0}
 if(scene===2){yaw=90+28*smooth((t-.31)/.69);pitch=-13*smooth((t-.31)/.69);extra=395*smooth(t/.59)}
 if(scene===3){yaw=90-30*u;pitch=-12*u;cut=true;selected=byID.UZ}
 if(scene===4){yaw=55+47*u;pitch=18-20*u;links=true;selected=byID.UZ;extra=32*(smooth((t-.025)/.32)-smooth((t-.6)/.33))}
 regroup();render();
 let c=ctx2,ink='#253b36',teal='#106b60',red='#99432d',mut='#52645f',paper='#f7f5ef';
 c.fillStyle=paper;c.fillRect(0,0,1440,1080);
 let grad=c.createRadialGradient(662,444,0,710,492,828);grad.addColorStop(0,'#fffefa');grad.addColorStop(1,'#eeeae0');c.fillStyle=grad;c.fillRect(0,117,1440,798);
 c.save();c.beginPath();c.rect(0,117,1440,798);c.clip();
 c.imageSmoothingEnabled=true;c.imageSmoothingQuality='high';c.drawImage(off,0,86,1440,880);
 c.restore();
 let titles=['','从前檐到后檐','去掉椽，看七道槫','南坡下平槫的托脚','把三件木头拆开看'];
 let tags=['','整榀木架','梁架与铺作','局部剖看','交接试拟'];
 let lines=['','两柱中心相距 10.71 米。明间东侧的这榀木架，从南檐跨到北檐。','两根六椽栿贯通前后柱头。往上看，平梁上的蜀柱和叉手接住脊部。','青色斜木是托脚。它的一端落在梁上，另一端接到上方的枋。','赭黄是上六椽栿，青色是托脚，灰蓝是槫间枋。暗处的削口仍是推定。'];
 let notes=['','镇国寺万佛殿    /    明间东缝    ·    A03','隐藏椽子仅为看清梁架，画面未展示真实拆屋工序。','转动局部剖面，沿面阔方向只取一段。','为观察交接而拉开距离，未复原匠人实际施工顺序。'];
 c.fillStyle=red;c.fillRect(58,40,10,42);
 tx(88,82,titles[scene],47,ink,'Noto Serif CJK SC',700);
 tx(1382,73,'镇国寺万佛殿    /    A03       0'+scene+'    '+tags[scene],25,teal,'Noto Sans CJK SC',600,'right');
 line2(55,116,1385,116,'#cfc9bd');line2(55,916,1385,916,'#cfc9bd');
 tx(59,982,lines[scene],34,ink,'Noto Sans CJK SC',600);tx(60,1035,notes[scene],24,mut);
 c.fillStyle='#e4ded3';c.fillRect(0,1072,1440,8);c.fillStyle=teal;c.fillRect(0,1072,1440*(scene-1+t)/4,8);
 return out.toDataURL('image/jpeg',.951).split(',')[1]
}
"""
with sync_playwright()as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROME'),headless=True,args=['--disable-dev-shm-usage','--no-sandbox'])
 a=b.new_page(viewport={'width':1280,'height':800})
 a.goto((root/'Wanfo_A03_View.html').as_uri())
 a.wait_for_timeout(260)
 a.add_script_tag(content=render+controls)
 a.evaluate('document.fonts.ready')
 def frame(s,t):return base64.b64decode(a.evaluate('([s,t])=>frame(s,t)',[s,t]))
 if 'test' in sys.argv:
  for i,(s,t) in enumerate([(1,0),(1,1),(2,.22),(2,1),(3,0),(3,1),(4,.45),(4,1)]):
   (stage/f't{i}.jpg').write_bytes(frame(s,t))
 else:
  start=time.time()
  cmd=['ffmpeg','-loglevel','error','-y','-f','image2pipe','-framerate','24','-c:v','mjpeg','-i','pipe:0','-an','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-profile:v','high','-level','4.0','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-preset','fast','-threads','4','-crf','16','-movflags','+faststart','../Wanfo_A03_Walkthrough.mp4']
  v=subprocess.Popen(cmd,stdin=subprocess.PIPE)
  for s,frames in enumerate((114,120,126,144),1):
   for i in range(frames):
    img=frame(s,max(0,min(1,(i-5)/(frames-12))))
    v.stdin.write(img)
   print('shot',s,round(time.time()-start,1),flush=True)
  v.stdin.close();assert v.wait()==0
 b.close()
