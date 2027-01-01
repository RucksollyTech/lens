from playwright.sync_api import sync_playwright
from pathlib import Path
import os,json
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME') or None,args=['--no-sandbox'])
 p=b.new_page()
 p.set_default_timeout(3000)
 p.on('pageerror',lambda e: print(e))
 js=Path('Lens/lens.js').read_text().replace("mode:'closed'","mode:'open'").replace('mode: "closed"','mode: "open"')
 def load(host,body):
  url='https://'+host+'/'
  p.route(url,lambda r:r.fulfill(content_type='text/html',body=body))
  p.goto(url)
  p.evaluate("Object.defineProperty(window,'LanguageModel',{value:undefined,configurable:true})")
  p.evaluate(js)
 load('aws.amazon.com','<a href="#main">Skip to main content link</a><button>Products</button>')
 p.click('#help');assert p.locator('#quick h3').first.inner_text().lower()=='web pages'
 p.click('[data-quick=ask]');assert 'footer' in p.input_value('#goal') and not p.is_visible('#quick')
 for q in ['Ec2','EC2 instance','launch an instance']:
  p.fill('#goal',q);p.click('form button')
  assert p.locator('#cards a').first.get_attribute('href')=='https://console.aws.amazon.com/ec2/'
  assert 'Skip' not in p.inner_text('#cards')
  p.click('#restore')
 print('AWS landing passed')
 load('aws.amazon.com','<button>AWS sites</button><button>Contact sales</button>')
 p.evaluate("""Object.defineProperty(window,'LanguageModel',{value:{availability:async()=>'available',create:async()=>({prompt:async()=>JSON.stringify({steps:[{id:0,tip:'Navigate AWS sites'}]}),destroy(){}})}})""")
 for q in ['find imei','where can I find IMEI?','find']:
  p.fill('#goal',q);p.click('form button')
  p.wait_for_selector('#noMatch')
  assert q in p.inner_text('#noMatch') and not p.is_visible('dialog')
 p.fill('#goal','sales');p.click('form button')
 p.wait_for_selector('#cards button')
 assert 'Contact sales' in p.inner_text('#cards') and 'AWS sites' not in p.inner_text('#cards')
 p.click('#restore')
 p.evaluate("document.body.insertAdjacentHTML('beforeend','<a href=\"/imei/\">Device lookup</a>')")
 p.fill('#goal','find imei');p.click('form button')
 p.wait_for_selector('#cards a')
 assert 'Device lookup' in p.inner_text('#cards') and 'AWS sites' not in p.inner_text('#cards')
 print('IMEI negative, unsupported AI pick and real URL match passed')
 for lang,shoe in [('en','Shoes'),('de','Schuhe')]:
  load('www.zalando.at','<input type="search" placeholder="Search"><a href="/shoes">'+shoe+'</a><a href="/cart">Shopping bag</a><a href="/unrelated">Help</a>')
  for goal in ['i need a wedding shoe','iwant a wedding shoe','I want to buy shoes']:
   p.fill('#goal',goal);p.click('form button')
   p.wait_for_selector('#cards a')
   assert shoe in p.inner_text('#cards') and 'Help' not in p.inner_text('#cards') and 'Shopping bag' not in p.inner_text('#cards')
   p.click('#restore')
  p.fill('#goal','i need a wedding shoe');p.click('#guide')
  p.wait_for_selector('#tip')
  assert 'wedding shoes' in p.inner_text('#tip')
  p.click('#next');assert shoe in p.inner_text('#tip')
  p.click('#exit')
 print('Zalando-style English and German storefronts passed')
 load('us-east-1.console.aws.amazon.com','<div id="app"></div><script>app.attachShadow({mode:"open"}).innerHTML="<button>Instances</button><button>Launch instance</button>"</script>')
 p.fill('#goal','launch EC2 instance');p.click('#guide')
 p.wait_for_selector('#tip')
 assert 'Launch instance' in p.inner_text('#tip')
 p.click('#exit')
 print('AWS console tour passed')
 load('store.test','''<style>body{padding:80px}button,input{padding:12px;margin:6px}</style>
 <button aria-label="Skip a product carousel."></button>
 <button style="position:fixed;left:-125px;width:160px">Continue to the Zalando Assistant</button>
 <button aria-label="Invisible button"></button><button style="clip-path:inset(100%)">Hidden</button>
 <button style="position:absolute;top:270px;left:40px">Blocked</button><div style="position:absolute;top:250px;left:10px;width:200px;height:120px;background:white"></div>
 <input placeholder="Search"><a href="/shoes">Shoes</a><button>Wishlist</button><button>Shopping bag</button>''')
 p.click('#guide');p.wait_for_selector('#tip')
 labels=[]
 for i in range(10):
  labels.append(p.inner_text('#tip strong'))
  r=p.locator('#ring').bounding_box();f=p.locator('footer').bounding_box()
  assert r['x']>=0 and (r['y']+r['height']<f['y'] or f['y']+f['height']<r['y'])
  assert p.is_visible('#pointer')
  finish=p.inner_text('#next')=='Finish'
  p.click('#next')
  if finish:break
 assert labels==['Search','Shoes','Wishlist','Shopping bag'],labels
 assert not p.is_visible('#pointer')
 print('Store tour passed',labels)
 load('large.test','<style>button,a{display:inline-block;padding:10px;margin:6px}</style><nav><button aria-expanded="false" onclick="document.querySelector(\'aside\').hidden=false">Menu</button></nav><aside hidden><button>Special offers</button></aside><main><input type="search" placeholder="Search"><button>Wishlist</button><button>Account</button><button>Filter</button><button>Shopping bag</button><button>Sort by</button><button>Settings</button><h2>Collections</h2>'+''.join(f'<p><a href="/item{i}">Collection {i}</a></p>' for i in range(25))+'</main><footer><a href="/contact">Contact</a></footer>')
 p.click('#guide');p.wait_for_selector('#tourStops')
 assert p.locator('#tourStops option').count()>7
 p.click('#range')
 assert p.locator('#tourStops option').count()>=35
 p.select_option('#tourStops',index=p.locator('#tourStops option').count()-1)
 assert p.inner_text('#tip strong')=='Contact'
 p.select_option('#tourStops',index=1)
 p.click('nav button[aria-expanded]')
 p.click('#updateTour')
 assert p.inner_text('#tip strong')=='Special offers'
 p.click('#exit')
 print('Full list, section jump, footer scroll and expanded menu passed')
 load('slow.test','<button>Explore</button><div class="text_cell">Exercise 3a</div>')
 p.evaluate("""Object.defineProperty(window,'LanguageModel',{value:{availability:async()=>'available',create:async()=>({prompt:async()=>{await new Promise(r=>setTimeout(r,850));return 'New suggestion'},destroy(){}})}})""")
 p.fill('#goal','Explore');p.click('#guide');p.wait_for_selector('#working')
 assert p.locator('#working').bounding_box()['height']<75
 assert p.eval_on_selector('#workText',"(e)=>getComputedStyle(e,'::before').animationName")=='rotate'
 p.click('#stopWork')
 assert not p.is_visible('#working')
 p.click('#notes summary');p.fill('#request','Shorten 3a');p.click('#rewrite')
 p.wait_for_selector('#progress.busy')
 assert p.eval_on_selector('#progress',"(e)=>getComputedStyle(e,'::before').width")=='17px'
 p.wait_for_selector('#revision')
 assert not p.is_visible('#progress.busy') and not p.is_visible('#tip')
 print('Tour cancel and rewrite progress passed')
 load('colab.research.google.com','<div class="text_cell">Exercise 1</div><div class="text_cell">Exercise 2</div>')
 p.click('#help');assert p.locator('#quick h3').first.inner_text().lower()=='notebooks'
 p.click('[data-quick=request]');assert '3a' in p.input_value('#request') and not p.is_visible('#review')
 p.fill('#filter','2');p.click('#cells button')
 assert p.input_value('#draft')=='Exercise 2'
 raw=json.dumps({'cells':[{'cell_type':'code','source':['secret']},{'cell_type':'markdown','source':['## Math\n','$x^2$']}]})
 p.set_input_files('#file',dict(name='test.ipynb',mimeType='application/json',buffer=raw.encode()))
 p.get_by_text('## Math',exact=False).first.click()
 assert p.input_value('#draft')=='## Math\n$x^2$' and 'secret' not in p.inner_text('#cells')
 print('Colab text and import passed')
 load('notebook.test','<div class="text_cell">Exercise 3(a) · x=2</div><input id="outside">')
 p.evaluate("""document.addEventListener('keydown',e=>{if(['Backspace','Delete'].includes(e.key))e.preventDefault()},true);void 0""")
 p.click('#notes summary')
 for field in ['#goal','#filter','#draft','#request']:
  p.fill(field,'3ax');p.press(field,'Backspace');assert p.input_value(field)=='3a',field
  p.press(field,'Home');p.press(field,'Delete');assert p.input_value(field)=='a'
  p.press(field,'Control+a');p.press(field,'Backspace');assert p.input_value(field)==''
 p.fill('#outside','ab');p.press('#outside','Backspace');assert p.input_value('#outside')=='ab'
 p.fill('#filter','3a');p.click('#cells button')
 p.fill('#request','Shorten 3a and preserve the answer')
 p.evaluate("""Object.defineProperty(window,'LanguageModel',{value:{create:async()=>({prompt:async s=>s.includes('Shorten 3a')&&s.includes('x=2')?'$x=2$':'bad',destroy(){}})}})""")
 p.click('#rewrite');assert p.input_value('#suggestion')=='$x=2$'
 p.click('#applyNew');assert p.input_value('#draft')=='$x=2$'
 p.click('#rewriteStatus button');assert 'Exercise 3(a)' in p.input_value('#draft')
 print('Keyboard isolation, search 3(a), mock rewrite and undo passed')
 load('colab.research.google.com','<div class="text_cell"><textarea>Exercise 3(a) x=2</textarea></div>')
 p.fill('#request','Shorten 3a')
 p.click('#rewrite')
 assert p.is_visible('#review') and 'No local' in p.inner_text('#progress')
 p.click('#backEdit')
 p.evaluate("""Object.defineProperty(window,'LanguageModel',{value:{create:async()=>({prompt:async s=>'Shorter · x=2',destroy(){}})}})""")
 p.click('#rewrite');p.click('#discard')
 assert p.input_value('.text_cell textarea')=='Exercise 3(a) x=2'
 p.click('#rewrite');p.eval_on_selector('.text_cell textarea','e=>e.value="different"');p.click('#commit')
 assert 'changed' in p.inner_text('#progress') and p.input_value('.text_cell textarea')=='different'
 p.click('#discard');p.eval_on_selector('.text_cell textarea','e=>e.value="Exercise 3(a) x=2"')
 p.click('#rewrite');p.click('#commit')
 assert p.input_value('.text_cell textarea')=='Shorter · x=2'
 p.set_input_files('#file',dict(name='test.ipynb',mimeType='application/json',buffer=raw.encode()))
 p.get_by_text('## Math',exact=False).first.click()
 p.fill("#request","Shorten this math")
 p.click('#rewrite')
 with p.expect_download() as downloaded:p.click('#commit')
 edited=json.loads(downloaded.value.path().read_text())
 assert edited['cells'][0]==json.loads(raw)['cells'][0] and edited['cells'][1]['source']=='Shorter · x=2'
 print('Missing AI, reject, stale edit guard, apply and notebook download passed')
 load('colab.research.google.com','<div class="text_cell">Title</div>')
 p.evaluate("""Object.defineProperty(window,'LanguageModel',{value:{availability:async()=>'available',create:async()=>({prompt:async s=>s.startsWith('Summarize')?'Overview of training':s.includes('nearby metrics')?'preview with context':'other preview',destroy(){}})}})""")
 data=[{'cell_type':'markdown','source':'## Exercise '+str(i)+'\nA long explanation'} for i in range(150)]
 data.extend([{'cell_type':'code','source':'# nearby metrics','outputs':[{'text':'Loss 0.1'}]},{'cell_type':'markdown','source':'## Solution 150(a)\nOriginal solution'},{'cell_type':'markdown','source':'## Evaluation\nFinal results'}])
 p.set_input_files('#file',dict(name='long.ipynb',mimeType='application/json',buffer=json.dumps({'cells':data}).encode()))
 p.get_by_text('From sampled cells · Overview of training').wait_for()
 assert '152 text' in p.inner_text('#coverage')
 p.fill('#request','Shorten the solution of 150a');p.click('#rewrite')
 assert '150(a)' in p.input_value('#original') and 'with context' in p.input_value('#suggestion')
 p.click('#discard');p.fill('#request','Simplify the evaluation section');p.click('#rewrite')
 assert 'Final results' in p.input_value('#original')
 p.click('#discard');p.fill('#request','shorten 999b');p.click('#rewrite')
 assert 'No match' in p.inner_text('#progress')
 print('Long notebook, sampled overview, numbered and named edits, missing target passed')
 load('sample.test','<header><a href="/wrong">Events</a></header><footer><a href="/events">Calendar</a><a href="/workshops">Workshops</a><a href="/news">News</a></footer>')
 p.fill('#goal','which of this links at the footer leeds to the events')
 p.press('#goal','Enter')
 assert p.inner_text('#destination')=='Calendar' and p.locator('#marks div').count()==2
 p.click('#another')
 assert p.inner_text('#destination')=='Workshops'
 p.click('#stay')
 assert len(p.context.pages)==1 and p.url=='https://sample.test/'
 p.click('#ask')
 p.context.route('https://sample.test/events',lambda r:r.fulfill(body='Events'))
 with p.context.expect_page(timeout=3000) as opened:p.click('#visit')
 opened.value.wait_for_url('https://sample.test/events',timeout=3000)
 opened.value.close()
 p.fill('#goal','footer careers');p.click('#ask')
 assert 'No matching' in p.inner_text('#message')
 print('Footer scope, multiple highlights, cancel, confirmation and no match passed')
 load('learn.test','<a href="/news">News</a>')
 p.route('https://learn.test/news',lambda r:r.fulfill(content_type='text/html',body='<title>Club</title><p>Meet peers</p><a href="/events">Events</a>'))
 p.fill('#goal','events');p.locator('details').first.locator('summary').click();p.click('#explore');p.click('#explorer button')
 assert 'Events' in p.inner_text('#explorer a')
 p.evaluate("""Object.defineProperty(document,'modelContext',{value:{getTools:async()=>[{name:'test'}],executeTool:async()=>({ok:true})}})""")
 p.click('#discover');p.click('#toolbox summary')
 p.once('dialog',lambda d:d.accept());p.click('#toolbox button')
 assert 'true' in p.locator('#toolbox pre').last.inner_text()
 print('Related page and simulated WebMCP passed')
 p.goto(Path('Lens/studio.html').resolve().as_uri())
 p.click('#quickHelp');p.click('[data-go=task]');assert p.evaluate('document.activeElement.id')=='task'
 print('Web, notebook and Studio shortcuts passed')
 p.set_input_files('#file',dict(name='test.ipynb',mimeType='application/json',buffer=json.dumps({'nbformat':4,'nbformat_minor':5,'metadata':{},'cells':json.loads(raw)['cells']}).encode()))
 p.locator('#cells button').last.click()
 assert p.locator('#view .katex').count()==1
 p.fill('#source','## New heading')
 p.click('#undo');assert 'Math' in p.input_value('#source')
 p.click('#redo');assert 'New' in p.input_value('#source')
 p.fill('#result','## Answer');p.click('#insert')
 assert p.locator('#cells button').count()==3
 p.select_option('#engine',index=1);p.click('#ask')
 assert 'Answer' in p.input_value('#payload')
 p.click('#cancel')
 assert not p.locator("dialog").is_visible()
 p.evaluate("""window.fakeCalls=[];window.chrome={permissions:{request:async()=>true}};window.fetch=async(url,o)=>{fakeCalls.push(url);return {ok:true,json:async()=>({output:[{content:[{text:"mock result"}]}]})}};void 0""")
 p.click("#ask");p.click("#cancel");assert p.evaluate("fakeCalls.length")==0
 p.click("#ask");p.fill("#key","test-only");p.click("#send");p.wait_for_function("document.getElementById('result').value==='mock result'")
 assert p.evaluate("fakeCalls.length")==1 and not p.input_value("#key")
 print("Cloud cancel and mock approval passed")
 import zipfile
 for i in [0,1,2,3,4,6,7]:
  p.select_option('#format',index=i)
  with p.expect_download(timeout=6000) as d:p.click('#save')
  f=d.value.path()
  print(d.value.suggested_filename,f.stat().st_size)
  if i in (6,7):assert zipfile.ZipFile(f).testzip()==None
  if i==0:assert len(json.loads(f.read_text())['cells'])==3
 b.close()
