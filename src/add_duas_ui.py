import base64
t = open('template.html').read()
def rep(a, b, n=1):
    global t
    c = t.count(a); assert c == n, (c, a[:90]); t = t.replace(a, b)

rep('<button data-t="stories">Stories</button>', '<button data-t="stories">Stories</button><button data-t="duas">Duas</button>')
rep('stories:"Stories",places', 'stories:"Stories",duas:"Duas",places')
rep('stories:"کہانیاں",places', 'stories:"کہانیاں",duas:"دعائیں",places')
rep('''  else if (tab === "places") renderPlaces();''', '''  else if (tab === "duas") renderDuas(h.split("-")[1]);
  else if (tab === "places") renderPlaces();''')
rep('''/* ---------- Words + About ---------- */''', r'''/* ---------- Duas ---------- */
let DU = null;
const DU_ICON = {health:"🤲", rizq:"🌾", barakah:"✨", hidayah:"🧭"};
function duSrc(s){
  if (s.t === "q") return `<a data-go="quran-${s.s}" data-verse="${s.a}">${T(`Quran · ${esc(s.name)} ${s.s}:${s.a}${s.b>s.a?"-"+s.b:""}`, `قرآن · سورۃ ${s.nar} <span dir="ltr">${s.s}:${s.a}${s.b>s.a?"-"+s.b:""}</span>`)}</a>`;
  return `<a data-go="hn-${s.b}-${s.n}">${UR() ? SH_UR[s.b] : SHORT[s.b]} ${s.n}</a> <span class="g g-${s.g}">${UR() ? GL_UR[s.g] : GL[s.g]}</span>`;
}
async function renderDuas(cat){
  if (!DU){ view.innerHTML = `<p class="muted" style="margin-top:24px">${T("Loading…","لوڈ ہو رہا ہے…")}</p>`; DU = await getJSON("data/duas.json"); }
  const home = `<a data-go="duas">${T("Duas","دعائیں")}</a>`;
  if (!cat){
    let h = `<div class="crumb">${T("Duas","دعائیں")}</div><h2 class="pt">${T("Duas from the Quran and Sunnah","قرآن و سنت کی دعائیں")}</h2>
      <p class="muted">${T("Every dua here is taken word for word from the Quran or a hadith, with its source and grade. Tap a source to read it in full.","یہاں ہر دعا قرآن یا حدیث سے لفظ بہ لفظ لی گئی ہے، ماخذ اور درجے کے ساتھ۔ پوری حدیث پڑھنے کے لیے ماخذ پر ٹیپ کریں۔")}</p><div class="cards">`;
    DU.cats.forEach(c => h += `<button class="card" data-go="duas-${c.id}"><span class="n">${c.items.length}</span><b>${DU_ICON[c.id]||""} ${esc(T(c.en, c.ur))}</b></button>`);
    h += `<button class="card" data-go="duas-umrah"><span class="n">🕋</span><b>${T("How to perform Umrah","عمرہ کا طریقہ")}</b><small>${T("Step by step, for men and women","مرحلہ وار، مردوں اور خواتین کے لیے")}</small></button>`;
    view.innerHTML = h + `</div>`; scrollTo(0,0); return;
  }
  if (cat === "umrah"){
    let h = `<div class="crumb">${home} › ${T("Umrah","عمرہ")}</div><h2 class="pt">${T("How to perform Umrah","عمرہ کا طریقہ")}</h2>
      <p class="muted">${T("Following the way the Prophet ﷺ did it, as most scholars explain it. Where men and women differ, it is shown separately. Small details differ between madhhabs; ask a scholar if unsure.","نبی ﷺ کے طریقے کے مطابق، جیسا کہ اکثر علماء بیان کرتے ہیں۔ جہاں مرد اور عورت میں فرق ہے وہ الگ دکھایا گیا ہے۔ چھوٹی تفصیلات میں مسالک کا فرق ہے؛ شک ہو تو عالم سے پوچھیں۔")}</p>`;
    DU.umrah.forEach(s => {
      h += `<div class="dstep"><h3>${esc(T(s.ten, s.tur))}</h3>${s.ar?`<div class="duar">${esc(s.ar)}</div>`:""}
        ${UR() ? "" : `<p>${esc(s.en)}</p>`}<div class="dur" dir="rtl" lang="ur">${esc(s.ur)}</div>
        ${s.men?`<div class="mw men"><b>${T("Men","مرد")}</b>${UR()?"":`<p>${esc(s.men)}</p>`}<div class="dur" dir="rtl" lang="ur">${esc(s.mur)}</div></div>`:""}
        ${s.wen?`<div class="mw wom"><b>${T("Women","خواتین")}</b>${UR()?"":`<p>${esc(s.wen)}</p>`}<div class="dur" dir="rtl" lang="ur">${esc(s.wur)}</div></div>`:""}
        <div class="dsrc">${T("Sources","ماخذ")}: ${s.refs.map(duSrc).join(" · ")}</div></div>`;
    });
    view.innerHTML = h + `<p class="muted">${T("For rulings, ask a qualified scholar.","مسائل کے لیے کسی مستند عالم سے رجوع کریں۔")}</p>`; applyView(); scrollTo(0,0); return;
  }
  const c = DU.cats.find(x => x.id === cat); if (!c) return renderDuas();
  let h = `<div class="crumb">${home} › ${esc(T(c.en, c.ur))}</div><h2 class="pt">${DU_ICON[c.id]||""} ${esc(T(c.en, c.ur))}</h2>
    <div class="row tg"><button data-tg="ur">Urdu</button><button data-tg="minus">A&minus;</button><button data-tg="plus">A+</button></div>`;
  c.items.forEach(d => {
    h += `<div class="dstep"><h3>${esc(T(d.ten, d.tur))}</h3>${d.ar?`<div class="duar">${esc(d.ar)}</div>`:""}
      ${UR() ? "" : `<p class="dmean">${esc(d.en)}</p>`}${d.ur?`<div class="dur" dir="rtl" lang="ur">${esc(d.ur)}</div>`:""}
      <p class="muted dwhen">${esc(T(d.wen, d.wur))}</p><div class="dsrc">${T("Source","ماخذ")}: ${duSrc(d.src)}</div></div>`;
  });
  view.innerHTML = h + `<p class="muted">${T("Make dua in any language too; these are the words the Prophet ﷺ and the Quran taught.","دعا کسی بھی زبان میں کی جا سکتی ہے؛ یہ وہ الفاظ ہیں جو قرآن اور نبی ﷺ نے سکھائے۔")}</p>`;
  applyView(); scrollTo(0,0);
}

/* ---------- Words + About ---------- */''')
css = """<style>
.dstep{background:var(--soft);border:1px solid var(--line);border-radius:10px;padding:14px;margin:12px 0}
.dstep h3{margin:0 0 8px;font-size:17px;color:var(--main)}
.duar{font-family:Amiri,serif;direction:rtl;text-align:right;font-size:var(--ar-size,26px);line-height:1.9;margin:6px 0 10px;color:#fff8e6}
.dmean{margin:6px 0;font-size:15.5px}
.dur{font-family:Amiri,serif;direction:rtl;text-align:right;font-size:18px;line-height:1.9;color:#f2ecdc;margin:6px 0}
.dwhen{margin:6px 0 4px}
.dsrc{font-size:13.5px;margin-top:6px}.dsrc a{color:var(--main);font-weight:700;text-decoration:none;cursor:pointer}
.mw{border-radius:8px;padding:10px 12px;margin:8px 0;border:1px solid var(--line)}
.mw b{display:block;color:var(--main);margin-bottom:2px}.mw p{margin:2px 0}
.mw.men{background:rgba(90,140,220,.10)}.mw.wom{background:rgba(220,110,170,.10)}
.nour .dur{display:none}.urmode .dur{display:block!important}
.urmode .dstep h3{font-size:20px}.urmode .dur{font-size:20px}
@media(max-width:600px){.dstep{padding:12px}.dur{font-size:17px}}
</style>
"""
rep('<script>\nconst TOPICS_AND_WORDS = true;', css + '<script>\nconst TOPICS_AND_WORDS = true;')
open('template.html', 'w').write(t)
font = base64.b64encode(open('/home/claude/dlfont/x/package/files/amiri-arabic-400-normal.woff2', 'rb').read()).decode()
open('index.html', 'w').write(t.replace('__FONT__', font).replace('const TOPICS_AND_WORDS = true;\n__TOPICS__', open('topics.js').read()))
print('ok')
