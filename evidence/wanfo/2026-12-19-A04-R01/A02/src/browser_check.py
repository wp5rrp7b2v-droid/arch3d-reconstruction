"""Optional local Chromium UI smoke test. Set CHROME for a non-default executable."""
import os,sys, json
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright()as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROME'),headless=True,args=['--disable-dev-shm-usage'])
 for width,height in [(390,844),(1280,850),(320,630)]:
  a=b.new_page(viewport={'width':width,'height':height});errors=[]
  a.on('pageerror',lambda e:errors.append(str(e)))
  a.goto((Path(__file__).resolve().parents[1]/'Wanfo_A02_View.html').as_uri());a.wait_for_timeout(300)
  click=lambda k:a.locator('#'+k).click(timeout=2000)
  snap=lambda s:a.screenshot(path='/tmp/a02%d_%s.png'%(width,s))
  check=lambda:a.evaluate('''()=>[document.documentElement.scrollWidth, document.documentElement.clientWidth,document.getElementById("pick").options.length]''')
  assert not errors,errors
  assert check()==[width,width,71],check()
  def area():
   a.wait_for_timeout(110)
   return a.evaluate('''()=>ids.reduce((n,x)=>n+(x>=0),0)''')
  assert area()>2000
  if width==390:snap('model')
  click('pair');assert a.locator('#tag').text_content()=='选中 A02';assert area()>2000
  if width==390:snap('pair')
  click('swap');assert a.locator('#ver').text_content()=='A01'
  click('photo');click('right')
  assert a.locator('#slide').input_value()=='0'
  assert check()==[width,width,71],check()
  click('picSwap');assert a.locator('#newpic').is_visible();click('picSwap');assert a.locator('#oldpic').is_visible()
  click('left');click('half');assert a.locator('#slide').input_value()=='50'
  assert a.evaluate("()=>document.querySelectorAll('#wipe img').length===3&&Array.from(document.querySelectorAll('#wipe img')).every(im=>im.naturalWidth===1357)")
  if width==390:snap('compare')
  click('closeView')
  assert a.locator('#real').bounding_box()['width']>2.4*a.locator('#wipe').bounding_box()['width']
  click('picSwap')
  if width==390:snap('zoom')
  click('closeView')
  assert a.locator('#real').bounding_box()['width']==a.locator('#wipe').bounding_box()['width']
  click('photo');assert a.locator('#ver').text_content()=='A01';click('swap');click('lip');click('single');assert area()>2000
  click('single');click('seat');click('full');click('prev');click('next');click('root');assert a.locator('#count').input_value()=='6'
  click('ang');click('end');click('clear');click('reset')
  assert a.locator('#count').input_value()=='70' and not errors,errors
  print('OK',width,height,b.version,'area',area());a.close()
 b.close()
