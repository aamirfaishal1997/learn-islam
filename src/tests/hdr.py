import asyncio, json
from playwright.async_api import async_playwright
async def setlang(pg, lg):
    await pg.click('#menubtn'); await pg.wait_for_timeout(200); await pg.click(f'#langsw [data-lang="{lg}"]'); await pg.wait_for_timeout(400)
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for w,h in [(360,780),(390,844),(1366,800)]:
      ctx = await b.new_context(viewport={'width':w,'height':h}); pg = await ctx.new_page(); errs=[]
      pg.on('pageerror', lambda e: errs.append(str(e)))
      await pg.route('https://countapi.mileshilliard.com/**', lambda r: r.fulfill(status=200, content_type='application/json', headers={'Access-Control-Allow-Origin':'*'}, body='{"value":"1240"}'))
      for lg in ('en','ur','ar'):
        await pg.goto('http://localhost:8765/index.html#home'); await pg.wait_for_timeout(1500)
        await setlang(pg, lg)
        await pg.goto('http://localhost:8765/index.html#quran-2'); await pg.wait_for_timeout(1200)
        sw = await pg.evaluate('document.documentElement.scrollWidth'); hh = await pg.evaluate('Math.round(document.querySelector(".hbar").getBoundingClientRect().height)')
        fb = await pg.is_visible('#fback')
        print(w, lg, 'bar height', hh, 'sideways', sw>w, 'float back', fb, 'menu label', await pg.inner_text('#menubtn'))
        if w in (390,1366): await pg.screenshot(path=f'/tmp/h_{w}_{lg}.png', clip={'x':0,'y':0,'width':w,'height':330})
        await pg.click('#menubtn'); await pg.wait_for_timeout(250)
        if w in (390,1366) and lg!='ur': await pg.screenshot(path=f'/tmp/hm_{w}_{lg}.png', clip={'x':0,'y':0,'width':w,'height':330})
        await pg.mouse.click(w//2, 600); await pg.wait_for_timeout(200)
        print('   menu closes on outside tap:', not await pg.is_visible('#langsw'))
      await pg.click('#fback'); await pg.wait_for_timeout(500); print('  back goes to', await pg.evaluate('location.hash'), 'errors', errs)
      await ctx.close()
    await b.close()
asyncio.run(main())
