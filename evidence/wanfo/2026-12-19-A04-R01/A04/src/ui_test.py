import os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(headless=True,executable_path=os.getenv('CHROME'),args=['--disable-dev-shm-usage','--no-sandbox'])
 tests=[]
 for w,h in [(390,844),(1280,840),(320,680)]:
  a=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1 if w>400 else 2,has_touch=w<400)
  err=[]
  a.on('pageerror',lambda e:err.append(str(e)))
  a.goto(Path('../Wanfo_A04_View.html').resolve().as_uri());a.wait_for_timeout(280)
  def click(q):a.locator(q).first.click(timeout=14000)
  def shot(n):
   if os.getenv('PREVIEW'):a.screenshot(path=f'/tmp/wanfo{w}_{n}.png')
  def test():
   a.evaluate('''()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(1))))''')
   assert not err,err
   data=a.evaluate('''()=>[document.documentElement.scrollWidth,group.length,N,ids.reduce((x,i)=>x+(i>-1),0),sel.options.length-1]''')
   assert data[0]==w and data[1]==data[-1] and data[3]>160,data
   return data
  t=test();assert t[1]==503;shot('open')
  for q in (1,2,4,5,3,0):
   click(f'[data-mode="{q}"]')
   j=test()
   if q in (1,2):
    assert a.evaluate("group.map(i=>data[i].id).includes('"+('W_P01' if q==1 else 'W_NP01')+"')")
    assert not a.evaluate("group.map(i=>data[i].id).includes('"+('W_NP01' if q==1 else 'W_P01')+"')")
    shot('eave'+str(q))
   click('#sec');k=test()
   if q in (0,3):shot('cut'+str(q))
   assert k[1]<=j[1]
   if q==4:assert k[1]<j[1] and a.evaluate("active.filter(g=>g&&g[2].length>0).length>35")
   click('#sec')
   tests.append([w,q,j[1],k[1]])
  click('[data-mode="3"]')
  a.select_option('#pick',value=str(a.evaluate('byID.I_H2')))
  assert '华栱' in a.locator('#pick option:checked').inner_text()
  click('#link');test();shot('link')
  click('#single');test();click('#single');click('#clear')
  click('#prev');test();click('#next');test()
  for id,val in [('count',1),('count',8),('lift',65)]:
   a.locator('#'+id).evaluate("(e,v)=>{e.value=v;e.dispatchEvent(new Event('input'))}",val)
   test()
  for key in ('I_P','I_H2','X_MQ'):
   click('[data-focus="'+key+'"]');test();assert a.evaluate('data[selected].id')==key
  click('[data-mode="0"]');assert test()[1]==719
  click('#reset');test()
  x,y=a.evaluate('''()=>{let p=ids.findIndex(i=>i>=0),r=can.getBoundingClientRect();return [r.x+(p%W+.5)*r.width/W,r.y+(Math.floor(p/W)+.5)*r.height/H]}''')
  a.locator('#wood').scroll_into_view_if_needed()
  a.mouse.move(200,195);a.mouse.down();a.mouse.move(232,220,steps=4);a.mouse.up()
  test();assert a.evaluate('Math.abs(yaw-37)>1')
  click('#side');test();click('#inc');test();click('#dec');test();click('#iso');test()
  print('tested',w,h,t,'errors',err,flush=True)
  a.close()
 b.close()
 Path('ui_result.json').write_text(json.dumps(tests))
