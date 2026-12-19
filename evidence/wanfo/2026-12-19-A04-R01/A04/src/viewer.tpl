<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>万佛殿 · 明间两榀 | A04</title>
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
nav{left:0;right:0;justify-content:center}nav button{font-size:14px;padding:6px 12px}.group{margin-bottom:14px;padding-bottom:13px}#count,#lift{margin:7px 0}#info{font-size:12px}#base button{font-size:13px;min-height:29px;padding:3px 7px;margin:3px;color:var(--teal)}
#legend{position:absolute;top:64px;left:16px;right:16px;text-align:center;pointer-events:none;color:#736450;font-size:12px} #loc{display:flex;gap:6px;margin-bottom:10px}#loc button{flex:1;font-size:14px;padding:6px 3px}#base{line-height:1.9}#limit{min-height:0}.fine{line-height:1.6}
@media(max-width:850px){#view{height:48svh;min-height:322px}#legend{top:55px}#info{font-size:11px;left:0;text-align:center}nav{gap:4px}nav button{font-size:13px;padding:4px 9px}#zoom{bottom:38px}#loc{margin-bottom:6px}aside{padding:12px 15px}#loc button{font-size:13px}#zoom button{background:#fffdf9c0}header{height:59px}}
@media(max-width:365px){nav button{padding:4px 6px;font-size:12px}#info{font-size:10px}h1{font-size:16px}header{padding:0 10px}#loc button{font-size:12px}#legend{font-size:11px}}
#quick{display:block;margin-bottom:12px}#picked{font-weight:600;color:var(--teal)}#inc,#dec{border-radius:50%}
@media(max-width:850px){header small{white-space:nowrap;font-size:10px}#view{height:46svh;position:sticky;top:0;z-index:3}#quick .row button{padding:4px}#quick.active{margin-bottom:8px}select{font-size:16px}#zoom{right:8px;bottom:34px}#picked{font-size:13px}#view{max-height:465px}#pick{margin:6px 0 3px}}
@media(max-width:850px) and (max-height:560px){#view{position:relative}}
#landmarks{margin:4px 0 16px}#landmarks button{padding:5px 2px;color:#055f5c;font-size:14px;min-height:34px}
#base{overflow-wrap:anywhere}#base button{font-size:12px}#pick{max-width:100%}#quick .row{margin-bottom:4px}
@media(max-width:365px){nav button{padding:4px 5px}}
</style></head>
<body>
<header><h1>万佛殿 · 明间两榀<i>A04</i></h1><small>山西平遥 · 镇国寺<br>前后补间 · 719 件</small></header>
<main><div id="view">
<canvas id="wood" aria-label="三维试装模型，拖动旋转，点击选择构件"></canvas>
<nav><button data-mode="0">全貌</button><button data-mode="5">去椽</button><button data-mode="1">南檐</button><button data-mode="3">补间</button><button data-mode="4">西缝</button><button data-mode="2">北檐</button></nav>
<div id="legend"></div>
<div id="zoom"><button id="inc" aria-label="放大">＋</button><button id="dec" aria-label="缩小">−</button></div>
<div id="info">拖动旋转　·　双指或滚轮缩放　·　点木件看交接</div></div>
<aside>
<div id="loc"><button id="sec">纵向剖开</button><button id="side">侧视</button><button id="iso">斜看</button><button id="reset">复位</button></div>
<div class="selectbar" id="quick"><span id="picked"></span><div class="row" style="margin-top:5px"><button class="accent" id="single">单件</button><button id="link">看交接</button><button id="clear">取消选择</button></div></div>
<div class="row" id="landmarks"><button data-focus="I_P">斗子蜀柱</button><button data-focus="I_H2">二跳华栱</button><button data-focus="X_MQ">脊槫</button></div>
<section class="group">
<div class="row"><label for="count">装配顺序</label><output id="number">719 / 719</output></div>
<input type="range" min="1" max="719" id="count" value="719">
<div class="row"><button id="prev">退一件</button><button id="next">加一件</button><button id="full">补全本组</button></div>
<div class="row" style="margin-top:12px"><label for="lift">拉开构件</label><output id="gap">0%</output></div>
<input type="range" id="lift" min="0" max="100" value="0">
</section><section class="group">
<div class="row"><label for="pick"><span class="key"></span>查看构件</label><span id="tag">选中后显示青色</span></div>
<select id="pick" aria-label="按安装顺序选择木件"></select>
<p id="limit"></p><p class="fine" id="src"></p><p class="fine" id="base"></p>

</section>
<div id="warn">设计试装 · 明间取 4.437 米，比测绘表中均值小 44.3 毫米。西缝沿用东缝的整体轴线。补间蜀柱尺寸、枋栱合材及隐藏槽口仍待核对。</div>
<p class="fine">模型来自 Blender 回读。剖面从明间中线向东偏约 0.8 毫米，“西缝”按西缝轴线剖开。局部视图裁去远端。拉开距离仅供看清构件。</p>
</aside></main>
<script>
'use strict'
const data=__DATA__, el=id=>document.getElementById(id),can=el('wood'),ctx=can.getContext('2d'),sel=el('pick'),n=data.length;
const palette={post:[189,136,91],dark:[136,80,52],pin:[226,159,53],block:[178,105,61],gong:[190,114,72],hua:[171,90,52],beam:[169,114,77],ang:[176,77,47],purlin:[181,103,58],raf:[196,124,78]};
let yaw=58,pitch=14,zoom=1,selected=-1,solo=false,N=n,lift=0,req=false,ids,zs,W,H,buf;

let mode=0,cut=false,links=false,group=[],at={},active=[];
let poses=[[38,22],[14,-10],[166,-9],[36,-12],[70,10],[37,25]];
const byID=Object.fromEntries(data.map((d,i)=>[d.id,i]));
for(let d of data)d.rgb=palette[d.paint]||(d.paint==='ochre'?[203,159,103]:[163,98,60]);
function prepare(g){
 if(!g)return null;
 if(g.norm)return g;
 g.v=g[0];g.f=g[1];g.cap=new Set(g[2]);g.vv=g.v.map(v=>[0,0,0]);
 g.norm=g.f.map(([a,b,c])=>{
  let x=g.v[a],u=g.v[b].map((v,j)=>v-x[j]),v=g.v[c].map((w,j)=>w-x[j]);
  let nx=u[1]*v[2]-u[2]*v[1],ny=u[2]*v[0]-u[0]*v[2],nz=u[0]*v[1]-u[1]*v[0],l=Math.hypot(nx,ny,nz)||1;
  return[nx/l,ny/l,nz/l]
 });
 return g;
}
function net(d){
 let i=mode===5?0:mode;if(mode===5&&d.tier>=15)return null;
 let g=d.geo;if(g[i]===null)return null;
 if(cut&&((i+5) in g))return g[i+5];
 if(cut&&(5 in g)&&!(i in g))return g[5];
 return g[i]||g[0]
}
function regroup(){
 active=data.map(net);group=data.map((d,i)=>i).filter(i=>active[i]);at=Object.fromEntries(group.map((i,j)=>[i,j]));
 sel.length=0;sel.add(new Option('点选模型，或在这里选择木件','-1'));
 for(let i of group){let d=data[i];sel.add(new Option(String(i+1).padStart(3,'0')+'   '+d.id+' · '+d.name,i))}
 N=group.length;el('count').max=N;
}
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x));
function redraw(){if(!req){req=true;requestAnimationFrame(()=>{req=false;draw()})}}
function draw(){
 let r=can.getBoundingClientRect(),q=Math.min(window.devicePixelRatio||1,1650/Math.max(r.width,r.height),2);
 let w=Math.round(r.width*q),h=Math.round(r.height*q);if(!w||!h)return;
 if(w!=W||h!=H){W=can.width=w;H=can.height=h;buf=ctx.createImageData(w,h);ids=new Int16Array(w*h);zs=new Float32Array(w*h)}
 let pix=buf.data;pix.fill(0);ids.fill(-1);zs.fill(-1e8);
 let x0=1e8,y0=1e8,x1=-1e8,y1=-1e8,D=Math.PI/180,c=Math.cos(yaw*D),s=Math.sin(yaw*D),a=Math.cos(pitch*D),b=Math.sin(pitch*D);
 let visible=[],geometries={};
 for(let m=0;m<N;m++){
  let i=group[m],selD=data[selected],base=data[i];
  if(solo&&i!==selected)continue;
  if(links&&i!==selected&&!selD.lower.includes(base.id)&&!selD.upper.includes(base.id))continue;
  visible.push(i);
  let d=geometries[i]=prepare(solo?base.geo[0]:active[i]),delta=solo?0:lift/100*(N<=10?m*30:m*Math.min(22,850/N));
  for(let j=0;j<d.v.length;j++){
    let [x,y,z]=d.v[j],t=d.vv[j];z+=delta;let f=x*s-y*c;
    t[0]=x*c+y*s;t[1]=f*b-z*a;t[2]=f*a+z*b;
    x0=Math.min(x0,t[0]);x1=Math.max(x1,t[0]);y0=Math.min(y0,t[1]);y1=Math.max(y1,t[1])
  }
 }
 let k=zoom*Math.min(w*.9/(x1-x0),(h-115*q)*.93/(y1-y0)),cx=(x1+x0)/2,cy=(y1+y0)/2;
 for(let i of visible){
  let d=geometries[i],col=selected===i?[14,155,144]:links?(data[selected].lower.includes(data[i].id)?[204,140,62]:[111,121,146]):data[i].rgb;
  for(let p of d.vv){p[0]=(p[0]-cx)*k+w/2;p[1]=(p[1]-cy)*k+h/2+17*q}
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
   let color=d.cap.has(j)&&selected!==i&&!links?(mode===3&&data[i].id.startsWith('X_')?[197,132,88]:[245,180,95]):col;
   let red=color[0]*L,gr=color[1]*L,bl=color[2]*L;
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
 let d=data[selected];sel.value=selected;
 el('count').value=N;el('number').value=N+' / '+group.length;el('lift').value=lift;el('gap').value=lift+'%';
 document.querySelectorAll('[data-mode]').forEach(btn=>btn.classList.toggle('on',mode===+btn.dataset.mode));
 el('sec').classList.toggle('on',cut&&!solo);el('sec').textContent=cut&&!solo?'合上剖面':'纵向剖开';
 el('legend').textContent=solo?'单件全形　·　'+d.id+'　'+d.name:links?'青色为所选件　·　赭黄在下　·　灰蓝在上':cut?'浅金为剖切面　·　拖动可转向背面':mode===1?'南檐　·　两朵柱头与一朵补间':mode===2?'北檐　·　由殿外向南看':mode===3?'南补间　·　两侧长材按范围截取':mode===4?'明间西缝　·　隐藏两坡椽子':mode===5?'七道槫横跨两榀　·　椽子已隐藏':'明间 4.437 米　·　进深 10.71 米';
 el('limit').textContent=d?d.note:'选“南檐”看中间这朵补间，再选“补间”和“纵向剖开”，看头跳如何收短、二跳如何伸向殿内。';
 el('src').textContent=d?'依据　'+d.ref:'依据　《镇国寺万佛殿与天王殿精细测绘报告》图纸 10 至 13、19';
 el('base').replaceChildren();
 if(d)for(let [name,list]of [['下方',d.lower],['上方',d.upper]]){
  if(!list.length)continue;
  let item=document.createElement('div');item.append(name+'　');
  for(let key of list){let a=document.createElement('button');a.textContent=key;a.title=data[byID[key]].name;
  a.onclick=()=>{let i=byID[key];if(!(i in at)){mode=0;cut=false;regroup()}solo=false;links=false;zoom=1;pick(i)};item.append(a)}
  el('base').append(item)
 }
 el('single').textContent=solo?'放回':'单件';el('link').textContent=links?'看全组':'看交接';
 el('link').disabled=el('single').disabled=el('clear').disabled=!d;
 el('next').disabled=N===group.length;el('prev').disabled=N===1;
 el('quick').classList.toggle('active',!!d);
 el('picked').textContent=d?d.id+' · '+d.name:'点选木件后，可查看上下交接';
 el('tag').textContent=d?'选中 '+d.id:'选中后显示青色';
 redraw();
}
function setView(y,p){yaw=y;pitch=p;zoom=1;redraw()}
function setCount(k){N=clamp(k,1,group.length);solo=links=false;selected=group[N-1];zoom=1;sync()}
function pick(i){selected=i;if(i>=0)N=Math.max(at[i]+1,N);else links=solo=false;sync()}
function preset(q,split=false){
 mode=q;cut=split;solo=links=false;lift=0;regroup();setView(...(cut?[90,0]:poses[mode]));pick(-1)
}
function magnify(f){zoom=clamp(zoom*f,.4,6);redraw()}
el('full').onclick=()=>{N=group.length;links=solo=false;lift=0;zoom=1;pick(-1)};
el('reset').onclick=()=>preset(5);
el('side').onclick=()=>setView(90,0);el('iso').onclick=()=>setView(...poses[mode]);
el('sec').onclick=()=>preset(mode,solo?true:!cut);
document.querySelectorAll('[data-mode]').forEach(b=>b.onclick=()=>preset(+b.dataset.mode));
el('prev').onclick=()=>setCount(N-1);el('next').onclick=()=>setCount(N+1);
el('count').oninput=e=>setCount(+e.target.value);
el('lift').oninput=e=>{lift=+e.target.value;solo=false;sync()};
function focusModel(){if(innerWidth<=850&&window.scrollY>60)window.scrollTo({top:53,behavior:'instant'})}
el('single').onclick=()=>{if(selected<0)return;links=false;solo=!solo;zoom=1;sync();focusModel()};
el('link').onclick=()=>{if(selected<0)return;solo=false;links=!links;zoom=1;if(links){N=group.length;lift=0}sync();focusModel()};
el('clear').onclick=()=>{zoom=1;pick(-1)};
sel.onchange=e=>{zoom=1;pick(+e.target.value);focusModel()};
el('inc').onclick=()=>magnify(1.2);el('dec').onclick=()=>magnify(1/1.2);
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
document.querySelectorAll('[data-focus]').forEach(e=>e.onclick=()=>{
 let id=e.dataset.focus;preset(id==='X_MQ'?5:3);if(id==='I_H2')setView(71,-12);pick(byID[id]);focusModel()
});
new ResizeObserver(redraw).observe(can);preset(5);
</script></body></html>
