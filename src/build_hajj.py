import json, sys
sys.path.insert(0, '/home/claude/app')
import hajj_src as S
Q = json.load(open('/home/claude/app/data/quran.json'))['surahs']
G = {}
def grade(b, n):
    if b not in G: G[b] = {str(r[0]): r for r in json.load(open(f'/home/claude/app/data/h/{b}-en.json'))['h']}
    r = G[b].get(str(n)); assert r, (b, n); return r[4]
def fix(x):
    if isinstance(x, dict):
        if x.get('t') == 'h' and 'n' in x and 'b' in x and len(x) == 3: x = dict(x, g=grade(x['b'], x['n']))
        elif x.get('t') == 'q' and 's' in x and 'name' not in x: x = dict(x, name=Q[x['s']-1]['name'], nar=Q[x['s']-1]['ar'])
        return {k: fix(v) for k, v in x.items()}
    if isinstance(x, list): return [fix(v) for v in x]
    return x
out = dict(intro=S.INTRO, types=S.TYPES, best=S.BEST, miqat=S.MIQAT, ihram=S.IHRAM, days=S.DAYS, rules=S.RULES,
           women=S.WOMEN, mistakes=S.MISTAKES, duas=S.DUAS, ui=S.UI,
           ayat=[dict(s=s, a=a, name=Q[s-1]['name'], nar=Q[s-1]['ar'], ar=Q[s-1]['v'][a-1], en=Q[s-1]['p'][a-1], ur=Q[s-1]['u'][a-1]) for s, a in S.AYAT])
out = fix(out)
json.dump(out, open('/home/claude/app/data/hajj.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('ok', len(json.dumps(out, ensure_ascii=False)) // 1024, 'KB')
