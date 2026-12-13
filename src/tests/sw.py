import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(); bad=[]
    for w,h in [(390,844),(1366,800)]:
      pg = await b.new_page(viewport={'width':w,'height':h})
      for lg in ['ar','ur']:
        await pg.goto('http://localhost:8765/index.html#home'); await pg.wait_for_timeout(1500)
        await pg.click('#menubtn'); await pg.click(f'#langsw [data-lang="{lg}"]'); await pg.wait_for_timeout(300)
        for r in ['home','s-muhammad','s-andalus','s-egypt','stories','timeline','places','words','umrah','duas-travel','about','quran-2','hadith-bukhari']:
          await pg.goto(f'http://localhost:8765/index.html#{r}'); await pg.wait_for_timeout(900)
          sw = await pg.evaluate('document.documentElement.scrollWidth')
          if sw > w: bad.append((w,lg,r,sw))
        if lg=='ar' and w==390:
          await pg.goto('http://localhost:8765/index.html#umrah'); await pg.wait_for_timeout(900); await pg.screenshot(path='/tmp/ar_umrah.png')
          await pg.goto('http://localhost:8765/index.html#s-muhammad'); await pg.wait_for_timeout(900); await pg.screenshot(path='/tmp/ar_muh.png')
    print('sideways scroll problems:', bad); await b.close()
asyncio.run(main())
