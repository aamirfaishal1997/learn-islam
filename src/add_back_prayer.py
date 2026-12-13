import base64
t = open('template.html').read()
def rep(a, b, n=1):
    global t
    c = t.count(a); assert c == n, (c, a[:80]); t = t.replace(a, b)

# ---------- header: back button + prayer bar ----------
rep('<div id="langsw" role="group" aria-label="Language">', '<div id="langsw" role="group" aria-label="Language"><button id="backbtn" type="button" hidden>&#8249; Back</button>')
rep('</div></header>', '  <div id="pbar" hidden><button id="pnext" type="button"></button><div id="ppanel" hidden></div></div>\n</div></header>')

js = r'''
/* ---------- Back button ---------- */
const TOP = new Set(["quran","hadith","stories","duas","umrah","places","timeline","words","about"]);
function backParent(h){
  const p = h.split("-");
  if (p[0] === "hadith") return p[2] != null ? "hadith-" + p[1] : "hadith";
  if (p[0] === "hn") return "hadith-" + p[1];
  if (p[0] === "s"){ const e = item(h.slice(2)); return e ? (e.cat === "places" ? "places" : "stories-" + e.cat) : "stories"; }
  if (p[0] === "stories") return "stories";
  if (p[0] === "duas") return "duas";
  return "quran-" + store.get("surah", 1);
}
let navCount = 0;
function updBack(){
  const h = location.hash.slice(1) || "quran";
  const tab = h.split("-")[0];
  const show = !(TOP.has(h) || tab === "quran");
  const b = document.getElementById("backbtn");
  b.hidden = !show; b.innerHTML = "&#8249; " + T("Back", "واپس");
}
addEventListener("hashchange", () => { navCount++; updBack(); });
document.getElementById("backbtn").addEventListener("click", () => {
  if (navCount > 0 && history.length > 1) history.back();
  else location.hash = backParent(location.hash.slice(1));
});

/* ---------- Prayer times (calculated on the device) ---------- */
const PT = (() => {
  const d2r = d => d * Math.PI / 180, r2d = r => r * 180 / Math.PI;
  const sin = d => Math.sin(d2r(d)), cos = d => Math.cos(d2r(d)), tan = d => Math.tan(d2r(d));
  const asin = x => r2d(Math.asin(x)), acos = x => r2d(Math.acos(x)), atan2 = (y, x) => r2d(Math.atan2(y, x)), acot = x => r2d(Math.atan(1 / x));
  const fix = (a, b) => { a = a - b * Math.floor(a / b); return a < 0 ? a + b : a; };
  function sun(jd){
    const D = jd - 2451545.0, g = fix(357.529 + 0.98560028 * D, 360), q = fix(280.459 + 0.98564736 * D, 360);
    const L = fix(q + 1.915 * sin(g) + 0.020 * sin(2 * g), 360), e = 23.439 - 0.00000036 * D;
    const RA = fix(atan2(cos(e) * sin(L), cos(L)) / 15, 24);
    return {decl: asin(sin(e) * sin(L)), eqt: q / 15 - RA};
  }
  function julian(y, m, d){ if (m <= 2){ y--; m += 12; } const A = Math.floor(y / 100), B = 2 - A + Math.floor(A / 4);
    return Math.floor(365.25 * (y + 4716)) + Math.floor(30.6001 * (m + 1)) + d + B - 1524.5; }
  // returns UTC hours for each prayer on the given calendar date at lat/lng
  function times(y, m, d, lat, lng, M, hanafi){
    const jd0 = julian(y, m, d) - lng / (15 * 24);
    const noon = t => { const s = sun(jd0 + t); return fix(12 - s.eqt, 24); };
    const angleTime = (a, t, ccw) => { const s = sun(jd0 + t), n = noon(t);
      const T = acos((-sin(a) - sin(s.decl) * sin(lat)) / (cos(s.decl) * cos(lat))) / 15; return n + (ccw ? -T : T); };
    const asrTime = t => { const s = sun(jd0 + t); const a = -acot((hanafi ? 2 : 1) + tan(Math.abs(lat - s.decl))); return angleTime(a, t); };
    let fajr = angleTime(M.f, 5/24, true), rise = angleTime(0.833, 6/24, true), dhuhr = noon(12/24), asr = asrTime(13/24), set = angleTime(0.833, 18/24);
    let isha = M.im ? set + M.im / 60 : angleTime(M.i, 18/24);
    const tz = -lng / 15;   // to UTC
    return {fajr: fajr + tz, sunrise: rise + tz, dhuhr: dhuhr + tz + 1/60, asr: asr + tz, maghrib: set + tz + 1/60, isha: isha + tz};
  }
  return {times};
})();
const METHODS = {mwl:{f:18,i:17}, isna:{f:15,i:15}, egypt:{f:19.5,i:17.5}, makkah:{f:18.5,im:90}, karachi:{f:18,i:18}, gulf:{f:19.5,im:90}, kuwait:{f:18,i:17.5}, qatar:{f:18,im:90}, sing:{f:20,i:18}, turkey:{f:18,i:17}};
const CITIES = [
 ["Riyadh","الریاض",24.7136,46.6753,"Asia/Riyadh"],["Jeddah","جدہ",21.5433,39.1728,"Asia/Riyadh"],["Makkah","مکہ",21.4225,39.8262,"Asia/Riyadh"],["Madinah","مدینہ",24.4672,39.6111,"Asia/Riyadh"],["Dammam","دمام",26.4207,50.0888,"Asia/Riyadh"],
 ["Dubai","دبئی",25.2048,55.2708,"Asia/Dubai"],["Abu Dhabi","ابوظبی",24.4539,54.3773,"Asia/Dubai"],["Doha","دوحہ",25.2854,51.531,"Asia/Qatar"],["Kuwait City","کویت",29.3759,47.9774,"Asia/Kuwait"],["Muscat","مسقط",23.588,58.3829,"Asia/Muscat"],["Manama","منامہ",26.2285,50.586,"Asia/Bahrain"],
 ["Delhi","دہلی",28.6139,77.209,"Asia/Kolkata"],["Mumbai","ممبئی",19.076,72.8777,"Asia/Kolkata"],["Hyderabad","حیدرآباد",17.385,78.4867,"Asia/Kolkata"],["Kolkata","کولکتہ",22.5726,88.3639,"Asia/Kolkata"],["Lucknow","لکھنؤ",26.8467,80.9462,"Asia/Kolkata"],["Bengaluru","بنگلور",12.9716,77.5946,"Asia/Kolkata"],["Kochi","کوچی",9.9312,76.2673,"Asia/Kolkata"],
 ["Karachi","کراچی",24.8607,67.0011,"Asia/Karachi"],["Lahore","لاہور",31.5204,74.3587,"Asia/Karachi"],["Islamabad","اسلام آباد",33.6844,73.0479,"Asia/Karachi"],["Dhaka","ڈھاکہ",23.8103,90.4125,"Asia/Dhaka"],
 ["Cairo","قاہرہ",30.0444,31.2357,"Africa/Cairo"],["Istanbul","استنبول",41.0082,28.9784,"Europe/Istanbul"],["Baku","باکو",40.4093,49.8671,"Asia/Baku"],["London","لندن",51.5074,-0.1278,"Europe/London"],["Berlin","برلن",52.52,13.405,"Europe/Berlin"],
 ["New York","نیویارک",40.7128,-74.006,"America/New_York"],["Toronto","ٹورنٹو",43.6532,-79.3832,"America/Toronto"],["Kuala Lumpur","کوالالمپور",3.139,101.6869,"Asia/Kuala_Lumpur"],["Jakarta","جکارتہ",-6.2088,106.8456,"Asia/Jakarta"],["Perth","پرتھ",-31.9505,115.8605,"Australia/Perth"],["Sydney","سڈنی",-33.8688,151.2093,"Australia/Sydney"]
];
function methodFor(tz){
  if (/Riyadh/.test(tz)) return "makkah";
  if (/Dubai|Muscat/.test(tz)) return "gulf";
  if (/Kuwait/.test(tz)) return "kuwait";
  if (/Qatar|Bahrain/.test(tz)) return "qatar";
  if (/Karachi|Kolkata|Calcutta|Dhaka|Kabul|Colombo/.test(tz)) return "karachi";
  if (/Cairo|Khartoum|Tripoli|Amman|Beirut|Damascus|Baghdad/.test(tz)) return "egypt";
  if (/^America\//.test(tz)) return "isna";
  if (/Kuala_Lumpur|Singapore|Jakarta|Brunei|Makassar/.test(tz)) return "sing";
  if (/Istanbul|Baku/.test(tz)) return "turkey";
  return "mwl";
}
const P_NAMES = {fajr:["Fajr","فجر"], sunrise:["Sunrise","طلوع آفتاب"], dhuhr:["Dhuhr","ظہر"], asr:["Asr","عصر"], maghrib:["Maghrib","مغرب"], isha:["Isha","عشاء"]};
const devTZ = (() => { try { return Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch(e){ return ""; } })();
let ploc = store.get("ploc", null);   // {name, nur, lat, lng, tz}
if (!ploc){ const c = CITIES.find(c => c[4] === devTZ); if (c) ploc = {name:c[0], nur:c[1], lat:c[2], lng:c[3], tz:c[4]}; }
function dayTimes(dt){
  // the calendar date in the place's timezone
  const parts = new Intl.DateTimeFormat("en-CA", {timeZone: ploc.tz, year:"numeric", month:"2-digit", day:"2-digit"}).format(dt).split("-").map(Number);
  const hanafi = store.get("hanafi", methodFor(ploc.tz) === "karachi");
  const r = PT.times(parts[0], parts[1], parts[2], ploc.lat, ploc.lng, METHODS[methodFor(ploc.tz)], hanafi);
  const base = Date.UTC(parts[0], parts[1] - 1, parts[2]);
  const out = {}; for (const k in r) out[k] = new Date(base + r[k] * 3600000);
  return out;
}
const fmtT = d => d.toLocaleTimeString(UR() ? "ur-PK" : "en-US", {timeZone: ploc.tz, hour:"numeric", minute:"2-digit"});
function nextPrayer(){
  const now = new Date(), today = dayTimes(now);
  for (const k of ["fajr","dhuhr","asr","maghrib","isha"]) if (today[k] > now) return [k, today[k], today];
  const tm = dayTimes(new Date(now.getTime() + 86400000)); return ["fajr", tm.fajr, today];
}
function updPrayer(){
  const bar = document.getElementById("pbar");
  if (!ploc){ bar.hidden = false; document.getElementById("pnext").textContent = "🕌 " + T("Prayer times: choose your city", "نماز کے اوقات: اپنا شہر منتخب کریں"); return; }
  const [k, at] = nextPrayer(); const mins = Math.max(0, Math.round((at - new Date()) / 60000));
  const hh = Math.floor(mins / 60), mm = mins % 60;
  const left = UR() ? `${hh ? hh + " گھنٹے " : ""}${mm} منٹ` : `${hh ? hh + "h " : ""}${mm}m`;
  bar.hidden = false;
  document.getElementById("pnext").textContent = "🕌 " + (UR() ? `${P_NAMES[k][1]} میں ${left} · ${ploc.nur || ploc.name}` : `${P_NAMES[k][0]} in ${left} · ${ploc.name}`) + " ▾";
  if (!document.getElementById("ppanel").hidden) drawPanel();
}
function drawPanel(){
  const p = document.getElementById("ppanel");
  let h = "";
  if (ploc){
    const [nk, , today] = nextPrayer();
    h += `<div class="ptimes">${["fajr","sunrise","dhuhr","asr","maghrib","isha"].map(k => `<div class="${k===nk?"on":""}"><b>${P_NAMES[k][UR()?1:0]}</b><span>${fmtT(today[k])}</span></div>`).join("")}</div>`;
  }
  h += `<div class="prow"><select id="pcity"><option value="">${T("Choose city…","شہر منتخب کریں…")}</option><option value="gps">📍 ${T("Use my location","میری لوکیشن")}</option>${CITIES.map((c,i)=>`<option value="${i}" ${ploc&&ploc.name===c[0]?"selected":""}>${UR()?c[1]:c[0]}</option>`).join("")}</select>
    <button id="pasr" type="button">${T("Asr","عصر")}: ${store.get("hanafi", ploc ? methodFor(ploc.tz)==="karachi" : false) ? T("Hanafi","حنفی") : T("Shafi'i, Maliki, Hanbali","شافعی، مالکی، حنبلی")}</button></div>
    <p class="pnote">${T("Times are calculated for your city using the local method, and can differ by a few minutes from your mosque. Follow your local mosque.","اوقات حساب سے نکالے گئے ہیں اور آپ کی مسجد سے چند منٹ مختلف ہو سکتے ہیں۔ اپنی مقامی مسجد کے اوقات کی پیروی کریں۔")}</p>`;
  p.innerHTML = h;
}
document.getElementById("pnext").addEventListener("click", () => { const p = document.getElementById("ppanel"); p.hidden = !p.hidden; if (!p.hidden) drawPanel(); setHH(); });
document.addEventListener("change", e => {
  if (e.target.id !== "pcity") return; const v = e.target.value; if (!v) return;
  if (v === "gps"){
    if (!navigator.geolocation){ alertMsg(); return; }
    navigator.geolocation.getCurrentPosition(pos => {
      ploc = {name: T("My location","میری لوکیشن"), nur: "میری لوکیشن", lat: pos.coords.latitude, lng: pos.coords.longitude, tz: devTZ || "UTC"};
      store.set("ploc", ploc); updPrayer(); drawPanel();
    }, () => alertMsg(), {timeout: 10000, maximumAge: 3600000});
    return;
  }
  const c = CITIES[+v]; ploc = {name:c[0], nur:c[1], lat:c[2], lng:c[3], tz:c[4]}; store.set("ploc", ploc); store.set("hanafi", methodFor(c[4]) === "karachi"); updPrayer(); drawPanel();
});
function alertMsg(){ const n = document.querySelector("#ppanel .pnote"); if (n) n.textContent = T("Location is not available here. Please choose your city from the list.","یہاں لوکیشن دستیاب نہیں۔ براہ کرم فہرست سے اپنا شہر منتخب کریں۔"); }
document.addEventListener("click", e => { if (e.target.id !== "pasr") return; const cur = store.get("hanafi", ploc ? methodFor(ploc.tz)==="karachi" : false); store.set("hanafi", !cur); updPrayer(); drawPanel(); });
setInterval(updPrayer, 30000);
'''
rep('addEventListener("hashchange", route);', 'addEventListener("hashchange", route);\n' + js)
# refresh texts when language changes, and initial run
rep('''  lang = b.dataset.lang; store.set("lang", lang); applyLang(); setHH(); if (Q) route();''',
    '''  lang = b.dataset.lang; store.set("lang", lang); applyLang(); updBack(); updPrayer(); setHH(); if (Q) route();''')
rep('''  applyLang(); setHH(); applyView();''', '''  applyLang(); updBack(); updPrayer(); setHH(); applyView();''')

css = """<style>
#backbtn{margin-right:auto;font-size:14px;padding:3px 14px;min-height:30px;border-radius:15px;font-weight:700;border-color:var(--main);color:var(--main)}
html[dir=rtl] #backbtn{margin-right:0;margin-left:auto}
#pbar{margin-top:6px}
#pnext{width:100%;text-align:center;font-size:14.5px;padding:6px 10px;min-height:34px;border-radius:17px;background:rgba(230,190,110,.12);border-color:rgba(230,190,110,.45);color:#f3dfb0}
.urmode #pnext{font-family:Amiri,serif;font-size:16px}
#ppanel{margin-top:8px;padding:10px;border:1px solid var(--line);border-radius:10px;background:var(--paper)}
.ptimes{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}
.ptimes div{display:flex;flex-direction:column;align-items:center;padding:6px 2px;border-radius:8px;border:1px solid var(--line)}
.ptimes div.on{background:var(--main);color:#0a1026}.ptimes b{font-size:13px}.ptimes span{font-size:15px}
.prow{display:flex;gap:8px;margin-top:10px;flex-wrap:wrap}.prow select{flex:1;min-width:140px;min-height:36px}
#pasr{font-size:12.5px;padding:4px 10px}
.pnote{font-size:12px;color:var(--muted);margin:8px 0 0}
</style>
"""
rep('<script>\nconst TOPICS_AND_WORDS = true;', css + '<script>\nconst TOPICS_AND_WORDS = true;')
open('template.html', 'w').write(t)
font = base64.b64encode(open('/home/claude/dlfont/x/package/files/amiri-arabic-400-normal.woff2', 'rb').read()).decode()
open('index.html', 'w').write(t.replace('__FONT__', font).replace('const TOPICS_AND_WORDS = true;\n__TOPICS__', open('topics.js').read()))
print('ok')
