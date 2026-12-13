import base64
t = open('template.html').read()
def rep(a, b, n=1):
    global t
    c = t.count(a); assert c == n, (c, a[:80]); t = t.replace(a, b)

# ---------- header buttons ----------
rep('<button id="backbtn" type="button" hidden>&#8249; Back</button>',
    '<button id="backbtn" type="button" hidden>&#8249; Back</button><button id="homebtn" type="button" data-go="home" aria-label="Home">🏠</button><button id="refbtn" type="button" aria-label="Refresh">⟳</button><span class="sp"></span>')

# ---------- routing: home is the default page ----------
rep('''  const h = location.hash.slice(1) || "quran-" + store.get("surah", 1);''', '''  const h = location.hash.slice(1) || "home";''')
rep('''  if (tab === "quran"){ const n''', '''  if (tab === "home") renderHome();
  else if (tab === "quran"){ const n''')
rep('''const TOP = new Set(["quran",''', '''const TOP = new Set(["home","quran",''')

# ---------- Quran: resume + bookmark per passage ----------
rep('''  if (pendingVerse){
    const el = document.getElementById("v"+pendingVerse); pendingVerse = null;
    if (el){ el.classList.add("flash");''', '''  let quiet = false;
  if (!pendingVerse){ const p = store.get("pos_q", null); if (p && p.n === n && p.v > 1){ pendingVerse = p.v; quiet = true; } }
  if (pendingVerse){
    const el = document.getElementById("v"+pendingVerse); pendingVerse = null;
    if (el){ if (!quiet) el.classList.add("flash");''')
rep('''    const lis = `<div class="lis"><button data-say="en">▶ Listen</button>${ur?'<button data-say="ur">▶ اردو سنیں</button>':''}</div>`;''',
    '''    const lis = `<div class="lis"><button data-say="en">▶ Listen</button>${ur?'<button data-say="ur">▶ اردو سنیں</button>':''}${bmBtn("quran-"+n, sec.a, `${s.name} ${n}:${sec.a}`, `سورۃ ${s.ar} ${n}:${sec.a}`)}</div>`;''')
# ---------- Hadith card bookmark ----------
rep('''    return `<div class="hc"><div class="hh"><b>${bn(book)} ${num}</b> · باب ${sec}</div>''',
    '''    return `<div class="hc"><div class="hh"><b>${bn(book)} ${num}</b> · باب ${sec}${bmBtn(`hn-${book.id}-${num}`, 0, `${book.name} ${num}`, `${BK_UR[book.id]||book.name} ${num}`)}</div>''')
rep('''  return `<div class="hc"><div class="hh"><b>${esc(book.name)} ${num}</b>${secName?` · ${esc(secName)}`:""}</div>''',
    '''  return `<div class="hc"><div class="hh"><b>${esc(book.name)} ${num}</b>${secName?` · ${esc(secName)}`:""}${bmBtn(`hn-${book.id}-${num}`, 0, `${book.name} ${num}`, `${BK_UR[book.id]||book.name} ${num}`)}</div>''')
# ---------- Story bookmark (both languages) ----------
rep('''    <div class="lis top"><button data-say="story-ur">▶ اردو میں سنیں</button></div>`;
  e.parts.forEach(([l], i) =>''', '''    <div class="lis top"><button data-say="story-ur">▶ اردو میں سنیں</button>${bmBtn("s-"+e.id, 0, e.title, e.ur.title)}</div>`;
  e.parts.forEach(([l], i) =>''')
rep('''<div class="row tg utg"><button data-tg="ur">Urdu</button></div><div class="lis top"><button data-say="story-ur">▶ اردو میں سنیں</button></div>`;''',
    '''<div class="row tg utg"><button data-tg="ur">Urdu</button></div><div class="lis top"><button data-say="story-ur">▶ اردو میں سنیں</button>${bmBtn("s-"+e.id, 0, e.title, e.ur.title)}</div>`;''')

svg = {
 "makkah": '''<svg viewBox="0 0 320 200" aria-hidden="true"><defs><linearGradient id="sk1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1233"/><stop offset="1" stop-color="#3a2d5c"/></linearGradient></defs><rect width="320" height="200" fill="url(#sk1)"/><circle cx="262" cy="34" r="12" fill="#f6e7b8"/><circle cx="267" cy="31" r="11" fill="#1a1d44"/><rect x="146" y="22" width="28" height="92" fill="#4a4566"/><circle cx="160" cy="50" r="9" fill="#e9c97c"/><path d="M150 22 L160 2 L170 22Z" fill="#e9c97c"/><g fill="#efe6cf"><rect x="22" y="58" width="7" height="72"/><rect x="58" y="70" width="7" height="60"/><rect x="255" y="70" width="7" height="60"/><rect x="291" y="58" width="7" height="72"/><path d="M20 58 L25.5 44 L31 58Z M56 70 L61.5 57 L67 70Z M253 70 L258.5 57 L264 70Z M289 58 L294.5 44 L300 58Z"/></g><rect x="0" y="118" width="320" height="82" fill="#d9d0b8"/><g fill="#b9ad90">''' + "".join(f'<path d="M{x} 136 a9 9 0 0 1 18 0 v-12 h-18z"/>' for x in range(4, 320, 24)) + '''</g><ellipse cx="160" cy="176" rx="130" ry="22" fill="#f3efe4"/><polygon points="128,132 170,126 200,134 200,178 170,186 128,178" fill="#0d0d0d"/><polygon points="170,126 200,134 200,178 170,186" fill="#1d1d1d"/><polygon points="128,142 170,136 170,142 128,148" fill="#c9a227"/><polygon points="170,136 200,143 200,149 170,142" fill="#a8861c"/><rect x="150" y="160" width="9" height="18" fill="#c9a227"/></svg>''',
 "madinah": '''<svg viewBox="0 0 320 200" aria-hidden="true"><defs><linearGradient id="sk2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1a3d"/><stop offset="1" stop-color="#2d4466"/></linearGradient></defs><rect width="320" height="200" fill="url(#sk2)"/><g fill="#f2ead6"><rect x="40" y="44" width="10" height="110"/><rect x="270" y="44" width="10" height="110"/><rect x="92" y="70" width="8" height="84"/><rect x="220" y="70" width="8" height="84"/><path d="M38 44 L45 24 L52 44Z M268 44 L275 24 L282 44Z M90 70 L96 54 L102 70Z M218 70 L224 54 L230 70Z"/></g><rect x="0" y="140" width="320" height="60" fill="#e8e0cc"/><g fill="#cbbf9f">''' + "".join(f'<path d="M{x} 160 a8 8 0 0 1 16 0 v-10 h-16z"/>' for x in range(6, 320, 22)) + '''</g><rect x="130" y="112" width="60" height="30" fill="#e8e0cc"/><path d="M128 114 Q160 54 192 114Z" fill="#1f8a4c"/><path d="M140 114 Q160 72 180 114Z" fill="#27a35c" opacity=".6"/><rect x="158" y="56" width="4" height="12" fill="#e9c97c"/><circle cx="160" cy="54" r="3" fill="#e9c97c"/></svg>''',
 "aqsa": '''<svg viewBox="0 0 320 200" aria-hidden="true"><defs><linearGradient id="sk3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b2550"/><stop offset="1" stop-color="#c98a5a"/></linearGradient></defs><rect width="320" height="200" fill="url(#sk3)"/><g fill="#22452e"><path d="M40 160 q8-60 16 0z M66 160 q7-48 14 0z M250 160 q8-56 16 0z M276 160 q6-40 12 0z"/></g><rect x="0" y="156" width="320" height="44" fill="#d8c7a2"/><rect x="104" y="108" width="112" height="50" fill="#2e6fa8"/><g fill="#7fb3dc">''' + "".join(f'<rect x="{x}" y="116" width="8" height="14" rx="4"/>' for x in range(112, 212, 14)) + '''</g><rect x="104" y="138" width="112" height="4" fill="#e9d9a8"/><rect x="132" y="96" width="56" height="14" fill="#2a5f90"/><path d="M128 98 Q160 30 192 98Z" fill="#e2b63e"/><path d="M144 96 Q160 52 176 96Z" fill="#f4d572" opacity=".55"/><rect x="159" y="46" width="2" height="10" fill="#e2b63e"/></svg>''',
 "safa": '''<svg viewBox="0 0 320 200" aria-hidden="true"><rect width="320" height="200" fill="#efe9db"/><polygon points="0,200 320,200 196,96 124,96" fill="#f8f6f0"/><polygon points="0,0 124,96 124,0" fill="#e2d9c3"/><polygon points="320,0 196,96 196,0" fill="#e2d9c3"/><rect x="124" y="20" width="72" height="76" fill="#d6caae"/><g fill="none" stroke="#bfae86" stroke-width="3"><path d="M10 120 Q40 40 70 72"/><path d="M310 120 Q280 40 250 72"/><path d="M60 92 Q80 52 100 78"/><path d="M260 92 Q240 52 220 78"/><path d="M104 96 Q118 66 130 86"/><path d="M216 96 Q202 66 190 86"/></g><g fill="#2fbf6a"><rect x="30" y="34" width="34" height="6" rx="3"/><rect x="256" y="34" width="34" height="6" rx="3"/><rect x="94" y="62" width="20" height="4" rx="2"/><rect x="206" y="62" width="20" height="4" rx="2"/></g><polygon points="140,96 180,96 172,84 148,84" fill="#a99572"/><g fill="#5a5a6a" opacity=".55"><circle cx="150" cy="150" r="5"/><rect x="146" y="155" width="8" height="18" rx="3"/><circle cx="178" cy="132" r="4"/><rect x="175" y="136" width="6" height="14" rx="2"/></g></svg>''',
}
slides_js = "const SLIDES = [" + ",".join(f'["{k}",`{v}`]' for k, v in svg.items()) + "];"

home_js = r'''
/* ---------- Home, bookmarks, reading position ---------- */
SLIDES_PLACEHOLDER
const SLIDE_CAP = {makkah:["Masjid al-Haram, Makkah","مسجد الحرام، مکہ مکرمہ"], madinah:["Masjid an-Nabawi, Madinah","مسجد نبوی، مدینہ منورہ"], aqsa:["Al-Aqsa, Jerusalem","مسجد اقصیٰ، بیت المقدس"], safa:["Safa and Marwa","صفا اور مروہ"]};
const bms = () => store.get("bms", []);
function bmBtn(h, v, l, lu){
  const on = bms().some(b => b.h === h && (b.v||0) === (v||0));
  return `<button class="bm ${on?"on":""}" data-bmh="${esc(h)}" data-bmv="${v||0}" data-bml="${esc(l)}" data-bmlu="${esc(lu||l)}" title="Bookmark">${on?"🔖":"🏷️"}</button>`;
}
document.addEventListener("click", e => {
  const b = e.target.closest("[data-bmh]"); if (!b) return;
  e.stopPropagation();
  let list = bms(); const h = b.dataset.bmh, v = +b.dataset.bmv;
  const i = list.findIndex(x => x.h === h && (x.v||0) === v);
  if (i >= 0) list.splice(i, 1); else list.unshift({h, v, l: b.dataset.bml, lu: b.dataset.bmlu, ts: Date.now()});
  store.set("bms", list.slice(0, 100));
  const on = i < 0; b.classList.toggle("on", on); b.textContent = on ? "🔖" : "🏷️";
  toast(on ? T("Bookmarked","بک مارک ہو گیا") : T("Bookmark removed","بک مارک ہٹا دیا"));
  if ((location.hash.slice(1)||"home") === "home") renderHome();
}, true);
function toast(msg){ let el = document.getElementById("toast"); if (!el){ el = document.createElement("div"); el.id = "toast"; document.body.appendChild(el); }
  el.textContent = msg; el.classList.add("on"); clearTimeout(el._t); el._t = setTimeout(() => el.classList.remove("on"), 1600); }
// remember the reading place
let posT = null;
addEventListener("scroll", () => { clearTimeout(posT); posT = setTimeout(savePos, 600); }, {passive: true});
function savePos(){
  const h = location.hash.slice(1) || "home", p = h.split("-"), tab = p[0];
  if (tab === "quran"){
    const n = +p[1] || store.get("surah", 1), top = document.querySelector("header").getBoundingClientRect().bottom + 8;
    let v = 1; for (const el of document.querySelectorAll(".vs")){ if (el.getBoundingClientRect().bottom > top){ v = +el.id.slice(1); break; } }
    store.set("pos_q", {n, v, ts: Date.now()});
  } else if (tab === "s"){ const e = item(h.slice(2)); if (e) store.set("pos_s", {h, y: scrollY, l: e.title, lu: e.ur ? e.ur.title : e.title, ts: Date.now()}); }
  else if ((tab === "hadith" && p.length === 3) || tab === "hn"){ const t2 = (document.querySelector("#view h2.pt") || {}).textContent || h; store.set("pos_h", {h, y: scrollY, l: t2, lu: t2, ts: Date.now()}); }
}
let wantY = null;
function goResume(h, y){ wantY = y; location.hash = h; [250, 900, 2000, 3500, 6000].forEach(ms => setTimeout(() => { if (wantY != null && document.body.scrollHeight > wantY + 200){ scrollTo(0, wantY); if (ms >= 900) wantY = null; } }, ms)); }
document.addEventListener("click", e => { const r = e.target.closest("[data-resume]"); if (!r) return; e.preventDefault(); goResume(r.dataset.resume, +r.dataset.y || 0); });
let slideT = null;
function renderHome(){
  const q = store.get("pos_q", null), s = store.get("pos_s", null), hh = store.get("pos_h", null), list = bms();
  let h = `<div class="gate"><div class="gate-top">۞</div><div class="gate-arch"><div class="slides">${SLIDES.map(([k, svg], i) => `<figure class="slide${i?"":" on"}">${svg}<figcaption>${T(SLIDE_CAP[k][0], SLIDE_CAP[k][1])}</figcaption></figure>`).join("")}</div></div>
    <div class="dots">${SLIDES.map((_, i) => `<span class="${i?"":"on"}"></span>`).join("")}</div></div>
    <div class="bism">بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ</div>
    <p class="hsub">${T("Learn Islam from the Quran, the Sunnah and true history, in simple words.","قرآن، سنت اور سچی تاریخ سے اسلام سیکھیں، آسان الفاظ میں۔")}</p>`;
  const cont = [];
  if (q){ const su = Q.surahs[q.n-1]; cont.push(`<a class="cont" href="#" data-go="quran-${q.n}" data-verse="${q.v}"><span>📖</span><div><b>${T("Continue the Quran","قرآن جاری رکھیں")}</b><small>${UR() ? `سورۃ ${su.ar} · آیت ${q.v}` : `${esc(su.name)} · verse ${q.v}`}</small></div></a>`); }
  if (s) cont.push(`<a class="cont" href="#" data-resume="${esc(s.h)}" data-y="${s.y}"><span>📜</span><div><b>${T("Continue the story","کہانی جاری رکھیں")}</b><small>${esc(T(s.l, s.lu))}</small></div></a>`);
  if (hh) cont.push(`<a class="cont" href="#" data-resume="${esc(hh.h)}" data-y="${hh.y}"><span>📚</span><div><b>${T("Continue hadith","حدیث جاری رکھیں")}</b><small>${esc(T(hh.l, hh.lu))}</small></div></a>`);
  if (cont.length) h += `<h3 class="hh3">${T("Continue reading","پڑھنا جاری رکھیں")}</h3><div class="conts">${cont.join("")}</div>`;
  h += `<h3 class="hh3">🔖 ${T("My bookmarks","میرے بک مارکس")}</h3>`;
  h += list.length ? `<div class="bmlist">${list.slice(0, 30).map(b => `<div class="bmi"><a href="#" data-go="${esc(b.h)}" ${b.v?`data-verse="${b.v}"`:""}>${esc(T(b.l, b.lu))}</a><button data-bmh="${esc(b.h)}" data-bmv="${b.v||0}" data-bml="${esc(b.l)}" data-bmlu="${esc(b.lu)}" class="x" aria-label="Remove">✕</button></div>`).join("")}</div>`
    : `<p class="muted">${T("Tap 🏷️ on any Quran passage, hadith or story to save it here.","کسی بھی آیت، حدیث یا کہانی پر 🏷️ دبائیں، وہ یہاں محفوظ ہو جائے گی۔")}</p>`;
  const tiles = [["quran-"+store.get("surah",1),"📖",T("Quran","قرآن")],["hadith","📚",T("Hadith","حدیث")],["stories","📜",T("Stories","کہانیاں")],["duas","🤲",T("Duas","دعائیں")],["umrah","🕋",T("Umrah","عمرہ")],["places","🗺️",T("Places","مقامات")]];
  h += `<h3 class="hh3">${T("Explore","دیکھیں")}</h3><div class="tiles">${tiles.map(([g,i,l]) => `<button data-go="${g}"><span>${i}</span>${l}</button>`).join("")}</div>
    <p class="muted" style="text-align:center;margin-top:14px">${T("Pictures are simple drawings of the holy places.","تصاویر مقدس مقامات کی سادہ ڈرائنگ ہیں۔")}</p>`;
  view.innerHTML = h; scrollTo(0, 0);
  clearInterval(slideT); let k = 0;
  slideT = setInterval(() => { const sl = document.querySelectorAll(".gate .slide"), dt = document.querySelectorAll(".gate .dots span"); if (!sl.length){ clearInterval(slideT); return; }
    sl[k].classList.remove("on"); dt[k].classList.remove("on"); k = (k + 1) % sl.length; sl[k].classList.add("on"); dt[k].classList.add("on"); }, 4000);
}
document.getElementById("refbtn").addEventListener("click", () => location.reload());
'''.replace("SLIDES_PLACEHOLDER", slides_js)
rep('/* ---------- Back button ---------- */', home_js + '\n/* ---------- Back button ---------- */')

css = """<style>
#langsw .sp{flex:1}
#homebtn,#refbtn{font-size:15px;padding:2px 9px;min-height:30px;border-radius:15px}
#backbtn{margin-right:0}html[dir=rtl] #backbtn{margin-left:0}
.gate{position:relative;margin:14px auto 6px;max-width:460px;padding:14px 14px 10px;border-radius:200px 200px 18px 18px;background:linear-gradient(160deg,#3a2c10,#1a1530 60%,#3a2c10);border:2px solid #c9a227;box-shadow:0 0 0 6px rgba(201,162,39,.15),0 10px 30px rgba(0,0,0,.5)}
.gate-top{position:absolute;top:-16px;left:50%;transform:translateX(-50%);font-size:26px;color:#e9c97c;background:#141030;border-radius:50%;width:34px;height:34px;line-height:34px;text-align:center;border:1px solid #c9a227}
.gate-arch{border-radius:190px 190px 10px 10px;overflow:hidden;border:2px solid rgba(233,201,124,.7);position:relative;aspect-ratio:320/230;background:#0a1233}
.slides{position:absolute;inset:0}.slide{position:absolute;inset:0;margin:0;opacity:0;transition:opacity 1.2s}.slide.on{opacity:1}
.slide svg{width:100%;height:87%;display:block}
.slide figcaption{height:13%;display:flex;align-items:center;justify-content:center;background:rgba(10,12,35,.9);color:#f3dfb0;font-size:14px}
.urmode .slide figcaption{font-size:16px}
.dots{display:flex;justify-content:center;gap:6px;margin-top:8px}.dots span{width:7px;height:7px;border-radius:50%;background:rgba(233,201,124,.35)}.dots span.on{background:#e9c97c}
.bism{font-family:Amiri,serif;text-align:center;font-size:26px;color:#f3dfb0;margin:12px 0 2px}
.hsub{text-align:center;color:var(--muted);margin:0 0 6px}
.hh3{margin:18px 0 8px;font-size:17px;color:var(--main)}
.conts{display:grid;gap:8px}.cont{display:flex;gap:10px;align-items:center;padding:10px 12px;border:1px solid var(--line);border-radius:10px;background:var(--soft);text-decoration:none;color:inherit}
.cont span{font-size:22px}.cont b{display:block}.cont small{color:var(--muted)}
.bmlist{display:grid;gap:6px}.bmi{display:flex;align-items:center;gap:8px;padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:var(--soft)}
.bmi a{flex:1;color:inherit;text-decoration:none}.bmi .x{padding:2px 8px;min-height:26px;font-size:12px}
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.tiles button{display:flex;flex-direction:column;align-items:center;gap:4px;padding:12px 4px;border-radius:12px;font-size:14px}.tiles span{font-size:24px}
.bm{background:none;border:1px solid var(--line);padding:2px 8px;min-height:30px;border-radius:15px;font-size:15px;margin-inline-start:auto}
.hh .bm{float:right;margin-top:-4px}html[dir=rtl] .hh .bm{float:left}
.bm.on{border-color:var(--main);background:rgba(230,190,110,.15)}
#toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%) translateY(20px);opacity:0;background:#e9c97c;color:#0a1026;padding:8px 16px;border-radius:20px;font-weight:700;transition:.3s;z-index:99;pointer-events:none}
#toast.on{opacity:1;transform:translateX(-50%) translateY(0)}
</style>
"""
rep('<script>\nconst TOPICS_AND_WORDS = true;', css + '<script>\nconst TOPICS_AND_WORDS = true;')
open('template.html', 'w').write(t)
font = base64.b64encode(open('/home/claude/dlfont/x/package/files/amiri-arabic-400-normal.woff2', 'rb').read()).decode()
open('index.html', 'w').write(t.replace('__FONT__', font).replace('const TOPICS_AND_WORDS = true;\n__TOPICS__', open('topics.js').read()))
print('ok')
