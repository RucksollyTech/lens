from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
import os,json,re
d=Path('Lens')
css=re.search(r'^i\{.+?\}',(d/'lens.js').read_text(),re.M)[0]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME') or None,args=['--no-sandbox'])
 p=b.new_page(viewport={'width':28,'height':28},device_scale_factor=24)
 p.set_content('<style>body{margin:1px}i{display:block;box-sizing:border-box;background:#f4fffe}'+css+'</style><i></i>')
 p.screenshot(path='master.tmp.png',omit_background=True)
 b.close()
icons={}
with Image.open('master.tmp.png') as im:
 for size in (16,19,24,32,38,48,64,128):
  path=f'icons/lens-{size}.png'
  im.resize((size,size),Image.Resampling.LANCZOS).save(d/path)
  icons[str(size)]=path
Path('master.tmp.png').unlink()
m=json.loads((d/'manifest.json').read_text())
m['icons']=icons;m['action']['default_icon']=icons;m['version']='0.5.3'
(d/'manifest.json').write_text(json.dumps(m,indent=2))
for group in [m['icons'],m['action']['default_icon']]:
 for size,name in group.items():
  with Image.open(d/name) as icon:
   assert icon.size==(int(size),)*2 and icon.mode=='RGBA' and icon.getpixel((0,0))[3]<10
print('Icon mappings passed')
