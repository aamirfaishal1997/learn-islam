# Usage: python3 -I /home/claude/app/check_deep.py deep_xxx.py
# Checks a deep file WITHOUT writing anything: ids exist, labels valid, Quran refs in range, hadith numbers exist, word counts.
import sys, json, importlib.util
path = sys.argv[1]
spec = importlib.util.spec_from_file_location("m", path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
sys.path.insert(0, '/home/claude/app')
from stories3 import P
ids = {e['id'] for e in P}
q = json.load(open('/home/claude/app/data/quran.json'))
H = {b: {str(r[0]) for r in json.load(open(f'/home/claude/app/data/h/{b}-en.json'))['h']} for b in ['bukhari','muslim','abudawud','tirmidhi','nasai','ibnmajah','malik']}
LAB = {"Q","H","HH","HIS","DIFF","NC"}
bad = 0
for k, d in m.DEEP.items():
    if k not in ids: print("UNKNOWN ID", k); bad += 1
    for part in d['parts']:
        if len(part) != 3: print("BAD PART", k, part[:1]); bad += 1; continue
        for l in part[0].split('/'):
            if l.strip() not in LAB: print("BAD LABEL", k, part[0]); bad += 1
    for r in d.get('q', []):
        s, v = r.split(':'); a = int(v.split('-')[0]); b = int(v.split('-')[-1])
        if not (1 <= int(s) <= 114 and 1 <= a <= b <= q['surahs'][int(s)-1]['total']): print("BAD Q", k, r); bad += 1
    for (bk, n) in d.get('h', []):
        if bk not in H or n not in H[bk]: print("BAD H", k, bk, n); bad += 1
    words = sum(len((p[1] + ' ' + p[2]).split()) for p in d['parts'])
    print(f"{k}: {words} words, {len(d['parts'])} parts")
print("ERRORS:", bad)
