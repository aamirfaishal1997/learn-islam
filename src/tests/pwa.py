import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html#home'
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    ctx = await b.new_context(viewport={'width':390,'height':844}, is_mobile=True, user_agent='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Mobile Safari/537.36')
    pg = await ctx.new_page(); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(U); await pg.wait_for_timeout(3000)
    cdp = await ctx.new_cdp_session(pg)
    inst = await cdp.send('Page.getInstallabilityErrors'); print('installability errors:', inst)
    man = await cdp.send('Page.getAppManifest'); print('manifest errors:', man.get('errors'), 'url ok:', bool(man.get('url')))
    await pg.wait_for_timeout(4000)
    print('sw active:', await pg.evaluate('navigator.serviceWorker.controller ? "yes" : (navigator.serviceWorker.ready.then(()=>"ready"))'))
    print('cached:', await pg.evaluate('caches.open("learn-islam-v1").then(c=>c.keys()).then(k=>k.length)'))
    print('install card:', await pg.is_visible('.instcard'))
    await pg.click('.instcard'); await pg.wait_for_timeout(400)
    print('android help:', (await pg.inner_text('.instbox'))[:120].replace('\n',' | '))
    await pg.click('.instok')
    # offline
    await pg.reload(); await pg.wait_for_timeout(2000)
    await ctx.set_offline(True)
    await pg.goto('http://localhost:8765/index.html#quran-2'); await pg.wait_for_timeout(2500)
    print('offline quran-2 text:', (await pg.inner_text('#view'))[:80].replace('\n',' '))
    await pg.goto('http://localhost:8765/index.html#s-yusuf'); await pg.wait_for_timeout(1500)
    print('offline story:', (await pg.inner_text('#view'))[:60].replace('\n',' '))
    await ctx.set_offline(False); print('errors', errs); await ctx.close()
    # iPhone Safari
    ctx = await b.new_context(viewport={'width':390,'height':844}, is_mobile=True, user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1')
    pg = await ctx.new_page(); await pg.goto(U); await pg.wait_for_timeout(2500)
    for lg in ('en','ur','ar'):
      await pg.click('#menubtn'); await pg.click(f'#langsw [data-lang="{lg}"]'); await pg.wait_for_timeout(300); await pg.goto(U); await pg.wait_for_timeout(800)
      await pg.click('.instcard'); await pg.wait_for_timeout(300)
      print('iphone', lg, (await pg.inner_text('.instbox'))[:140].replace('\n',' | '))
      await pg.screenshot(path=f'/tmp/inst_{lg}.png'); await pg.click('.instok')
      sw = await pg.evaluate('document.documentElement.scrollWidth'); print('  sideways', sw>390)
    await b.close()
asyncio.run(main())
