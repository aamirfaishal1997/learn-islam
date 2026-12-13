import base64
t = open('template.html').read()
def rep(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:70]); t = t.replace(a, b)
rep('let showAr = store.get("ar", true),', 'let showUr = store.get("ur", true), showAr = store.get("ar", true),')
rep('k==="ar"?showAr:k==="notes"', 'k==="ar"?showAr:k==="ur"?showUr:k==="notes"')
rep('    if (k==="ar"){ showAr=!showAr; store.set("ar",showAr); }',
    '    if (k==="ar"){ showAr=!showAr; store.set("ar",showAr); }\n    if (k==="ur"){ showUr=!showUr; store.set("ur",showUr); if (/^#(hadith-|hn-)/.test(location.hash)) route(); }')
rep('  document.body.classList.toggle("noar", !showAr);', '  document.body.classList.toggle("noar", !showAr);\n  document.body.classList.toggle("nour", !showUr);')
rep('<button data-tg="ar">Arabic</button><button data-tg="notes">Notes</button>',
    '<button data-tg="ar">Arabic</button><button data-tg="ur">Urdu</button><button data-tg="notes">Notes</button>')
rep('<button data-tg="ar">Arabic</button><button data-tg="minus">', '<button data-tg="ar">Arabic</button><button data-tg="ur">Urdu</button><button data-tg="minus">', 2)
rep('''    h += `<div class="sec">${sec.h?`<h3>${esc(sec.h)}</h3>`:""}<div class="ar">${ar}</div>${en}${notes?`<div class="notes">${notes}</div>`:""}</div>`;''',
'''    let ur = ""; if (s.u){ for (let v=sec.a; v<=sec.b; v++) ur += `${esc(s.u[v-1])}<span class="num">﴿${toAr(v)}﴾</span> `; }
    const urb = ur ? `<div class="lbl urlbl">اردو ترجمہ · URDU (JUNAGARHI)</div><div class="ur" dir="rtl" lang="ur">${ur}</div>` : "";
    const lis = `<div class="lis"><button data-say="en">▶ Listen</button>${ur?'<button data-say="ur">▶ اردو سنیں</button>':''}</div>`;
    h += `<div class="sec">${sec.h?`<h3>${esc(sec.h)}</h3>`:""}<div class="ar">${ar}</div>${en}${urb}${notes?`<div class="notes">${notes}</div>`:""}${lis}</div>`;''')
rep('function hadithCard(book, row, ar, rx){', 'function hadithCard(book, row, ar, rx, ur){')
rep('''    <div class="htx">${txt}</div>${ar?`<div class="har arx">${arTxt}</div>`:""}
    <div class="gr">''', '''    <div class="htx">${txt}</div>${ar?`<div class="har arx">${arTxt}</div>`:""}${ur?`<div class="hur" dir="rtl" lang="ur">${esc(ur)}</div>`:""}
    <div class="lis"><button data-say="en">▶ Listen</button>${ur?'<button data-say="ur">▶ اردو سنیں</button>':''}</div>
    <div class="gr">''')
rep('''  progress("");
  return {b, en, ar};''', '''  let ur = null;
  if (showUr && b.ur_b) ur = await getJSON(`data/h/${id}-ur.json`, g => progress(`Loading Urdu text… ${MB(g)} of ${MB(b.ur_b)} MB`, g/b.ur_b));
  progress("");
  return {b, en, ar, ur};''')
rep('  const {b, en, ar} = await loadBook(id, true);', '  const {b, en, ar, ur} = await loadBook(id, true);')
rep('hadithCard(b, en.h[i], ar && ar.h[i] && ar.h[i][1])).join("")', 'hadithCard(b, en.h[i], ar && ar.h[i] && ar.h[i][1], null, ur && ur.h[i] && ur.h[i][1])).join("")')
rep('  const {en, ar} = await loadBook(b, true);', '  const {en, ar, ur} = await loadBook(b, true);')
rep('hadithCard(b0, en.h[i], ar && ar.h[i] && ar.h[i][1])', 'hadithCard(b0, en.h[i], ar && ar.h[i] && ar.h[i][1], null, ur && ur.h[i] && ur.h[i][1])')
rep("""          const b = BOOKS.find(x=>x.id===id); const ar = cache[`data/h/${id}-ar.json`];
          return hadithCard(b, cache[`data/h/${id}-en.json`].h[i], ar && ar.h[i][1], rx); }).join(""));""",
"""          const b = BOOKS.find(x=>x.id===id); const ar = cache[`data/h/${id}-ar.json`], ur = showUr && cache[`data/h/${id}-ur.json`];
          return hadithCard(b, cache[`data/h/${id}-en.json`].h[i], ar && ar.h[i][1], rx, ur && ur.h[i][1]); }).join(""));""")
rep('''    <p class="tag">${esc(e.tag)}${e.era&&e.era!==e.tag?" · "+esc(e.era):""}</p>`;''',
    '''    <p class="tag">${esc(e.tag)}${e.era&&e.era!==e.tag?" · "+esc(e.era):""}</p><div class="lis top"><button data-say="story">▶ Listen to this story</button></div>`;''')
css = open('/home/claude/app/urdu_ui.css').read()
t = t.replace('<script>\nconst TOPICS_AND_WORDS = true;', css + '<script>\nconst TOPICS_AND_WORDS = true;')
t = t.replace('</body>\n</html>', open('/home/claude/app/urdu_ui.js').read() + '</body>\n</html>')
open('template.html','w').write(t)
font = base64.b64encode(open('/home/claude/dlfont/x/package/files/amiri-arabic-400-normal.woff2','rb').read()).decode()
open('index.html','w').write(t.replace('__FONT__', font).replace('const TOPICS_AND_WORDS = true;\n__TOPICS__', open('topics.js').read()))
print('ok')
