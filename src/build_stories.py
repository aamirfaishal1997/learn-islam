import json, sys, glob, importlib
sys.path.insert(0, '/home/claude/app')
from stories3 import P
import stories_wonders
from timeline import T
DEEP = {}
for f in sorted(glob.glob('/home/claude/app/deep*.py')):
    m = importlib.import_module(f.split('/')[-1][:-3]); DEEP.update(m.DEEP)
for e in P:
    d = DEEP.get(e['id'])
    if d:
        e['parts'] = d['parts']; e['q'] = d['q']; e['h'] = d.get('h', []); e['tag'] = d.get('tag', e['tag']); e['deep'] = True
import re
_BK = [("Abu Dawud","ابو داؤد"),("Abu Daud","ابو داؤد"),("Ibn Majah","ابن ماجہ"),("Nasa'i","نسائی"),("Nasai","نسائی"),("Bukhari","بخاری"),("Muslim","مسلم"),("Tirmidhi","ترمذی"),("Malik","مالک"),("Ahmad","احمد")]
def urc(s):
    s = re.sub(r"\s*\([^()؀-ۿ]*[A-Za-z][^()؀-ۿ]*\)", "", s)
    for k, v in _BK: s = s.replace(k, v)
    return s
UR = {}
for f in sorted(glob.glob('/home/claude/app/urdu_*.py')):
    UR.update(importlib.import_module(f.split('/')[-1][:-3]).UR)
for e in P:
    u = UR.get(e['id'])
    if u and len(u['parts']) == len(e['parts']): e['ur'] = {"title": urc(u['title']), "tag": urc(u['tag']), "parts": [[urc(x[0]), urc(x[1])] for x in u['parts']]}
    elif u: print('URDU SKIPPED (parts changed):', e['id'], len(u['parts']), '!=', len(e['parts']))
AR = {}
for f in sorted(glob.glob('/home/claude/app/arabic_*.py')):
    AR.update(importlib.import_module(f.split('/')[-1][:-3]).AR)
for e in P:
    u = AR.get(e['id'])
    if u and len(u['parts']) == len(e['parts']): e['arb'] = {"title": u['title'], "tag": u['tag'], "parts": [[x[0], x[1]] for x in u['parts']]}
    elif u: print('ARABIC SKIPPED (parts changed):', e['id'], len(u['parts']), '!=', len(e['parts']))
q = json.load(open('/home/claude/app/data/quran.json'))
H = {b: {str(r[0]) for r in json.load(open(f'/home/claude/app/data/h/{b}-en.json'))['h']} for b in ['bukhari','muslim','abudawud','tirmidhi','nasai','ibnmajah','malik']}
bad = 0
for e in P:
    for r in e['q']:
        s, v = r.split(':'); a = int(v.split('-')[0]); b = int(v.split('-')[-1])
        if not (1 <= a <= b <= q['surahs'][int(s)-1]['total']): print('BAD Q', e['id'], r); bad += 1
    for (bk, n) in e['h']:
        if n not in H[bk]: print('BAD H', e['id'], bk, n); bad += 1
assert not bad
CATS = json.load(open('/home/claude/app/data/stories.json'))['cats']
if CATS[0][0] != 'wonders': CATS.insert(0, ['wonders', "Stories you won't believe are true", 'True stories from sahih hadith, with a twist'])
from stories_wonders import WONDER_ORDER, ADDED
for e in P:
    if e['id'] in ADDED: e['added'] = ADDED[e['id']]
P.sort(key=lambda e: (WONDER_ORDER.index(e['id']) if e['id'] in WONDER_ORDER else 999))
REMOVED = {'delhi'}  # removed on request (Dec 6)
P = [e for e in P if e['id'] not in REMOVED]
for e in P: e['see'] = [s for s in (e.get('see') or []) if s not in REMOVED]
T = [r for r in T if r[3] not in REMOVED]
json.dump({"cats": CATS, "items": P, "timeline": [[a,b,c,d] for a,b,c,d in sorted(T)]}, open('/home/claude/app/data/stories.json','w'), ensure_ascii=False, separators=(',',':'))
print('ok', len(P), 'entries;', sum(1 for e in P if e.get('deep')), 'detailed')
