import json, re, sys
sys.path.insert(0, '/home/claude/app')
from duas_src import CATS, UMRAH
from umrah_ar import UMRAH_AR
assert len(UMRAH_AR) == len(UMRAH)
Q = json.load(open('/home/claude/app/data/quran.json'))['surahs']
_H = {}
def hrow(b, n):
    if b not in _H:
        _H[b] = (json.load(open(f'/home/claude/app/data/h/{b}-en.json'))['h'], json.load(open(f'/home/claude/app/data/h/{b}-ar.json'))['h'])
    en, ar = _H[b]
    i = [k for k, r in enumerate(en) if str(r[0]) == n]
    assert i, (b, n); i = i[0]
    return en[i], ar[i][1]
def norm(s):
    s = re.sub(r'[ً-ْٰـۡ۟-ۭ]', '', s)
    s = s.replace('ٱ', 'ا').replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ى', 'ي').replace('ـٰ', '')
    return re.sub(r'[^ء-ي]', '', s)
def src(s):
    if s.startswith('q:'):
        _, su, a = s.split(':'); a0, a1 = (a.split('-') + [a])[:2]; su = int(su)
        return {"t": "q", "s": su, "a": int(a0), "b": int(a1), "name": Q[su-1]['name'], "nar": Q[su-1]['ar']}
    b, n = s.split(':'); r, _ = hrow(b, n)
    return {"t": "h", "b": b, "n": n, "g": r[4]}
out = {"cats": [], "umrah": []}
for cid, en, ur, items in CATS:
    L = []
    for (s, ten, tur, ar, men, mur, wen, wur) in items:
        S = src(s)
        if S["t"] == "q":
            full = " ".join(Q[S["s"]-1]['v'][S["a"]-1:S["b"]])
            if ar: assert norm(ar) in norm(full), ("quran text mismatch", s)
            else: ar = full
            mur = mur or " ".join(Q[S["s"]-1]['u'][S["a"]-1:S["b"]])
        else:
            _, har = hrow(S["b"], S["n"])
            for piece in re.split(r'\(\d+\)|—|،', ar):
                if norm(piece): assert norm(piece) in norm(har), ("hadith text mismatch", s, piece)
        L.append({"src": S, "ten": ten, "tur": tur, "ar": ar, "en": men, "ur": mur, "wen": wen, "wur": wur})
    out["cats"].append({"id": cid, "en": en, "ur": ur, "items": L})
for (ten, tur, en, ur, m_en, m_ur, w_en, w_ur, ar, refs) in UMRAH:
    out["umrah"].append({"ten": ten, "tur": tur, "en": en, "ur": ur, "men": m_en, "mur": m_ur, "wen": w_en, "wur": w_ur, "ar": ar, "refs": [src(r) for r in refs]})
for s, (t, x, m, w) in zip(out["umrah"], UMRAH_AR):
    s.update({"tar": t, "tx": x, "mx": m, "wx": w})
    assert bool(m) == bool(s["men"]) and bool(w) == bool(s["wen"]), s["ten"]
# talbiyah and safa dhikr: check against their hadith
_, a = hrow('bukhari', '1549'); assert norm(out["umrah"][1]["ar"]) in norm(a)
_, a = hrow('muslim', '2951'); assert norm(out["umrah"][4]["ar"]).replace('كل', 'كل') in norm(a).replace('كل', 'كل')
json.dump(out, open('/home/claude/app/data/duas.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('ok', sum(len(c['items']) for c in out['cats']), 'duas,', len(out['umrah']), 'umrah steps')
