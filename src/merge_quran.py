# Usage: python3 -I merge_quran.py sections_q_x.py   -> checks coverage and merges into data/quran.json
import json, sys, importlib.util
spec = importlib.util.spec_from_file_location("m", sys.argv[1]); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
q = json.load(open('/home/claude/app/data/quran.json'))
for n in sorted(set(x[0] for x in m.SEC)):
    sur = q['surahs'][n-1]; secs = [x for x in m.SEC if x[0] == n]
    cov = [v for (_, a, b, h, p) in secs for v in range(a, b+1)]
    assert cov == list(range(1, sur['total']+1)), (n, 'coverage wrong', sur['total'])
    assert all(len(p.split()) > 5 for (*_, p) in secs), (n, 'empty paragraph')
    sur['secs'] = [{"a": a, "b": b, "h": h, "en": p, "notes": [[k, m.NOTES[f"{n}:{k}"]] for k in range(a, b+1) if f"{n}:{k}" in m.NOTES]} for (_, a, b, h, p) in secs]
    sur['simple'] = True
    if n in m.INTRO: sur['t'], sur['about'] = m.INTRO[n]
# re-apply verified fixes (Dec 2026 verse-by-verse check) so they are never overwritten
try:
    FX = json.load(open('/home/claude/app/quran_fixes.json'))
    for s in q['surahs']:
        for sec in s['secs']:
            k = f"{s['n']}-{sec['a']}"
            if k in FX: sec['en'] = FX[k]
except FileNotFoundError: pass
json.dump(q, open('/home/claude/app/data/quran.json', 'w'), ensure_ascii=False, separators=(',', ':'))
ss = [s for s in q['surahs'] if s['simple']]
print('merged', sys.argv[1], '-> simple surahs:', len(ss), 'remaining:', [s['n'] for s in q['surahs'] if not s['simple']])
