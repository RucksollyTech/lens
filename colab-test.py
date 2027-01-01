from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME') or None,args=['--no-sandbox'])
 p=b.new_page()
 p.set_default_timeout(7000)
 p.on('pageerror',lambda e: print(e))
 site='https://colab.research.google.com'
 def serve(route):
  path=route.request.url.split(site)[-1].split('?')[0]
  if path=='/test':
   return route.fulfill(content_type='text/html',body="""<div class="text_cell" id="a"><div class="markdown">Exercise 3a</div></div><div class="text_cell" id="b">Exercise 4</div><script src="/vs/loader.js"></script>""")
  f=Path(os.environ['MONACO'])/path.lstrip('/')
  if f.is_file():return route.fulfill(path=f)
  route.abort()
 p.route('**/*',serve)
 p.goto(site+'/test')
 p.evaluate("""()=>new Promise(resolve=>{require.config({paths:{vs:'/vs'}});require(['vs/editor/editor.main'],()=>{document.querySelector('.markdown').ondblclick=()=>{
 const el=document.querySelector('#a');el.replaceChildren();el.style='height:250px;width:500px'
 window.ed=monaco.editor.create(el,{language:'markdown',value:'## Exercise 3a\\nOriginal $x=2$',automaticLayout:true})};resolve()})})""")
 p.evaluate(Path('Lens/colab.js').read_text()+'\nwindow.bridge=colabOperation;void 0')
 p.evaluate("""()=>{window.chrome={};window.chrome.runtime={sendMessage:m=>bridge(m.mark,m.expected,m.replacement,m.identity)};Object.defineProperty(window,'LanguageModel',{value:{availability:async()=>'unavailable',create:async()=>({prompt:async s=>s.includes('Original $x=2$')?'## Exercise 3a\\n$x=2$':'bad',destroy(){}})}})}""")
 p.evaluate(Path('Lens/lens.js').read_text().replace('mode: "closed"','mode: "open"'))
 p.fill('#request','Shorten 3a');p.click('#rewrite')
 p.wait_for_selector('#revision')
 print(p.inner_text('#target'))
 assert 'Original' in p.input_value('#original')
 p.click('#commit')
 p.wait_for_selector('#receipt button')
 assert p.evaluate('ed.getValue()')=='## Exercise 3a\n$x=2$'
 p.click('#receipt button')
 p.wait_for_selector('#receipt button',state='detached')
 assert 'Original' in p.evaluate('ed.getValue()')
 p.click('#rewrite');p.wait_for_selector('#commit')
 p.evaluate("ed.setValue('unrelated edit')")
 p.click('#commit');p.get_by_text('The live source changed.',exact=False).wait_for()
 assert p.evaluate('ed.getValue()')=='unrelated edit'
 print('Monaco activation, raw source, approved write, verification, undo and stale edit guard passed')
 b.close()
