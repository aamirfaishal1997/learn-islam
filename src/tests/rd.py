import asyncio, json
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for w in (390,1366):
      ctx = await b.new_context(viewport={'width':w,'height':800}); pg = await ctx.new_page(); errs=[]; hits=[]
      pg.on('pageerror', lambda e: errs.append(str(e)))
      async def h(route):
        hits.append(route.request.url.split('/v1/')[1]); await route.fulfill(status=200, content_type='application/json', headers={'Access-Control-Allow-Origin':'*'}, body=json.dumps({"key":"k","message":"ok","value":"1240"}))
      await pg.route('https://countapi.mileshilliard.com/**', h)
      for lg in ('en','ur','ar'):
        await pg.goto('http://localhost:8765/index.html#home'); await pg.wait_for_timeout(1800)
        await pg.click(f'#langsw [data-lang="{lg}"]'); await pg.wait_for_timeout(400)
        txt = await pg.inner_text('#readers'); vis = await pg.is_visible('#readers'); sw = await pg.evaluate('document.documentElement.scrollWidth')
        print(w, lg, repr(txt), 'visible', vis, 'sideways', sw > w)
        if w==390: await pg.screenshot(path=f'/tmp/rd_{lg}.png', clip={'x':0,'y':0,'width':390,'height':170})
      print('calls', hits, 'errors', errs)
      await ctx.close()
    # service down -> hidden, no error
    ctx = await b.new_context(viewport={'width':390,'height':800}); pg = await ctx.new_page(); errs=[]
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.route('https://countapi.mileshilliard.com/**', lambda r: r.abort())
    await pg.goto('http://localhost:8765/index.html#home'); await pg.wait_for_timeout(2500)
    print('down: visible', await pg.is_visible('#readers'), 'errors', errs)
    await b.close()
asyncio.run(main())
