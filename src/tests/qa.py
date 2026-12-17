import asyncio, json, re
from playwright.async_api import async_playwright
ST = json.load(open('/home/claude/app/data/stories.json')); BK = json.load(open('/home/claude/app/data/books.json'))
ids = {x['id'] for x in ST['items']}; cats = [c[0] for c in ST['cats']]; books = {b['id']: b for b in BK}
D = json.load(open('/home/claude/app/data/duas.json'))
routes = ["home","hajj","umrah-counter"] + [f"quran-{n}" for n in range(1,115)] + ["hadith"] + [f"hadith-{b}" for b in books] + [f"hadith-{b}-{books[b]['secs'][0][0]}" for b in books] + \
  [f"hn-{b}-1" for b in books] + ["stories"] + [f"stories-{c}" for c in cats if c!="places"] + [f"s-{i}" for i in ids] + ["places","timeline","words","about","duas","umrah"] + [f"duas-{c['id']}" for c in D['cats']]
BAD = re.compile(r"\bundefined\b|\bNaN\b|\[object Object\]|\$\{|\bnull\b")
def valid_go(g):
    p = g.split("-")
    if g in ("home","hadith","stories","places","timeline","words","about","duas","umrah","hajj","search","umrah-counter"): return True
    if p[0]=="quran": return len(p)==1 or (p[1].isdigit() and 1<=int(p[1])<=114)
    if p[0]=="hadith": return p[1] in books
    if p[0]=="hn": return p[1] in books
    if p[0]=="s": return g[2:] in ids
    if p[0]=="stories": return p[1] in cats
    if p[0]=="duas": return p[1] in [c['id'] for c in D['cats']] or p[1]=="umrah"
    return False
async def main():
    problems = []
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for lang in ["en","ur","ar"]:
            ctx = await b.new_context(viewport={"width":390,"height":844}, is_mobile=True, timezone_id="Asia/Riyadh")
            await ctx.route("**/countapi.mileshilliard.com/**", lambda r: r.fulfill(status=200, body='{"value":"5"}', headers={"content-type":"application/json","access-control-allow-origin":"*"}))  # counter is blocked in the test sandbox
            pg = await ctx.new_page(); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type=="error" and errs.append("console: "+m.text))
            await pg.goto("http://localhost:8765/index.html#home"); await pg.wait_for_timeout(2500)
            if lang!="en": await pg.click('#menubtn'); await pg.wait_for_timeout(200); await pg.click(f'#langsw [data-lang="{lang}"]'); await pg.wait_for_timeout(500)
            rs = routes if lang=="en" else [r for r in routes if not r.startswith("quran-") or r in ("quran-1","quran-2","quran-18","quran-114")]
            for r in rs:
                errs.clear()
                await pg.evaluate(f"location.hash='{r}'")
                await pg.wait_for_timeout(1800 if r.startswith(("hadith-","hn-")) else 250)
                txt = await pg.inner_text("main")
                if len(txt.strip()) < 20: problems.append((lang, r, "EMPTY PAGE"))
                m = BAD.findall(txt)
                if m: problems.append((lang, r, "bad text: " + ",".join(set(m))))
                if errs: problems.append((lang, r, "errors: " + " | ".join(errs[:2])))
                gos = await pg.eval_on_selector_all("main [data-go]", "e=>e.map(x=>x.dataset.go)")
                badg = [g for g in gos if not valid_go(g)]
                if badg: problems.append((lang, r, "broken links: " + ",".join(sorted(set(badg))[:5])))
                if lang=="ur":
                    lat = await pg.evaluate("""(()=>{const w=document.createTreeWalker(document.querySelector('main'),NodeFilter.SHOW_TEXT);let o=[];while(w.nextNode()){const n=w.currentNode;if(!n.parentElement.offsetParent)continue;const m=n.textContent.match(/[A-Za-z]{3,}/g);if(m)o.push(...m)}return [...new Set(o)].slice(0,5)})()""")
                    if lat: problems.append((lang, r, "English in Urdu mode: " + ",".join(lat)))
            # search
            for q in (["patience","Isa","man killed 99 people repent","zzqqxx"] if lang=="en" else ["صبر","عیسیٰ"]):
                errs.clear(); await pg.fill("#q", q); await pg.press("#q","Enter")
                try: await pg.wait_for_function("!document.querySelector('[data-st=hadith]').textContent.includes('…')", timeout=120000)
                except Exception as e: problems.append((lang,"search "+q,"timeout"))
                if errs: problems.append((lang, "search "+q, " | ".join(errs[:2])))
            await ctx.close()
        await b.close()
    print("checked", len(routes), "routes (en) + Urdu set")
    for x in problems: print(x)
    print("TOTAL problems:", len(problems))
asyncio.run(main())
