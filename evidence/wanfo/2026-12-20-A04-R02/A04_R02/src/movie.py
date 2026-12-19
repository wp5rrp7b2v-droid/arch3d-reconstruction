"""Silent visual review. Each frame is reprojected from the two Blender readbacks in the offline viewer."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os,sys,base64,subprocess
url=Path('../Wanfo_A04_R02_View.html').resolve()
source=url.read_text().split('<script>')[1].split('</script>')[0]
render='function drawFrame(){'+source.split('function draw(){')[1].split('function sync(){')[0]
render=render[:render.index(' let r=can.')]+' let r={width:1240,height:1170},q=1;\n'+render[render.index(' let w=Math.round'):]
render=render.replace('let [x,y,z]=d.v[j],t=d.vv[j];z+=delta;','let [x,y,z]=d.v[j],t=d.vv[j];z+=delta;')
render=render.replace('h/2+10*q','h/2').replace('(h-(r.width<600?125:156)*q)*.98','h*.95')
a=render.index('  let delta=');b=render.index('  for(let j=0;',a)
render=render[:a]+"""  let delta=0;
  if(phase===3)for(let j=1;j<=base.lvl;j++)delta+=13.5*(1-ease((clock-.12-(j-1)*.175)/.175));
"""+render[b:]
render=render.replace(' for(let i of visible){',""" if(phase===3){
  k=8.53;cx=0;cy=-128*a-27*a*(1-ease((clock-.12)/.7));
 }
 for(let i of visible){""")
render=render.replace('let k=zoom','let k=zoom')
controls="""
let phase=0,clock=0;
let out=document.createElement('canvas');out.width=1080;out.height=1350;let pen=out.getContext('2d',{alpha:false});
let ease=(u)=>(1-Math.cos(Math.PI*clamp(u,0,1)))*.5;
function label(x,y,txt,h,color,weight=500,align='left',font='Noto Sans CJK SC'){
 pen.fillStyle=color;pen.font=weight+' '+h+'px "'+font+'"';pen.textAlign=align;pen.fillText(txt,x,y)
}
function bar(x,y,w,h,c){pen.fillStyle=c;pen.fillRect(x,y,w,h)}
function motion(scene,t,progress){
 phase=scene;clock=t;selected=-1;solo=links=dots=false;lift=0;mark=true;zoom=1;
 data=decks[scene===1?0:1];revision=scene===1?0:1;mode=scene<3?2:scene===3?0:1;
 if(scene<=2){yaw=0;pitch=0}
 if(scene===3){yaw=13+15*ease(t);pitch=-17+31*ease((t-.52)/.48)}
 if(scene===4){yaw=35+63*ease(t);pitch=-19+21*ease(t)}
 regroup();drawFrame();
 const ink='#243430',teal='#086c65',gray='#59645f',red='#a44e33',edge='#ccc8bc';
 bar(0,0,1080,1350,'#f9f7f1');
 bar(52,44,9,29,red);label(82,69,'镇国寺万佛殿     /     北檐明间补间',27,gray,600);
 label(1026,68,'A04-R02      /      0'+scene,27,teal,600,'right');
 let part=Math.min(3,Math.max(0,Math.floor((t-.12)/.175)));
 let titles=['','R01 北檐 · 正面','R02 候选 · 正面','柱心线上的两排斗','放回北檐补间'];
 let sub=['','原来最上排只有一处，次顶排有三处。','上排三处，次顶排五处。青色标出四只新斗。',['次顶层三斗落在下方长栱形枋段上。','承梁枋压在三斗上，枋面保持平直。','最上排三斗向中间收，两端各补一只。','斜顶枋从底面让位，顶面保留原椽坡。'][part],'四只新斗都位于柱心线，前后各层保持原位。'];
 label(52,146,titles[scene],52,ink,700,'left','Noto Serif CJK SC');bar(52,176,976,2,edge);
 pen.drawImage(can,44,188,992,936);
 bar(52,1141,976,2,edge);
 label(52,1210,sub[scene],35,ink,600);
 let note=scene<=2?'按图纸 19 范围截取枋段，只比较可见轮廓和斗位。':scene===3?'分层移动用于观察接触关系，未复原古代施工顺序。':'三枋局部形制为试拟，已审南侧、梁架和屋面本轮未改。';
 label(54,1274,note,27,gray);bar(0,1340,1080,10,'#e5ddd0');bar(0,1340,1080*progress,10,teal)
 return out.toDataURL('image/jpeg',.958).split(',')[1]
}
"""
with sync_playwright() as p:
 b=p.chromium.launch(headless=True,executable_path=os.getenv('CHROME'),args=['--disable-dev-shm-usage','--no-sandbox'])
 a=b.new_page(viewport={'width':1080,'height':900});a.goto(url.as_uri());a.wait_for_timeout(100)
 a.add_script_tag(content=render+controls);a.evaluate('document.fonts.ready')
 def frame(s,t,f):return base64.b64decode(a.evaluate('([s,t,f])=>motion(s,t,f)',[s,t,f]))
 if 'preview' in sys.argv:
  for i,(s,t) in enumerate([(1,.5),(2,.5),(3,0),(3,.42),(3,.63),(3,1),(4,0),(4,1)]):
   Path('../work/f%d.jpg'%i).write_bytes(frame(s,t,i/7))
 else:
  counts=[48,60,168,84]
  cmd=['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','24','-c:v','mjpeg','-i','pipe:0','-an','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-profile:v','high','-level','4.0','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-preset','fast','-threads','4','-crf','16','-movflags','+faststart','../Wanfo_A04_R02.mp4']
  v=subprocess.Popen(cmd,stdin=subprocess.PIPE)
  for s,n in enumerate(counts,1):
   for i in range(n):v.stdin.write(frame(s,i/(n-1),(sum(counts[:s-1])+i+1)/sum(counts)))
   print('scene',s,flush=True)
  v.stdin.close();assert v.wait()==0
 b.close()
