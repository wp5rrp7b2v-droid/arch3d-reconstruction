from playwright.sync_api import sync_playwright
from pathlib import Path
import os,json
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True,executable_path=os.getenv('CHROME'),args=['--disable-dev-shm-usage','--no-sandbox'])
 report=[]
 for w,h in [(390,844),(1280,840),(320,680)]:
  a=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=1 if w>400 else 2,has_touch=w<400);error=[];log=[]
  a.on('pageerror',lambda e:error.append(str(e)));a.on('request',lambda r:log.append(r.url))
  a.goto(Path('../Wanfo_A04_R02_View.html').resolve().as_uri())
  def click(q):a.locator(q).first.click(timeout=4400)
  def snap(n):
   if os.getenv('PREVIEW'):a.screenshot(path=f'../work/ui{w}_{n}.png')
  def check(count=None):
   a.evaluate('''()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(1))))''')
   assert not error,error
   data=a.evaluate('''()=>[document.documentElement.scrollWidth,group.length,N,ids.reduce((x,i)=>x+(i>-1),0),sel.options.length-1]''')
   assert data[0]==w and data[1]==data[-1] and data[3]>160,data
   if count:assert count==data[1],(count,data)
   return data
  check(9);snap('upper')
  click('#old');check(5);click('#now');check(9);click('#whole');check(9);click('#expand');check()
  for q in [1,2,3,4,0]:
   click(f'[data-mode="{q}"]');check(40 if q==1 else 9 if q==0 else 35)
   if q==2:snap('front')
   click('#dots');check(6 if q==0 else 25)
   click('#old');check(2 if q==0 else 21)
   click('#now');click('#dots');click('#iso');check()
  a.select_option('#pick',label=a.evaluate("()=>Array.from(sel.options).find(i=>i.text.includes('NI_D5W')).text"))
  check();click('#link');check(3);snap('chain')
  assert a.evaluate("()=>group.map(i=>data[i].id).join('|')")=='X_NF06|NI_D5W|X_NF08'
  click('#single');check(9);click('#single');click('#clear');check()
  click('[data-mode="1"]');check(40);click('#old');check(36);click('#now');click('#mark');click('#reset');check(40)
  a.locator('#lift').evaluate("(t)=>{t.value=55;t.dispatchEvent(new Event('input'))}");check()
  click('[data-mode="2"]');check()
  pt=a.evaluate("""()=>{const t=ids.indexOf(byID.NI_D5E),r=can.getBoundingClientRect();return [r.left+(t%W+5)*r.width/W,r.top+(Math.floor(t/W)+6)*r.height/H]}""")
  if w<=400:a.touchscreen.tap(*pt)
  else:a.mouse.click(*pt)
  check();assert a.evaluate('()=>data[selected]?.id')=='NI_D5E',pt
  a.mouse.move(w*.45,236);a.mouse.down();a.mouse.move(w*.60,280,steps=5);a.mouse.up()
  check();assert a.evaluate("()=>Math.abs(yaw)>1")
  assert len(log)==1 and not error,(log,error)
  report.append(dict(viewport=[w,h],tested='version, views, dou only, layers, exploded, selection, full length, adjacent, tap/click, rotate',external_requests=len(log)-1,errors=error));print(w,'PASS',flush=True);a.close()
 browser.close()
 Path('ui_result.json').write_text(json.dumps(report,indent=1))
