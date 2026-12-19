<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>万佛殿 · 南东头拆看 | A02</title>
<style>
:root{--paper:#f8f5ef;--ink:#272e2c;--soft:#686960;--edge:#d9d6cc;--teal:#095f5a;--red:#9c442f}*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font:15px/1.55 system-ui,"PingFang SC","Microsoft YaHei",sans-serif}
header{height:86px;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:0 4.8%;border-bottom:1px solid var(--edge)}h1,h2{font-family:"Songti SC","Noto Serif CJK SC",serif;font-weight:700;letter-spacing:.025em;margin:0}h1{font-size:26px}h1 i{font:700 11px system-ui;background:var(--red);color:white;padding:6px;margin-left:8px;vertical-align:middle}h2{font-size:23px}small,.fine{font-size:13px;color:var(--soft)}main{max-width:1640px;margin:auto;display:grid;grid-template-columns:minmax(0,1fr) 390px}
#view{position:relative;height:calc(100svh - 87px);min-height:600px;overflow:hidden;background:radial-gradient(ellipse at 45% 42%,#fffef9,#f1eee5 90%)}canvas{display:block;width:100%;height:100%;touch-action:none;cursor:grab}canvas:active{cursor:grabbing}#info{position:absolute;bottom:18px;left:0;width:100%;text-align:center;font-size:12px;pointer-events:none;color:#595f57}
nav{position:absolute;top:16px;left:15px;display:flex;gap:5px}#zoom{position:absolute;right:14px;bottom:46px;display:grid;gap:4px}
button,select{color:var(--ink);font:inherit;background:#fffdf9ed;border:1px solid var(--edge);border-radius:5px;cursor:pointer;padding:7px 13px;min-height:37px}
button:disabled{opacity:.45;cursor:default}button:hover,select:hover{border-color:var(--teal)}button:active{opacity:.76}button:focus-visible,input:focus-visible,select:focus-visible{outline:2px solid #b05e47}
#zoom button{font:22px system-ui;width:43px;padding:4px}
aside{border-left:1px solid var(--edge);padding:20px 28px 13px}
.group{margin-bottom:18px;padding-bottom:18px;border-bottom:1px solid var(--edge)}.row{display:flex;align-items:center;justify-content:space-between;gap:7px}
.row button{flex:1;padding:8px 4px}.row+.row{margin-top:9px}
.accent,.on,button.on:hover{background:var(--teal);color:white;border-color:var(--teal)}
#number,#gap{font:600 16px ui-monospace,monospace;color:var(--teal)}
span.key{display:inline-block;width:10px;height:10px;background:var(--teal);margin-right:7px}
p{margin:8px 0}input{width:100%;margin:9px 0 10px;accent-color:var(--teal);height:20px}
label{font-weight:600}select{width:100%;margin:12px 0 6px;min-width:0}#limit{min-height:46px;margin-bottom:12px}#tag{font-size:13px;font-weight:600;color:var(--teal)}
#warn{color:#853d2c;background:#f0e7dc;padding:11px 14px;border-left:2px solid var(--red);font-size:13px}
@media(max-width:850px){header{height:66px;padding:0 17px}h1{font-size:21px}header small{font-size:12px}main{display:block}#view{height:54svh;min-height:386px;max-height:670px;border-bottom:1px solid var(--edge)}aside{border:none;padding:15px 17px 23px}.group{margin-bottom:14px;padding-bottom:13px}.row+.row{margin-top:6px}nav{left:10px;top:10px}button{font-size:14px;padding:7px 10px}#zoom{right:10px;bottom:15px}#info{bottom:11px;font-size:11px}#zoom button{width:33px;min-height:31px;font-size:17px}.group input{margin:7px 0}#limit{min-height:0}}
@media(max-width:470px){h1{font-size:19px}header small{max-width:100px;text-align:right;font-size:11px}#info{left:10px;text-align:left}.fine{font-size:12px}}

[hidden]{display:none!important}
.modes{display:flex;gap:7px}.modes button{font-weight:600}
#compare{max-width:1100px;margin:auto;padding:20px 26px 44px}
#compare h2{font-size:23px;margin:0 0 12px}#wipe{position:relative;width:100%;aspect-ratio:1357/780;touch-action:pan-y;cursor:ew-resize;overflow:hidden;--pct:50%}
#wipe img{display:block;width:100%;height:100%;position:absolute;inset:0;user-select:none;pointer-events:none}
#wipe.focus img{width:250%;height:250%;left:-35%;top:-80%}#realClip{position:absolute;inset:0;clip-path:inset(0 calc(100% - var(--pct)) 0 0)}
#split{position:absolute;left:var(--pct);top:0;bottom:0;border-left:2px solid white;box-shadow:0 0 5px #20191270;pointer-events:none}
#split:after{content:'↔';position:absolute;top:50%;left:-1px;transform:translate(-50%,-50%);color:var(--teal);line-height:34px;text-align:center;width:34px;font-size:21px;background:white;border:1px solid var(--edge);border-radius:50%}
#compare .row{gap:7px}#compare .row:first-of-type{margin-top:7px}#ratio{font-size:14px}#wipe{margin-bottom:8px}#slide{width:49%}#compare .row button{flex:1;font-size:14px}#compare p{line-height:1.75;margin-top:11px}#compare strong{color:var(--teal)}
#compare .notes{display:grid;grid-template-columns:1fr 1fr;gap:0 22px}#compare .notes p{border-top:1px solid var(--edge);padding-top:9px}
#mode{font-size:12px;color:var(--red)}
@media(max-width:530px){header{gap:4px;padding:0 10px}.modes{gap:5px}.modes button{padding:5px 7px;font-size:13px}h1{font-size:17px;letter-spacing:0}h1 i{padding:4px;margin-left:4px}#compare{padding:16px 12px}#compare h2{font-size:19px}#compare .notes{display:block}nav{left:8px;gap:4px}nav button{padding:5px 8px;min-height:33px}#info{font-size:10.5px}#compare .row button{font-size:13px}}
@media(max-width:360px){h1{font-size:15px}.modes button{padding:5px;font-size:12px}header{padding:0 7px}#ratio{font-size:12px}#picSwap,#half{padding:5px!important}nav button{padding:4px 6px}}
</style></head>
<body>
<header><h1>万佛殿 · 南东头<i id="ver">A02</i></h1><div class="modes"><button id="swap">切到 A01</button><button class="on" id="photo">实拍对照</button></div></header>
<section id="compare" hidden>
<div class="row" style="margin-bottom:12px"><h2 style="margin:0">双下昂与耍头</h2><button id="closeView" style="flex:none;padding:6px 12px">放大凹口</button></div>
<div id="wipe"><img id="oldpic" hidden src="data:image/png;base64,__OLDPIC__" alt="同一机位的 A01 模型"><img id="newpic" src="data:image/png;base64,__MATCH__" alt="A02 的第七机位"><div id="realClip"><img id="real" src="data:image/png;base64,__PHOTO__" alt="测绘报告图 2-27 的局部"></div><div id="split"></div></div>
<div class="row"><button id="left">全实拍</button><input type="range" id="slide" min="0" max="100" value="50" aria-label="画面中实拍占比"><button id="right">全模型</button></div>
<div class="row"><strong id="ratio">实拍 50%  ·  A02 50%</strong><button id="picSwap" style="flex:none;padding:6px 10px">换 A01</button><button id="half" style="flex:none;padding:6px 10px">各半</button></div>
<div class="notes"><p><strong>先看头昂上缘的凹转</strong><br>点“放大凹口”和“全模型”，再切换 A01 和 A02。看下方斜木与上方斜木之间的空隙如何变化。A02 依左右扫描试拟凹转形状，实物这里如何分件仍待核对。</p><p><strong>再看三个端头</strong><br>从下至上看头昂、二昂、耍头。它们的端点未用于相机拟合。A02 投影与手工读点约差 20、16、12 像素，无法直接换算成现场尺寸。</p></div>
<p class="fine">实拍取自刘畅、廖慧农、李树盛《山西平遥镇国寺万佛殿与天王殿精细测绘报告》图 2-27。图中柱位未确认。此处只比较形态，共用近似机位与等比裁幅，无局部拉伸。原图蓝色字母为报告标注。</p></section>
<main id="model"><div id="view">
<canvas id="wood" aria-label="三维试装模型，拖动旋转，点击选择构件"></canvas>
<nav><button data-v="0,0">正面</button><button data-v="90,0">侧面</button><button data-v="148,18">内侧</button><button data-v="48,56">俯看</button><button id="reset">复位</button></nav>
<div id="zoom"><button id="inc" aria-label="放大">＋</button><button id="dec" aria-label="缩小">−</button></div>
<div id="info">拖动旋转　·　滚轮或双指缩放　·　点选木件查看依据</div></div>
<aside>
<section class="group">
<div class="row"><label>局部对照</label><span id="mode">上方可切换版本</span></div>
<div class="row"><button id="lip">第二跳斗口</button><button id="pair">两昂端头</button><button id="seat">令栱槽口</button></div></section>
<section class="group">
<div class="row"><label for="count">装到第几件</label><output id="number">70 / 70</output></div>
<input type="range" min="1" max="70" id="count" value="70">
<div class="row"><button id="prev">退一件</button><button id="next">加一件</button><button id="full">全组</button></div>
<div class="row" style="margin-top:18px"><label for="lift">拉开构件</label><output id="gap">0%</output></div>
<input type="range" id="lift" min="0" max="100" value="0">
<div class="row"><button id="root">柱顶六件</button><button id="ang">双下昂</button><button id="end">耍头后段</button></div></section>
<section class="group">
<div class="row"><label for="pick"><span class="key"></span>查看构件</label><span id="tag">选中后显示青色</span></div>
<select id="pick" aria-label="按安装顺序选择木件"></select>
<p id="limit"></p><p class="fine" id="src"></p><p class="fine" id="base"></p>
<div class="row" style="margin-top:13px"><button class="accent" id="single">单独查看</button><button id="clear">取消选择</button></div>
</section>
<div id="warn"></div>
<p class="fine">网格取自 Blender 文件，配色用于分辨构件。拉开距离仅为展示，顺序只代表一种几何可行的放入方式。</p>
</aside></main>
<script>
'use strict'
let data=__DATA__,old=__OLD__,current=true,local=null;const el=id=>document.getElementById(id),can=el('wood'),ctx=can.getContext('2d'),sel=el('pick'),n=data.length;
const palette={post:[189,136,91],dark:[136,80,52],pin:[226,159,53],block:[178,105,61],gong:[190,114,72],hua:[171,90,52],beam:[169,114,77],ang:[176,77,47],purlin:[181,103,58],raf:[196,124,78]};
let yaw=56,pitch=-13,zoom=1,selected=-1,solo=false,N=n,lift=0,req=false,ids,zs,W,H,buf;
sel.add(new Option('选择构件或直接点选模型','-1'));
for(const list of [data,old])for(let i=0;i<n;i++){
 let d=list[i];if(list===data)sel.add(new Option(String(i+1).padStart(2,'0')+'   '+d.id+' · '+d.name,i));
 d.vv=d.v.map(v=>[0,0,0]);d.rgb=palette[d.paint]||[163,98,60];
 d.norm=d.f.map(([a,b,c])=>{
  let x=d.v[a],u=d.v[b].map((v,j)=>v-x[j]),v=d.v[c].map((w,j)=>w-x[j]);
  let nx=u[1]*v[2]-u[2]*v[1],ny=u[2]*v[0]-u[0]*v[2],nz=u[0]*v[1]-u[1]*v[0],l=Math.hypot(nx,ny,nz);
  return[nx/l,ny/l,nz/l]
 })
}
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x));
function redraw(){if(!req){req=true;requestAnimationFrame(()=>{req=false;draw()})}}
function draw(){
 let r=can.getBoundingClientRect(),q=Math.min(window.devicePixelRatio||1,1650/Math.max(r.width,r.height),2);
 let w=Math.round(r.width*q),h=Math.round(r.height*q);if(!w||!h)return;
 if(w!=W||h!=H){W=can.width=w;H=can.height=h;buf=ctx.createImageData(w,h);ids=new Int16Array(w*h);zs=new Float32Array(w*h)}
 let pix=buf.data;pix.fill(0);ids.fill(-1);zs.fill(-1e8);
 let x0=1e8,y0=1e8,x1=-1e8,y1=-1e8,D=Math.PI/180,c=Math.cos(yaw*D),s=Math.sin(yaw*D),a=Math.cos(pitch*D),b=Math.sin(pitch*D);
 let visible=[];
 for(let i=0;i<N;i++){
  if(solo&&i!==selected||local&&!local.includes(data[i].id))continue;
  visible.push(i);
  let d=data[i],delta=lift/100*(N<=8?i*30:i*4.8+(d.tier-1)*9);
  for(let j=0;j<d.v.length;j++){
    let [x,y,z]=d.v[j],t=d.vv[j];z+=delta;let f=x*s-y*c;
    t[0]=x*c+y*s;t[1]=f*b-z*a;t[2]=f*a+z*b;
    x0=Math.min(x0,t[0]);x1=Math.max(x1,t[0]);y0=Math.min(y0,t[1]);y1=Math.max(y1,t[1])
  }
 }
 let k=zoom*Math.min(w*.9/(x1-x0),(h-84*q)*.93/(y1-y0)),cx=(x1+x0)/2,cy=(y1+y0)/2;
 for(let i of visible){
  let d=data[i],col=selected===i?[34,151,143]:d.rgb;
  for(let p of d.vv){p[0]=(p[0]-cx)*k+w/2;p[1]=(p[1]-cy)*k+h/2+8*q}
  for(let j=0;j<d.f.length;j++){
   let nn=d.norm[j],nf=nn[0]*s-nn[1]*c,nz=nf*a+nn[2]*b;
   if(nz<.00000001)continue;
   let [i0,i1,i2]=d.f[j],p=d.vv[i0],u=d.vv[i1],v=d.vv[i2],
     ux=u[0]-p[0],uy=u[1]-p[1],vx=v[0]-p[0],vy=v[1]-p[1],den=ux*vy-vx*uy;
   if(Math.abs(den)<1e-8)continue;
   let xL=Math.max(0,Math.ceil(Math.min(p[0],u[0],v[0]))),xH=Math.min(w-1,Math.floor(Math.max(p[0],u[0],v[0]))),
    yL=Math.max(0,Math.ceil(Math.min(p[1],u[1],v[1]))),yH=Math.min(h-1,Math.floor(Math.max(p[1],u[1],v[1])));
   let nx=nn[0]*c+nn[1]*s,ny=-nf*b+nn[2]*a;
   let L=.65+.55*Math.max(0,-nx*.58+ny*.72+nz*.48)+.14*Math.max(0,nx*.9+nz*.32)+.085*nn[2];
   let red=col[0]*L,gr=col[1]*L,bl=col[2]*L;
   let ai=vy/den,bi=-uy/den,uz=u[2]-p[2],vz=v[2]-p[2];
   for(let y=yL;y<=yH;y++){
    let A=(xL-p[0])*ai-vx*(y-p[1])/den,B=(xL-p[0])*bi+ux*(y-p[1])/den;
    for(let x=xL,t=y*w+x;x<=xH;x++,t++,A+=ai,B+=bi){
     if(A<-.000001||B<-.000001||A+B>1.000001)continue;
     let z=p[2]+A*uz+B*vz;
     if(z<=zs[t])continue;
     let h=t*4;zs[t]=z;ids[t]=i;pix[h]=red;pix[h+1]=gr;pix[h+2]=bl;pix[h+3]=255
    }
   }
  }
 }
 const shift=Math.round(3*q),th=2.8/k;
 for(let y=shift;y<h-shift;y++)for(let x=shift,t=y*w+x;x<w-shift;x++,t++){
   let i=ids[t];if(i<0)continue;
   let f=(ids[t-1]!==i||ids[t-w]!==i||zs[t]-zs[t-1]>th||zs[t]-zs[t-w]>th)?.58:1;
   let z=zs[t]+th*1.9;
   f-=.061*((zs[t+shift]>z)+(zs[t-shift]>z)+(zs[t+w*shift]>z)+(zs[t-w*shift]>z));
   if(f<1){let j=t*4;pix[j]*=f;pix[j+1]*=f;pix[j+2]*=f}
 }
 ctx.putImageData(buf,0,0)
}
function sync(){
 el('ver').textContent=current?'A02':'A01';
 el('swap').textContent=current?'切到 A01':'切到 A02';
 el('warn').textContent=current?'A02 · 第三、四跳按右侧 703 毫米试作，比左侧表值长 3 毫米。第二跳外缘差 53.55 毫米。C 点与隐蔽榫卯待核。':'A01 · 第三、四跳合计 719.1 毫米。第二跳外缘差 45.9 毫米。方销和耍头分件为试拟。';
 for(let i=0;i<n;i++)sel.options[i+1].text=String(i+1).padStart(2,'0')+'   '+data[i].id+' · '+data[i].name;
 el('mode').textContent=local?'筛选显示 · 全组恢复':'上方可切换版本';
 el('number').style.visibility=local?'hidden':'visible';
 el('count').disabled=!!local;
 el('count').value=N;el('number').value=N+' / '+n;el('lift').value=lift;el('gap').value=lift+'%';
 sel.value=selected;let d=data[selected];
 el('limit').textContent=d?d.note:'可以从柱顶六件开始，拖动滑块逐步加回铺作。点选构件后可单独翻看槽口。';
 el('base').textContent=d?'指定下承件　'+(d.parents.join('、')||'柱身截段'):'';
 el('src').textContent=d?'依据　'+d.ref:'依据　镇国寺精细测绘报告，图 2-27、表 2-35 等';
 el('single').textContent=solo?'放回组内':'单独查看';el('single').disabled=!d;el('clear').disabled=!d;el('next').disabled=!!local||N===n;el('prev').disabled=!!local||N===1;
 el('tag').textContent=d?'选中 '+d.id:'选中后显示青色';
 redraw()
}
function setView(y,p){yaw=y;pitch=p;zoom=1;redraw()}
function setCount(k){local=null;N=clamp(k,1,n);solo=false;selected=N-1;zoom=1;sync()}
function pick(i){selected=i;N=Math.max(i+1,N);if(i<0)solo=false;sync()}
function preset(k,u,v,nn=70,l=0){local=null;solo=false;N=nn;lift=l;setView(u,v);pick(k?data.findIndex(d=>d.id===k):-1)}
function magnify(f){zoom=clamp(zoom*f,.4,4.5);redraw()}
el('full').onclick=()=>preset('',56,-13);
el('reset').onclick=el('full').onclick;
el('root').onclick=()=>preset('P03',36,28,6,82);
el('ang').onclick=()=>preset('A02',87,6,46);
el('end').onclick=()=>preset('Y02',92,12,53,10);
el('prev').onclick=()=>setCount(N-1);el('next').onclick=()=>setCount(N+1);
el('count').oninput=e=>setCount(+e.target.value);
el('lift').oninput=e=>{lift=+e.target.value;solo=false;sync()};
el('single').onclick=()=>{if(selected<0)return;solo=!solo;zoom=1;sync()};
el('clear').onclick=()=>{zoom=1;pick(-1)};sel.onchange=e=>{let i=+e.target.value;if(i>=0&&local&&!local.includes(data[i].id))local=null;zoom=1;pick(i)};
el('inc').onclick=()=>magnify(1.2);el('dec').onclick=()=>magnify(1/1.2);
document.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>setView(...b.dataset.v.split(',').map(Number)));
el('swap').onclick=()=>{[data,old]=[old,data];current=!current;sync()};
function detail(keys,k,v,u){local=keys.split(' ');N=n;lift=0;solo=false;setView(v,u);pick(data.findIndex(d=>d.id===k))}
el('lip').onclick=()=>detail('D20S G02S H02','D20S',66,20);
el('pair').onclick=()=>detail('G02S A01 A02 D30S M02S D50S Y01 L01','A02',90,0);
el('seat').onclick=()=>detail('A02 D50S Y01 L01 D51','Y01',51,27);

el('photo').onclick=()=>{
 let show=el('compare').hidden;el('compare').hidden=!show;el('model').hidden=show;el('swap').hidden=show;
 if(show)setPhoto(current);else el('ver').textContent=current?'A02':'A01';
 el('photo').textContent=show?'返回模型':'实拍对照';window.scrollTo(0,0);redraw()
};
let latest=true;
function setPhoto(on){
 latest=on;el('oldpic').hidden=on;el('newpic').hidden=!on;el('ver').textContent=on?'A02':'A01';
 el('picSwap').textContent=on?'换 A01':'换 A02';moveSlide(+el('slide').value)
}
el('closeView').onclick=()=>{
 let focused=el('wipe').classList.toggle('focus');el('closeView').textContent=focused?'恢复全图':'放大凹口';
 el('closeView').classList.toggle('on',focused);el('closeView').setAttribute('aria-pressed',String(focused))
};
el('picSwap').onclick=()=>setPhoto(!latest);
function moveSlide(n){n=clamp(Math.round(n),0,100);el('slide').value=n;el('wipe').style.setProperty('--pct',n+'%');el('ratio').textContent=n==100?'实拍':n==0?(latest?'A02':'A01')+' 模型':'实拍 '+n+'%  ·  '+(latest?'A02':'A01')+' '+(100-n)+'%';el('split').hidden=n==0||n==100}
el('slide').oninput=e=>moveSlide(+e.target.value);el('left').onclick=()=>moveSlide(100);el('right').onclick=()=>moveSlide(0);el('half').onclick=()=>moveSlide(50);
function drag(e){let r=el('wipe').getBoundingClientRect();moveSlide((e.clientX-r.x)*100/r.width)}
el('wipe').onpointerdown=e=>{el('wipe').setPointerCapture(e.pointerId);drag(e)};
el('wipe').onpointermove=e=>{if(el('wipe').hasPointerCapture(e.pointerId))drag(e)};
let points=new Map(),travel=0;
const len=()=>{let [p,q]=points.values();return Math.hypot(p[0]-q[0],p[1]-q[1])};
can.onpointerdown=e=>{can.setPointerCapture(e.pointerId);points.set(e.pointerId,[e.clientX,e.clientY]);travel=points.size>1?99:0};
can.onpointermove=e=>{
 if(!points.has(e.pointerId))return;
 let [x,y]=points.get(e.pointerId),d=points.size==2?len():0;
 points.set(e.pointerId,[e.clientX,e.clientY]);
 let dx=e.clientX-x,dy=e.clientY-y;travel+=Math.hypot(dx,dy);
 if(points.size==2&&d>2)magnify(len()/d);
 else if(points.size==1){yaw-=dx*.46;pitch=clamp(pitch+dy*.4,-88,88);redraw()}
};
can.onpointerup=e=>{points.delete(e.pointerId);if(travel<5&&!points.size&&ids){
 let r=can.getBoundingClientRect(),x=Math.floor((e.clientX-r.x)/r.width*W),y=Math.floor((e.clientY-r.y)/r.height*H);
 if(x>=0&&y>=0&&x<W&&y<H)pick(ids[y*W+x])
}};
can.onpointercancel=e=>{points.delete(e.pointerId);travel=99};
can.addEventListener('wheel',e=>{e.preventDefault();magnify(Math.exp(-.0013*e.deltaY))},{passive:false});
new ResizeObserver(redraw).observe(can);sync();
</script></body></html>
