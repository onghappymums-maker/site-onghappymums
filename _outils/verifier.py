import asyncio,glob,os,re
from playwright.async_api import async_playwright
import sys; D=(sys.argv[1] if len(sys.argv)>1 else '.').rstrip('/')+'/'
async def main():
  bad=[]
  for f in glob.glob(D+'*.html'):
    s=open(f).read()
    for h in re.findall(r'href="([^"#?:/][^"#?:]*\.html)',s)+re.findall(r'src="(assets/[^"]+)"',s)+re.findall(r'href="(assets/[^"]+)"',s):
      if not os.path.exists(D+h.split("?")[0]): bad.append((os.path.basename(f),h))
    for h,a in re.findall(r'href="([^"#?:/]*\.html)?(?:\?[^"#]*)?#([\w-]+)"',s):
      tgt=D+h if h else f
      if f'id="{a}"' not in open(tgt).read(): bad.append((os.path.basename(f),h,a))
    if s.count('<h1')!=1: bad.append((os.path.basename(f),'h1',s.count('<h1')))
    if 'unsplash' in s: print('unsplash still in',os.path.basename(f))
  print('bad',bad)
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for w in [1366,390]:
      pg=await b.new_page(viewport={'width':w,'height':900}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
      for f in sorted(glob.glob(D+'*.html')):
        await pg.goto('file://'+f); await pg.wait_for_timeout(150)
        ow=await pg.evaluate('document.documentElement.scrollWidth-innerWidth')
        if ow>0 or errs: print(w,os.path.basename(f),'ow',ow,errs); errs.clear()
      await pg.goto('file://'+D+'contact.html')
      await pg.fill('#name','Test'); await pg.fill('#email','test@example.org'); await pg.fill('#message','Bonjour')
      await pg.click('button[type=submit]'); await pg.wait_for_timeout(300)
      print(w,'checkbox required ->',await pg.evaluate("document.getElementById('formStatus').className"))
      await pg.check('input[name=consentement]'); await pg.click('button[type=submit]'); await pg.wait_for_timeout(800)
      print(w,'submit offline ->',(await pg.inner_text('#formStatus'))[:60])
    pg=await b.new_page(viewport={'width':1366,'height':860})
    for n in ['index','actualite-timbe-katiola-2022','politique-de-confidentialite']:
      await pg.goto(f'file://{D}{n}.html'); await pg.wait_for_timeout(400); await pg.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('visible'))"); await pg.wait_for_timeout(700)
      await pg.screenshot(path=f'frames/z_{n}.png')
    await b.close()
asyncio.run(main())
