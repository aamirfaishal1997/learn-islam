import json, re, sys, unicodedata
sys.path.insert(0, '/home/claude/build')
from content import INTRO, V, GLOSSARY
from sections import SEC
H = '/home/claude/hdata/'
OUT = '/home/claude/app/data/'
def norm_ar(s):
    s = re.sub('[ؐ-ًؚ-ٰٟۖ-ۭـ]', '', s)
    s = re.sub('[أإآٱ]', 'ا', s); s = s.replace('ؤ','و').replace('ئ','ي').replace('ء','').replace('ى','ي').replace('ة','ه')
    return re.sub(r'\s+', ' ', s).strip()

# ---------- Quran ----------
uth = json.load(open('/home/claude/dl/pkg/package/dist/quran.json'))
pick = json.load(open(H+'pickthall.json'))['quran']
srch = json.load(open(H+'qsearch.json'))['quran']
info = json.load(open(H+'qinfo.json'))
P = {(v['chapter'],v['verse']): v['text'] for v in pick}
S = {(v['chapter'],v['verse']): norm_ar(v['text']) for v in srch}
rukus = {}
for r in info['rukus']['references']:
    rukus.setdefault(r['start']['chapter'], []).append((r['start']['verse'], r['end']['verse']))
surahs = []
for c in uth:
    n = c['id']; vs = c['verses']
    simple = [s for s in SEC if s[0] == n]
    secs = []
    if simple:
        for (_, a, b, head, para) in simple:
            notes = [[k, V[f"{n}:{k}"][1]] for k in range(a, b+1) if V[f"{n}:{k}"][1]]
            secs.append({"a": a, "b": b, "h": head, "en": para, "notes": notes})
    else:
        for (a, b) in rukus[n]:
            secs.append({"a": a, "b": b})
    title, about = INTRO.get(n, (None, None))
    ch = info['chapters'][n-1]
    surahs.append({"n": n, "name": c['transliteration'], "ar": c['name'],
        "t": title or ch['englishname'], "about": about, "type": c['type'], "total": c['total_verses'],
        "simple": bool(simple), "secs": secs,
        "v": [v['text'] for v in vs], "p": [P[(n, v['id'])] for v in vs], "s": [S[(n, v['id'])] for v in vs]})
json.dump({"surahs": surahs, "glossary": GLOSSARY}, open(OUT+'quran.json','w'), ensure_ascii=False, separators=(',',':'))

# ---------- Hadith ----------
ed = json.load(open(H+'editions.json'))
order = ['bukhari','muslim','abudawud','tirmidhi','nasai','ibnmajah','malik','nawawi','qudsi','dehlawi']
books = []
for b in order:
    e = json.load(open(H+f'eng-{b}.json')); a = json.load(open(H+f'ara-{b}.json'))
    ar = {h['hadithnumber']: h['text'] for h in a['hadiths']}
    md = e['metadata']; secnames = md['sections']; det = md['section_details']
    def sec_of(num):
        for k, d in det.items():
            if k != '0' and d['hadithnumber_first'] <= num <= d['hadithnumber_last']: return int(k)
        return 0
    en_rows, ar_rows, seccount = [], [], {}
    for h in e['hadiths']:
        num = h['hadithnumber']; t = (h['text'] or '').strip(); at = (ar.get(num) or '').strip()
        if not t and not at: continue
        s = sec_of(num)
        g = [[x['name'], x['grade']] for x in h.get('grades', [])]
        en_rows.append([num, t, g, s]); ar_rows.append([num, at])
        seccount[s] = seccount.get(s, 0) + 1
    secs = [[int(k), v, seccount.get(int(k), 0)] for k, v in secnames.items() if v and seccount.get(int(k), 0)]
    if seccount.get(0): secs.insert(0, [0, "Other", seccount[0]])
    num_key = lambda x: x[0]
    json.dump({"h": en_rows}, open(OUT+f'h/{b}-en.json','w'), ensure_ascii=False, separators=(',',':'))
    json.dump({"h": ar_rows}, open(OUT+f'h/{b}-ar.json','w'), ensure_ascii=False, separators=(',',':'))
    books.append({"id": b, "name": md['name'], "count": len(en_rows), "secs": secs})
    print(b, len(en_rows), len(secs))
json.dump(books, open(OUT+'books.json','w'), ensure_ascii=False, separators=(',',':'))
