import base64
t = open('template.html').read()
def rep(a, b, n=1):
    global t
    c = t.count(a); assert c == n, (c, a[:80]); t = t.replace(a, b)

# ---- query: describe-mode words ----
rep('''  return {q, topics, enRx, arRx, terms: [...en].map(x=>x.replace("*","…")).concat([...ar])};
}''', '''  const Qy = {q, topics, enRx, arRx, terms: [...en].map(x=>x.replace("*","…")).concat([...ar])};
  if (!isAr(q)) describeWords(Qy, ql);
  return Qy;
}
const STOP = new Set("a an the and or but of to in on for with about from by at as into than then so if is was were be been being are am do did does done has have had having that this these those who whom whose which what when where why how he she they them his her their it its i me my we our us you your there here said say says saying told tell narrated narrates narration reported someone somebody something anything thing things one some any all very just also only not no can could would should will shall may might must hadith ahadith prophet messenger allah apostle pbuh saw peace upon him story remember heard read where somewhere".split(" "));
function stem(w){
  if (/^\\d+$/.test(w)) return w;
  let s = w.replace(/'s$/, "");
  for (const suf of ["ingly","ness","ment","ance","ence","fully","ful","ing","ion","ies","ied","ed","es","ly","en","s"]){
    if (s.endsWith(suf) && s.length - suf.length >= 4){ s = s.slice(0, -suf.length); break; }
  }
  if (s.endsWith("e") && s.length >= 5) s = s.slice(0, -1);
  return s;
}
function describeWords(Qy, ql){
  const toks = [...new Set(ql.split(/[^a-z0-9']+/).filter(w => w && !STOP.has(w) && (w.length >= 3 || /^\\d+$/.test(w))))];
  if (toks.length < 2) return;
  Qy.words = toks.slice(0, 10).map(w => {
    const alts = [/^\\d+$/.test(w) ? w : reEsc(stem(w)) + "[a-z'-]*"];
    TOPICS.filter(tp => tp.en.some(e => e.replace("*","") === w)).forEach(tp => tp.en.slice(0, 12).forEach(e => alts.push(e.endsWith("*") ? reEsc(e.slice(0,-1)) + "[a-z'-]*" : reEsc(e) + "(?:s|es|'s)?")));
    return new RegExp("\\\\b(?:" + alts.join("|") + ")\\\\b", "i");
  });
  Qy.need = Qy.words.length <= 2 ? Qy.words.length : Math.max(2, Math.ceil(Qy.words.length * 0.6));
  Qy.phrase = ql;
  Qy.enRx = new RegExp(Qy.words.map(r => r.source).join("|"), "gi");   // for highlighting
}
function dscore(Qy, text){
  let n = 0; for (const r of Qy.words) if (r.test(text)) n++;
  if (n < Qy.need) return 0;
  return n * 10 + (text.toLowerCase().includes(Qy.phrase) ? 50 : 0);
}''')

# ---- Quran ----
rep('''  Q.surahs.forEach(s => s.p.forEach((p,i) => {
    const hitE''', '''  if (Qy.words){
    Q.surahs.forEach(s => s.p.forEach((p,i) => { const sc = dscore(Qy, p); if (sc) out.push([s.n, i+1, sc]); }));
    return out.sort((a,b) => b[2]-a[2]);
  }
  Q.surahs.forEach(s => s.p.forEach((p,i) => {
    const hitE''')
# ---- Stories ----
rep('''    let score = 0;
    if (head.includes(ql)''', '''    let score = 0;
    if (Qy.words) return [dscore(Qy, e.title+" "+e.tag) * 3 + dscore(Qy, body), e];
    if (head.includes(ql)''')
# ---- Hadith ----
rep('''      if (Qy.enRx){ Qy.enRx.lastIndex = 0; hit = Qy.enRx.test(r[1]); }''',
'''      if (Qy.words){ const sc = dscore(Qy, r[1]); if (sc) res.push([b.id, i, sc]); return; }
      if (!hit && Qy.enRx){ Qy.enRx.lastIndex = 0; hit = Qy.enRx.test(r[1]); }''')
rep('''  progress("");
  st.hadith = res;''', '''  progress("");
  if (Qy.words) res.sort((a,b) => b[2]-a[2]);
  st.hadith = res;''')

# ---- Google button + describe note ----
rep('''  applyView();
  if (keepScroll) scrollTo(0, y); else scrollTo(0,0);
}
function noResults(){''', '''  if (S.tab !== "words") res.insertAdjacentHTML("beforeend", googleBox(Qy.q));
  applyView();
  if (keepScroll) scrollTo(0, y); else scrollTo(0,0);
}
function googleBox(q){
  const url = "https://www.google.com/search?q=" + encodeURIComponent(q + " (site:sunnah.com OR site:quran.com)");
  return `<div class="gbox"><p>${T("Can't find it? Describe it in your own words and let Google search the trusted hadith and Quran sites.","نہیں ملا؟ اپنے الفاظ میں لکھیں اور گوگل کو حدیث اور قرآن کی معتبر ویب سائٹس میں تلاش کرنے دیں۔")}</p>
    <a class="gbtn" href="${esc(url)}" target="_blank" rel="noopener">🔎 ${T("Search by meaning on Google","گوگل پر مطلب سے تلاش کریں")}</a></div>`;
}
function noResults(){''')
rep('''  if (Qy.topics.length && !UR()) h +=''', '''  if (Qy.words && !UR()) h += `<p class="also">Searched as a description: best matches first. Words used: ${esc(Qy.phrase.split(/[^a-z0-9']+/).filter(w => w && !STOP.has(w)).slice(0,10).join(", "))}</p>`;
  else if (Qy.topics.length && !UR()) h +=''')
css = """<style>
.gbox{margin:18px 0 8px;padding:14px;border:1px dashed var(--line);border-radius:10px;text-align:center}
.gbox p{margin:0 0 10px;color:var(--muted);font-size:14.5px}
.gbtn{display:inline-block;padding:10px 18px;border-radius:22px;background:var(--main);color:#0a1026;font-weight:700;text-decoration:none}
.urmode .gbox p{font-size:16px}
</style>
"""
rep('<script>\nconst TOPICS_AND_WORDS = true;', css + '<script>\nconst TOPICS_AND_WORDS = true;')
open('template.html', 'w').write(t)
font = base64.b64encode(open('/home/claude/dlfont/x/package/files/amiri-arabic-400-normal.woff2', 'rb').read()).decode()
open('index.html', 'w').write(t.replace('__FONT__', font).replace('const TOPICS_AND_WORDS = true;\n__TOPICS__', open('topics.js').read()))
print('ok')
