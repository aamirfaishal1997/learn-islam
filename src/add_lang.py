import re, base64
t = open('template.html').read()
def rep(a, b, n=1):
    global t
    c = t.count(a); assert c == n, (c, a[:90]); t = t.replace(a, b)

# ---------- header switch ----------
rep('<header><div class="hrow">', '<header><div class="hrow">\n  <div id="langsw" role="group" aria-label="Language"><span>Language / زبان</span><button data-lang="en">English</button><button data-lang="ur">اردو</button></div>')

# ---------- core helpers ----------
rep('function applyView(){\n', r'''let lang = store.get("lang", "en");
const UR = () => lang === "ur", T = (en, ur) => UR() ? ur : en;
const BK_UR = {bukhari:"صحیح بخاری", muslim:"صحیح مسلم", abudawud:"سنن ابو داؤد", tirmidhi:"جامع ترمذی", nasai:"سنن نسائی", ibnmajah:"سنن ابن ماجہ", malik:"مؤطا امام مالک", nawawi:"اربعین نووی", qudsi:"چالیس احادیثِ قدسیہ", dehlawi:"اربعین شاہ ولی اللہ دہلوی"};
const SH_UR = {bukhari:"بخاری", muslim:"مسلم", abudawud:"ابو داؤد", tirmidhi:"ترمذی", nasai:"نسائی", ibnmajah:"ابن ماجہ", malik:"مؤطا مالک", nawawi:"نووی", qudsi:"قدسی", dehlawi:"دہلوی"};
const bn = b => UR() ? (BK_UR[b.id] || b.name) : b.name;
const CAT_UR = {prophets:["انبیائے کرام","حضرت آدم علیہ السلام سے حضرت محمد ﷺ تک"], quran:["قرآن کے قصے","مریم، خضر، ذوالقرنین، اصحابِ کہف، لقمان"], khulafa:["خلفائے راشدین","ابو بکر، عمر، عثمان، علی رضی اللہ عنہم"], people:["صحابہ اور عظیم شخصیات","امہات المومنین، صحابہ، علماء، حکمران اور سپہ سالار"], events:["واقعات اور غزوات","ہجرت، بدر، احد، خندق، فتح مکہ، کربلا اور مزید"], empires:["خلافتیں اور سلطنتیں","اموی، اندلس، عباسی، صلیبی جنگیں، عثمانی، مغل"], unseen:["غیب کی دنیا","فرشتے، جن، شیطان، قبر، حساب، جنت اور جہنم"], endtimes:["آخری زمانہ","قیامت کی نشانیاں، مہدی، دجال، عیسیٰ علیہ السلام کی واپسی، یاجوج ماجوج"], places:["مقامات","جہاں واقعات پیش آئے، نقشے کے ساتھ"]};
const catName = c => UR() ? CAT_UR[c[0]][0] : c[1], catSub = c => UR() ? CAT_UR[c[0]][1] : c[2];
const LAB_UR = {Q:"قرآن سے", H:"صحیح حدیث سے", HH:"حدیث سے (درجہ دیکھیں)", HIS:"تاریخ کی کتابوں سے", DIFF:"علماء کا اختلاف ہے", NC:"تصدیق شدہ نہیں"};
const GL_UR = {sahih:"صحیح", hasan:"حسن", differ:"محدثین کا اختلاف ہے", daif:"ضعیف", none:"درجہ نہیں دیا گیا"};
const SOON = `<div class="empty">اس حصے کا اردو ترجمہ ابھی تیار ہو رہا ہے۔ ان شاء اللہ جلد شامل کر دیا جائے گا۔</div>`;
function yrUr(y){
  y = y.replace(/^About /,"تقریباً ").replace(/ BCE/," قبل مسیح").replace(/ AH/g," ہجری").replace(/ to /g," تا ").replace(/years ago/,"سال پہلے")
       .replace(/^Beginning$/,"ابتدا").replace(/^Ancient times$/,"قدیم زمانہ").replace(/^Early times$/,"ابتدائی زمانہ").replace(/^End of time$/,"آخری زمانہ").replace(/^Date uncertain$/,"تاریخ معلوم نہیں");
  return /[A-Za-z]/.test(y) ? "" : y;
}
const HDR = {en:{h1:'Learn Islam <small>Quran · Hadith · in simple English</small>', ph:"Search: Umar, marriage, Isa, Dajjal, Spain, الصبر", btn:"Search", tabs:{quran:"Quran",hadith:"Hadith",stories:"Stories",places:"Places",timeline:"Timeline",words:"Words",about:"About"}},
             ur:{h1:'اسلام سیکھیں <small>قرآن · حدیث · آسان اردو میں</small>', ph:"تلاش: عمر، نکاح، عیسیٰ، دجال، صبر", btn:"تلاش", tabs:{quran:"قرآن",hadith:"حدیث",stories:"کہانیاں",places:"مقامات",timeline:"تاریخ وار",words:"الفاظ",about:"تعارف"}}};
function applyLang(){
  const d = HDR[lang];
  document.documentElement.lang = lang; document.documentElement.dir = UR() ? "rtl" : "ltr";
  document.body.classList.toggle("urmode", UR());
  document.querySelector("header h1").innerHTML = d.h1; $("#q").placeholder = d.ph; $("#sform button").textContent = d.btn;
  document.querySelectorAll("#tabs button").forEach(b => b.textContent = d.tabs[b.dataset.t]);
  document.querySelectorAll("#langsw button").forEach(b => b.classList.toggle("on", b.dataset.lang === lang));
  const st = document.getElementById("saystop"); if (st) st.textContent = T("■ Stop", "■ روکیں");
}
document.addEventListener("click", e => {
  const b = e.target.closest("[data-lang]"); if (!b || b.dataset.lang === lang) return;
  lang = b.dataset.lang; store.set("lang", lang); applyLang(); setHH(); if (Q) route();
});
function applyView(){
''')
rep('document.body.classList.toggle("nour", !showUr);', 'document.body.classList.toggle("nour", !showUr && !UR());')
rep('<button data-tg="ar">Arabic</button>', '<button data-tg="ar">${T("Arabic","عربی")}</button>', 3)
t = re.sub(r'`Show more \(\$\{([^`]+?)\} left\)`', lambda m: 'T(`Show more (${%s} left)`, `مزید دیکھیں (${%s} باقی)`)' % (m.group(1), m.group(1)), t)
assert t.count('مزید دیکھیں') == 3, t.count('مزید دیکھیں')

# ---------- Quran ----------
rep('${x.n}. ${esc(x.name)} — ${esc(x.t)}${x.simple?" ✓":""}', '${x.n}. ${UR() ? "سورۃ " + x.ar : esc(x.name) + " — " + esc(x.t) + (x.simple?" ✓":"")}')
rep('''<h2>${esc(s.name)} · ${esc(s.t)}</h2>
    <div class="meta">Surah ${n}''', '''${UR() ? `<div class="meta">سورۃ نمبر ${n} · ${s.type==="meccan"?"مکی":"مدنی"} · ${s.total} آیات</div>` : `<h2>${esc(s.name)} · ${esc(s.t)}</h2>
    <div class="meta">Surah ${n}''')
rep('''so far":""}</div>
    ${s.about?''', '''so far":""}</div>`}
    ${s.about && !UR()?''')
rep('${!s.simple?`<div class="pend">', '${!s.simple && !UR()?`<div class="pend">')
rep('h += `<div class="sec">${sec.h?', 'h += `<div class="sec">${sec.h && !UR()?')
rep('&#8249; Previous</button><button data-go="quran-${n===114?1:n+1}">Next &#8250;</button>', '&#8249; ${T("Previous","پچھلی سورۃ")}</button><button data-go="quran-${n===114?1:n+1}">${T("Next","اگلی سورۃ")} &#8250;</button>')
rep('<button data-tg="notes">Notes</button><button data-tg="practice">Practice</button>', '${UR() ? "" : `<button data-tg="notes">Notes</button><button data-tg="practice">Practice</button>`}')

# ---------- Hadith ----------
rep('''  return `<div class="hc"><div class="hh"><b>${esc(book.name)} ${num}</b>${secName?` · ${esc(secName)}`:""}</div>''',
'''  if (UR()){
    const gdu = whole ? `<span class="gd">اس کتاب کی تمام احادیث کو علماء صحیح مانتے ہیں۔</span>` : "";
    return `<div class="hc"><div class="hh"><b>${bn(book)} ${num}</b> · باب ${sec}</div>${ar?`<div class="har arx">${arTxt}</div>`:""}
    ${ur ? `<div class="hur" dir="rtl" lang="ur">${esc(ur)}</div><div class="lis"><button data-say="ur">▶ اردو سنیں</button></div>` : `<div class="hur muted">اس حدیث کا اردو ترجمہ موجود نہیں۔ اوپر عربی متن دیکھیں۔</div>`}
    <div class="gr"><span class="g g-${cat}">${GL_UR[cat]}</span>${gdu}</div></div>`;
  }
  return `<div class="hc"><div class="hh"><b>${esc(book.name)} ${num}</b>${secName?` · ${esc(secName)}`:""}</div>''')
rep('''  let h = `<div class="crumb">Hadith</div><h2 class="pt">Hadith collections</h2>
    <p class="muted">${BOOKS.reduce((a,b)=>a+b.count,0).toLocaleString()} hadith in Arabic and English, with grades. Open a book, or use the search bar to search all of them.</p><div class="list">`;
  BOOKS.forEach(b => h += `<button class="item" data-go="hadith-${b.id}"><b>${esc(b.name)}</b><span>${b.count.toLocaleString()} hadith</span></button>`);''',
'''  const tot = BOOKS.reduce((a,b)=>a+b.count,0).toLocaleString("en");
  let h = T(`<div class="crumb">Hadith</div><h2 class="pt">Hadith collections</h2>
    <p class="muted">${tot} hadith in Arabic and English, with grades. Open a book, or use the search bar to search all of them.</p><div class="list">`,
    `<div class="crumb">حدیث</div><h2 class="pt">حدیث کی کتابیں</h2>
    <p class="muted">${tot} احادیث، درجے کے ساتھ۔ سات کتابوں میں اردو ترجمہ موجود ہے۔ کتاب کھولیں، یا اوپر تلاش کریں۔</p><div class="list">`);
  BOOKS.forEach(b => h += `<button class="item" data-go="hadith-${b.id}"><b>${esc(bn(b))}</b><span>${b.count.toLocaleString("en")} ${T("hadith","احادیث")}${UR() && !b.ur_b ? " · صرف عربی" : ""}</span></button>`);''')
rep('progress(`Loading ${b.name}… ${MB(g)} of ${MB(b.en_b)} MB`', 'progress(T(`Loading ${b.name}… ${MB(g)} of ${MB(b.en_b)} MB`, `کتاب لوڈ ہو رہی ہے… ${MB(g)} / ${MB(b.en_b)} MB`)')
rep('progress(`Loading Arabic text… ${MB(g)} of ${MB(b.ar_b)} MB`', 'progress(T(`Loading Arabic text… ${MB(g)} of ${MB(b.ar_b)} MB`, `عربی متن لوڈ ہو رہا ہے… ${MB(g)} / ${MB(b.ar_b)} MB`)')
rep('if (showUr && b.ur_b) ur = await getJSON(`data/h/${id}-ur.json`, g => progress(`Loading Urdu text… ${MB(g)} of ${MB(b.ur_b)} MB`',
    'if ((showUr || UR()) && b.ur_b) ur = await getJSON(`data/h/${id}-ur.json`, g => progress(T(`Loading Urdu text… ${MB(g)} of ${MB(b.ur_b)} MB`, `اردو ترجمہ لوڈ ہو رہا ہے… ${MB(g)} / ${MB(b.ur_b)} MB`)')
rep('''  let h = `<div class="crumb"><a data-go="hadith">Hadith</a> › ${esc(b.name)}</div><h2 class="pt">${esc(b.name)}</h2>
    <p class="muted">${b.count.toLocaleString()} hadith in ${b.secs.length} books (chapters).</p><div class="list">`;
  b.secs.forEach(([n,name,c]) => h += `<button class="item" data-go="hadith-${id}-${n}"><b>${n?n+". ":""}${esc(name)}</b><span>${c}</span></button>`);''',
'''  let h = `<div class="crumb"><a data-go="hadith">${T("Hadith","حدیث")}</a> › ${esc(bn(b))}</div><h2 class="pt">${esc(bn(b))}</h2>
    <p class="muted">${T(`${b.count.toLocaleString("en")} hadith in ${b.secs.length} books (chapters).`, `${b.count.toLocaleString("en")} احادیث، ${b.secs.length} ابواب میں۔`)}</p><div class="list">`;
  b.secs.forEach(([n,name,c]) => h += `<button class="item" data-go="hadith-${id}-${n}"><b>${UR() ? "باب " + n : (n?n+". ":"") + esc(name)}</b><span>${c}</span></button>`);''')
rep('''  view.innerHTML = `<div class="crumb"><a data-go="hadith">Hadith</a> › <a data-go="hadith-${id}">${esc(b0.name)}</a></div><h2 class="pt">${esc(name||b0.name)}</h2><p class="muted">Loading…</p>`;''',
'''  const title = UR() ? `${bn(b0)} · باب ${sec}` : (name||b0.name);
  view.innerHTML = `<div class="crumb"><a data-go="hadith">${T("Hadith","حدیث")}</a> › <a data-go="hadith-${id}">${esc(bn(b0))}</a></div><h2 class="pt">${esc(title)}</h2><p class="muted">${T("Loading…","لوڈ ہو رہا ہے…")}</p>`;''')
rep('''  view.innerHTML = `<div class="crumb"><a data-go="hadith">Hadith</a> › <a data-go="hadith-${id}">${esc(b.name)}</a></div>
    <h2 class="pt">${esc(name||b.name)}</h2>''', '''  view.innerHTML = `<div class="crumb"><a data-go="hadith">${T("Hadith","حدیث")}</a> › <a data-go="hadith-${id}">${esc(bn(b))}</a></div>
    <h2 class="pt">${esc(title)}</h2>''')
rep('<p class="muted">${idx.length} hadith</p>', '<p class="muted">${idx.length} ${T("hadith","احادیث")}</p>')
rep('''  view.innerHTML = `<div class="crumb"><a data-go="hadith">Hadith</a> › <a data-go="hadith-${b}">${esc(b0.name)}</a></div><p class="muted">Loading…</p>`;''',
'''  view.innerHTML = `<div class="crumb"><a data-go="hadith">${T("Hadith","حدیث")}</a> › <a data-go="hadith-${b}">${esc(bn(b0))}</a></div><p class="muted">${T("Loading…","لوڈ ہو رہا ہے…")}</p>`;''')
rep('`<div class="empty">Hadith ${esc(num)} was not found in this book.</div>`', 'T(`<div class="empty">Hadith ${esc(num)} was not found in this book.</div>`, `<div class="empty">اس کتاب میں حدیث نمبر ${esc(num)} نہیں ملی۔</div>`)')
rep('''`<div class="crumb"><a data-go="hadith">Hadith</a> › <a data-go="hadith-${b}">${esc(b0.name)}</a> › <a data-go="hadith-${b}-${en.h[i][3]}">chapter</a></div>''',
'''`<div class="crumb"><a data-go="hadith">${T("Hadith","حدیث")}</a> › <a data-go="hadith-${b}">${esc(bn(b0))}</a> › <a data-go="hadith-${b}-${en.h[i][3]}">${T("chapter","باب")}</a></div>''')
rep('''`<button class="more" onclick="history.back()">&#8249; Back</button>`''', '''`<button class="more" onclick="history.back()">&#8249; ${T("Back","واپس")}</button>`''')

# ---------- Stories ----------
rep('''function renderStoriesHome(){
  let h =''', '''function renderStoriesHome(){
  if (UR()){
    let h = `<div class="crumb">کہانیاں</div><h2 class="pt">کہانیاں اور تاریخ</h2>
      <p class="muted">صرف سچے واقعات: قرآن، صحیح احادیث اور تاریخ کی کتابوں سے۔ ہر حصے پر لکھا ہے کہ وہ کہاں سے لیا گیا ہے۔</p><div class="cards">`;
    ST.cats.forEach(c => { const n = ST.items.filter(x=>x.cat===c[0] && x.ur).length;
      h += `<button class="card" data-go="${c[0]==="places"?"places":"stories-"+c[0]}"><span class="n">${n}</span><b>${esc(catName(c))}</b><small>${esc(catSub(c))}</small></button>`; });
    view.innerHTML = h + `</div><p class="muted">باقی کہانیوں کا اردو ترجمہ تیار ہو رہا ہے۔</p>`; scrollTo(0,0); return;
  }
  let h =''')
rep('''  let h = `<div class="crumb"><a data-go="stories">Stories</a> › ${esc(c[1])}</div><h2 class="pt">${esc(c[1])}</h2><div class="cards">`;
  ST.items.filter(x=>x.cat===cat).forEach(x =>''', '''  if (UR()){
    const list = ST.items.filter(x=>x.cat===cat && x.ur);
    view.innerHTML = `<div class="crumb"><a data-go="stories">کہانیاں</a> › ${esc(catName(c))}</div><h2 class="pt">${esc(catName(c))}</h2>` +
      (list.length ? `<div class="cards">${list.map(x => `<button class="card" data-go="s-${x.id}"><b>${esc(x.ur.title)}</b><small>${esc(x.ur.tag)}</small></button>`).join("")}</div>` : SOON);
    scrollTo(0,0); return;
  }
  let h = `<div class="crumb"><a data-go="stories">Stories</a> › ${esc(c[1])}</div><h2 class="pt">${esc(c[1])}</h2><div class="cards">`;
  ST.items.filter(x=>x.cat===cat).forEach(x =>''')
rep('''  const c = ST.cats.find(x=>x[0]===e.cat);
  let h = `<div class="ent">''', '''  const c = ST.cats.find(x=>x[0]===e.cat);
  if (UR()) return renderEntryUr(e, c);
  let h = `<div class="ent">''')
rep('''  applyView();
  const qs = e.q.map(''', '''  const qs = e.q.map(''')
rep('''  view.innerHTML = h; scrollTo(0,0);
}
function renderPlaces(){''', '''  view.innerHTML = h; applyView(); scrollTo(0,0);
}
function renderEntryUr(e, c){
  const back = `<a data-go="${e.cat==="places"?"places":"stories-"+e.cat}">${esc(catName(c))}</a>`;
  if (!e.ur){ view.innerHTML = `<div class="crumb"><a data-go="stories">کہانیاں</a> › ${back}</div>` + SOON; scrollTo(0,0); return; }
  let h = `<div class="ent"><div class="crumb"><a data-go="stories">کہانیاں</a> › ${back}</div>
    ${e.ar?`<div class="arn">${esc(e.ar)}</div>`:""}<h2 class="pt urt" style="margin-top:2px">${esc(e.ur.title)}</h2><p class="tag">${esc(e.ur.tag)}</p>
    <div class="lis top"><button data-say="story-ur">▶ اردو میں سنیں</button></div>`;
  e.parts.forEach(([l], i) => { const u = e.ur.parts[i];
    h += `<div class="part">${l.split("/").map(x=>x.trim()).map(x=>`<span class="lab l-${x}">${LAB_UR[x]||""}</span>`).join(" ")}<div class="pur" dir="rtl" lang="ur"><h4>${esc(u[0])}</h4><p>${esc(u[1])}</p></div></div>`; });
  const qs = e.q.map(r => { const [s,v] = r.split(":"); return `<a data-go="quran-${s}" data-verse="${v.split("-")[0]}">سورۃ ${Q.surahs[+s-1].ar} <span dir="ltr">${r}</span></a>`; }).join("");
  const hs = e.h.map(([b,n]) => `<a data-go="hn-${b}-${n}">${SH_UR[b]||b} ${n}</a>`).join("");
  if (qs || hs || e.geo) h += `<div class="src"><h4>ماخذ</h4>${qs?`<div>قرآن: ${qs}</div>`:""}${hs?`<div>حدیث: ${hs}</div>`:""}
    ${e.geo?`<div>مقام: <a href="https://www.google.com/maps/search/?api=1&query=${e.geo[0]},${e.geo[1]}" target="_blank" rel="noopener">نقشے میں کھولیں</a></div>`:""}
    <div class="muted" style="margin-top:4px">"تاریخ کی کتابوں سے" والے حصے ابن ہشام کی سیرت، طبری، ابن کثیر کی البدایہ والنہایہ اور جدید مؤرخین کی کتابوں پر مبنی ہیں۔</div></div>`;
  const rel = (e.see||[]).map(s => item(s)).concat(ST.items.filter(x => x.cat==="places" && (x.see||[]).includes(e.id))).filter(x => x && x.ur);
  if (rel.length) h += `<div class="src"><h4>یہ بھی پڑھیں</h4>${rel.map(x=>`<a data-go="s-${x.id}">${esc(x.ur.title)}</a>`).join("")}</div>`;
  h += `<p class="muted">مسائل یا تفصیلی تفسیر کے لیے کسی مستند عالم سے رجوع کریں۔</p></div>`;
  view.innerHTML = h; applyView(); scrollTo(0,0);
}
function renderPlaces(){''')
rep('''function renderPlaces(){
  let h =''', '''function renderPlaces(){
  if (UR()){
    const list = ST.items.filter(x=>x.cat==="places" && x.ur);
    view.innerHTML = `<div class="crumb">مقامات</div><h2 class="pt">اسلامی تاریخ کے مقامات</h2>` +
      (list.length ? `<div class="cards">${list.map(x => `<button class="card" data-go="s-${x.id}"><b>${esc(x.ur.title)}</b><small>${esc(x.ur.tag)}</small></button>`).join("")}</div>` : SOON);
    scrollTo(0,0); return;
  }
  let h =''')
rep('''function renderTimeline(){
  let h =''', '''function renderTimeline(){
  if (UR()){
    const rows = ST.timeline.filter(r => (item(r[3])||{}).ur);
    view.innerHTML = `<div class="crumb">تاریخ وار</div><h2 class="pt">حضرت آدم علیہ السلام سے آج تک</h2>
      <p class="muted">ابتدائی انبیاء کی تاریخیں معلوم نہیں۔ انہیں قرآن اور علماء کی ترتیب سے دکھایا گیا ہے۔ تفصیل کے لیے کسی بھی سطر پر ٹیپ کریں۔</p>` +
      (rows.length ? `<div class="tl">${rows.map(([_, yr, tx, id]) => `<div class="ti" data-go="s-${id}"><div class="yr">${esc(yrUr(yr))}</div><div class="tx">${esc(item(id).ur.title)}</div></div>`).join("")}</div>` : SOON);
    scrollTo(0,0); return;
  }
  let h =''')

# ---------- Search ----------
rep('''    const head = (e.title+" "+e.tag).toLowerCase(), body = e.parts.map(p=>p[1]+" "+p[2]).join(" ");''',
'''    if (UR() && !e.ur) return [0, e];
    const head = (e.title+" "+e.tag+(e.ur?" "+e.ur.title+" "+e.ur.tag:"")).toLowerCase(), body = e.parts.map(p=>p[1]+" "+p[2]).join(" ") + (e.ur ? " " + e.ur.parts.map(p=>p[0]+" "+p[1]).join(" ") : "");''')
rep('''S = {Qy, stories, quran: quranSearch(Qy), hadith: null, words: GLOSSARY''', '''S = {Qy, stories, quran: quranSearch(Qy), hadith: null, words: UR() ? [] : GLOSSARY''')
rep('''    const hitA = Qy.arRx && Qy.arRx.test(s.s[i]);
    if (hitE || hitA)''', '''    const hitA = Qy.arRx && Qy.arRx.test(s.s[i]);
    const hitU = UR() && isAr(Qy.q) && s.u && s.u[i] && s.u[i].includes(Qy.q);
    if (hitE || hitA || hitU)''')
rep('''  const total = BOOKS.reduce((a,b)=>a+b.en_b+(needAr?b.ar_b:0),0); let done = 0;''',
'''  const needUr = UR();
  const total = BOOKS.reduce((a,b)=>a+b.en_b+(needAr?b.ar_b:0)+(needUr&&b.ur_b?b.ur_b:0),0); let done = 0;''')
rep('''progress(`Searching hadith… loading ${b.name} (${MB(base+g)} of ${MB(total)} MB, first search only)`''',
'''progress(T(`Searching hadith… loading ${b.name} (${MB(base+g)} of ${MB(total)} MB, first search only)`, `احادیث میں تلاش… ${MB(base+g)} / ${MB(total)} MB (صرف پہلی بار)`)''')
rep('''progress(`Loading Arabic hadith text… ${MB(base2+g)} of ${MB(total)} MB`''', '''progress(T(`Loading Arabic hadith text… ${MB(base2+g)} of ${MB(total)} MB`, `عربی متن لوڈ ہو رہا ہے… ${MB(base2+g)} / ${MB(total)} MB`)''')
rep('''    if (st !== S) return;
    en.h.forEach((r,i) => {
      let hit = false;''', '''    let urd = null;
    if (needUr && b.ur_b){
      const base3 = done;
      urd = await getJSON(`data/h/${b.id}-ur.json`, g => progress(`اردو ترجمہ لوڈ ہو رہا ہے… ${MB(base3+g)} / ${MB(total)} MB`, (base3+g)/total));
      done += b.ur_b;
    }
    if (st !== S) return;
    en.h.forEach((r,i) => {
      let hit = false;
      if (urd && isAr(Qy.q) && urd.h[i] && urd.h[i][1] && urd.h[i][1].includes(Qy.q)) hit = true;''')
rep('''  let h = `<div class="crumb">Search</div><h2 class="pt">Results for “${esc(Qy.q)}”</h2>`;
  if (Qy.topics.length)''', '''  let h = T(`<div class="crumb">Search</div><h2 class="pt">Results for “${esc(Qy.q)}”</h2>`, `<div class="crumb">تلاش</div><h2 class="pt">“${esc(Qy.q)}” کے نتائج</h2>`);
  if (Qy.topics.length && !UR())''')
rep('''${["stories","quran","hadith","words"].map(t=>`<button data-st="${t}" class="${S.tab===t?"on":""}">${t==="words"?"Words":t[0].toUpperCase()+t.slice(1)} (${cnt[t]})</button>`).join("")}''',
'''${(UR()?["stories","quran","hadith"]:["stories","quran","hadith","words"]).map(t=>`<button data-st="${t}" class="${S.tab===t?"on":""}">${UR()?{stories:"کہانیاں",quran:"قرآن",hadith:"حدیث"}[t]:t==="words"?"Words":t[0].toUpperCase()+t.slice(1)} (${cnt[t]})</button>`).join("")}''')
rep('''      return `<button class="card" data-go="s-${x.id}"><b>${esc(x.title)}</b><small>${esc(c[1])} · ${esc(x.tag)}</small></button>`; }''',
'''      return UR() ? `<button class="card" data-go="s-${x.id}"><b>${esc(x.ur.title)}</b><small>${esc(catName(c))} · ${esc(x.ur.tag)}</small></button>`
        : `<button class="card" data-go="s-${x.id}"><b>${esc(x.title)}</b><small>${esc(c[1])} · ${esc(x.tag)}</small></button>`; }''')
rep('''`<p class="muted">Found in ${S.quran.length} verses. Tap a verse to open it in its full passage.</p>`''',
'''T(`<p class="muted">Found in ${S.quran.length} verses. Tap a verse to open it in its full passage.</p>`, `<p class="muted">${S.quran.length} آیات میں ملا۔ پورا حصہ پڑھنے کے لیے آیت پر ٹیپ کریں۔</p>`)''')
rep('''<div class="ref">${esc(s.name)} ${n}:${v}${s.simple?" · simple meaning available":""}</div>
            <div class="arx">${s.v[v-1]}</div><div class="t">${hl(s.p[v-1])}</div></div>`; }''',
'''<div class="ref">${UR() ? `سورۃ ${s.ar} <span dir="ltr">${n}:${v}</span>` : `${esc(s.name)} ${n}:${v}${s.simple?" · simple meaning available":""}`}</div>
            <div class="arx">${s.v[v-1]}</div>${UR() ? `<div class="t ur" dir="rtl" lang="ur">${esc((s.u||[])[v-1]||"")}</div>` : `<div class="t">${hl(s.p[v-1])}</div>`}</div>`; }''')
rep('''res.insertAdjacentHTML("beforeend", `<p class="muted">Quran results use the English''', '''if (!UR()) res.insertAdjacentHTML("beforeend", `<p class="muted">Quran results use the English''')
rep('''${[["all","All grades"],["sh","Sahih + Hasan"],["sahih","Sahih only"]].map(''', '''${(UR()?[["all","تمام درجے"],["sh","صحیح + حسن"],["sahih","صرف صحیح"]]:[["all","All grades"],["sh","Sahih + Hasan"],["sahih","Sahih only"]]).map(''')
rep('''<button data-bf="all" class="${S.bFilter==="all"?"on":""}">All books</button>${BOOKS.map(b=>`<button data-bf="${b.id}" class="${S.bFilter===b.id?"on":""}">${esc(b.name.replace(/^(Sahih|Sunan|Jami) (al |an |At )?/i,""))}</button>`).join("")}''',
'''<button data-bf="all" class="${S.bFilter==="all"?"on":""}">${T("All books","تمام کتابیں")}</button>${BOOKS.map(b=>`<button data-bf="${b.id}" class="${S.bFilter===b.id?"on":""}">${UR() ? SH_UR[b.id] : esc(b.name.replace(/^(Sahih|Sunan|Jami) (al |an |At )?/i,""))}</button>`).join("")}''')
rep('''`<p class="muted">Searching all hadith books. The first search downloads them (about 18 MB), after that it is instant.</p>`''',
'''T(`<p class="muted">Searching all hadith books. The first search downloads them (about 18 MB), after that it is instant.</p>`, `<p class="muted">تمام کتابوں میں تلاش ہو رہی ہے۔ پہلی بار کتابیں ڈاؤن لوڈ ہوتی ہیں، اس کے بعد تلاش فوراً ہو گی۔</p>`)''')
rep('''ur = showUr && cache[`data/h/${id}-ur.json`];''', '''ur = (showUr || UR()) && cache[`data/h/${id}-ur.json`];''')
rep('''function noResults(){
''', '''function noResults(){
  if (UR()) return `<div class="empty">“${esc(S.Qy.q)}” کے لیے یہاں کچھ نہیں ملا۔ کوئی اور لفظ یا عربی/اردو املا آزمائیں۔</div>`;
''')

# ---------- Words + About ----------
rep('''function renderWords(){
''', '''function renderWords(){
  if (UR()){ view.innerHTML = `<div class="crumb">الفاظ</div><h2 class="pt">اہم الفاظ آسان زبان میں</h2>` + SOON; scrollTo(0,0); return; }
''')
rep('''function renderAbout(){
''', '''function renderAbout(){
  if (UR()){ view.innerHTML = `<div class="about"><div class="crumb">تعارف</div><h2 class="pt">اس ایپ اور اس کے ماخذ کے بارے میں</h2>
  <p>یہ ایپ ہر اس شخص کے لیے ہے جو اسلام کو اس کے اصل ماخذ سے سمجھنا چاہتا ہے۔ اس میں قرآن، احادیث، سچی کہانیاں، مقامات اور تاریخ وار فہرست ہے، اور سب ایک تلاش سے جڑے ہیں۔</p>
  <h3>قرآن</h3><ul><li><b>عربی متن:</b> معیاری عثمانی رسم الخط۔</li><li><b>اردو ترجمہ:</b> مولانا محمد جوناگڑھی۔</li></ul>
  <h3>حدیث</h3><ul><li>دس کتابوں کا عربی متن، اور سات کتابوں کا اردو ترجمہ، ہر حدیث کے درجے کے ساتھ۔</li>
  <li>صحیح بخاری اور صحیح مسلم کی تمام احادیث صحیح مانی جاتی ہیں۔ باقی کتابوں کے درجے علامہ البانی، زبیر علی زئی اور شعیب الارناؤط جیسے محدثین سے ہیں۔ ضعیف احادیث چھپائی نہیں گئیں، ان پر واضح لکھا ہے۔</li>
  <li>حدیث نمبر اس ڈیٹا سیٹ کے مطابق ہیں۔ صحیح مسلم کے نمبر عام نمبروں سے مختلف ہو سکتے ہیں۔</li></ul>
  <h3>کہانیاں</h3><ul><li>صرف حقیقی واقعات۔ ہر حصے پر لکھا ہے کہ وہ قرآن، صحیح حدیث، دوسری حدیث یا تاریخ کی کتابوں سے ہے، یا علماء کا اختلاف ہے، یا تصدیق شدہ نہیں۔</li>
  <li>کہانیوں کا اردو ترجمہ مرحلہ وار شامل کیا جا رہا ہے۔</li></ul>
  <h3>ضروری بات</h3><p>کہانیوں کا اردو متن اور آسان معانی AI کی مدد سے لکھے گئے ہیں اور ان میں غلطی ہو سکتی ہے۔ مسائل، تفسیر یا کسی شک کی صورت میں کسی مستند عالم سے رجوع کریں۔</p></div>`; scrollTo(0,0); return; }
''')

# ---------- startup + misc ----------
rep('''  setHH(); applyView();
  try{''', '''  applyLang(); setHH(); applyView();
  try{''')
rep('''progress(`Loading the Quran… ${MB(g)} MB`''', '''progress(T(`Loading the Quran… ${MB(g)} MB`, `قرآن لوڈ ہو رہا ہے… ${MB(g)} MB`)''')
rep('''`<div class="empty">The app's data could not load. Check your connection and reload the page.<br>''', '''`<div class="empty">${T("The app's data could not load. Check your connection and reload the page.","ایپ کا ڈیٹا لوڈ نہیں ہو سکا۔ انٹرنیٹ چیک کر کے صفحہ دوبارہ کھولیں۔")}<br>''')
rep('''[...ent.querySelectorAll('.urhead b, .pur')]''', '''[...ent.querySelectorAll('.urhead b, h2.urt, .pur')]''')

css = """<style>
#langsw{display:flex;gap:6px;align-items:center;justify-content:flex-end;font-size:12px;color:var(--muted);margin:0 0 4px}
#langsw span{font-family:Amiri,serif;font-size:13px}
#langsw button{font-size:13px;padding:2px 12px;min-height:28px;border-radius:14px}
#langsw button.on{background:var(--main);color:#0a1026;border-color:var(--main);font-weight:700}
#langsw button[data-lang="ur"]{font-family:Amiri,serif;font-size:15px}
.urmode header h1,.urmode #tabs button,.urmode #sform,.urmode main,.urmode #saybar{font-family:Amiri,serif}
.urmode main{line-height:1.8}
.urmode .crumb,.urmode .muted,.urmode .card small,.urmode .item span{font-size:15.5px}
.urmode h2.pt{font-size:25px;line-height:1.6}
.urmode .card b,.urmode .item b{font-size:18px}
.urmode .ent .pur{border-top:0;margin-top:2px;padding-top:0}
.urmode .hc .hur{font-size:19px;line-height:1.9}
.urmode .qr .t{font-size:17px}
.urmode .src a{margin-left:8px}
</style>
"""
rep('<script>\nconst TOPICS_AND_WORDS = true;', css + '<script>\nconst TOPICS_AND_WORDS = true;')
open('template.html','w').write(t)
font = base64.b64encode(open('/home/claude/dlfont/x/package/files/amiri-arabic-400-normal.woff2','rb').read()).decode()
open('index.html','w').write(t.replace('__FONT__', font).replace('const TOPICS_AND_WORDS = true;\n__TOPICS__', open('topics.js').read()))
print("ok")
