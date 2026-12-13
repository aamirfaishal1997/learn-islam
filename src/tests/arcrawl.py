import asyncio, json, re
from playwright.async_api import async_playwright
ROUTES = ["hajj","umrah","timeline","home","quran-1","quran-2","quran-114","hadith","hadith-bukhari","hadith-bukhari-1","hadith-nawawi","hadith-nawawi-1","hn-muslim-7009","duas","duas-health","duas-rizq","duas-barakah","duas-hidayah","duas-travel","duas-umrahdua","stories","places","about","s-makkah","s-egypt","s-damascus","stories-events","stories-prophets","s-adam","s-muhammad","stories-unseen","stories-empires","stories-khulafa","s-dajjal","s-ottoman","timeline","stories-people","umrah","duas-umrahdua","words"]
JS = r"""(()=>{const out=new Set();const skip='.arx,.har,.duar,.arn,.tf,.tfb,.ur,.hur,.pur,.dur,.dwhen,.urhead,script,style';
const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
while(w.nextNode()){const n=w.currentNode,el=n.parentElement;if(!el||el.closest(skip))continue;if(!el.offsetParent&&getComputedStyle(el).position!=='fixed')continue;
const s=n.textContent.trim();if(/[؀-ۿ]/.test(s)&&/[ٹڈڑںےۓہھکگچپژۂیۃ]/.test(s))out.add(s);}
const q=document.querySelector('#q');if(q)out.add('PH:'+q.placeholder);return [...out]})()"""
async def main():
    allS = set()
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width":390,"height":844}, is_mobile=True)
        await pg.goto("http://localhost:8765/index.html#home"); await pg.wait_for_timeout(2500)
        await pg.click('#menubtn'); await pg.click('#langsw [data-lang="ar"]'); await pg.wait_for_timeout(500)
        for r in ROUTES:
            await pg.evaluate(f"location.hash='{r}'"); await pg.wait_for_timeout(1800 if r.startswith(('hadith-','hn-')) else 400)
            allS |= set(await pg.evaluate(JS))
        await pg.evaluate("location.hash='quran-2'"); await pg.wait_for_timeout(500)
        await pg.click('#pnext'); await pg.wait_for_timeout(300); allS |= set(await pg.evaluate(JS))
        for q in ["صبر","الصلاة"]:
            await pg.fill("#q", q); await pg.press("#q","Enter")
            await pg.wait_for_function("!document.querySelector('[data-st=hadith]').textContent.includes('…')", timeout=120000)
            for st in ["quran","hadith"]:
                await pg.click(f'[data-st="{st}"]'); await pg.wait_for_timeout(300); allS |= set(await pg.evaluate(JS))
        await b.close()
    json.dump(sorted(allS), open('/tmp/ar_strings.json','w'), ensure_ascii=False, indent=0)
    print(len(allS))
asyncio.run(main())
