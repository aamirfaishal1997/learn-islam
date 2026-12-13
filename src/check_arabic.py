"""Check arabic_*.py files: parts count, numbers, no Latin/Urdu letters,
Quran quotes in ﴿ ﴾ must exist in data/quran.json, hadith quotes in « » are searched in the Arabic hadith books."""
import json, re, sys, glob, importlib
sys.path.insert(0, '/home/claude/app')
D = '/home/claude/app/data/'
def norm(s):
    s = re.sub(r'ه[\u064B-\u065F]*ۦ', 'ه', s); s = s.replace('ۦ', 'ي')
    s = s.replace('ىٰ', '')
    s = re.sub(r'[ً-ٰٟۖ-ۭـ࣓-ࣿ]', '', s)
    s = s.replace('ٱ', 'ا').replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ى', '').replace('ة', 'ه').replace('ؤ', '').replace('ئ', '').replace('ء', '')
    s = s.replace('ۥ', '').replace('ۦ', '').replace('ـ', '')
    s = re.sub(r'[^ء-ي ]', ' ', s)
    s = s.replace('صلوت', 'صلات').replace('صلوه', 'صلاه').replace('زكوه', 'زكاه').replace('حيوه', 'حياه')
    s = s.replace('ا', '').replace('برهيم', 'برهم').replace('بصط', 'بسط').replace('لل', 'ل').replace('حيي', 'حي').replace('بيين', 'بين')
    return re.sub(r'\s+', ' ', s).strip()
Q = json.load(open(D + 'quran.json'))
QT = ' | '.join(norm(' '.join(s['v'])) for s in Q['surahs'])
QT_ns = QT.replace(' ', '')
HT = None
def hadith_text():
    global HT
    if HT is None:
        parts = []
        for f in glob.glob(D + 'h/*-ar.json'):
            for r in json.load(open(f))['h']:
                parts.append(norm(r[1] if isinstance(r[1], str) else ' '.join(map(str, r[1:]))))
        HT = ' | '.join(parts).replace(' ', '')
    return HT
st = {e['id']: e for e in json.load(open(D + 'stories.json'))['items']}
files = sys.argv[1:] or sorted(glob.glob('/home/claude/app/arabic_*.py'))
bad = 0
for f in files:
    m = importlib.import_module(f.split('/')[-1][:-3])
    for k, v in m.AR.items():
        e = st[k]
        if len(v['parts']) != len(e['parts']): print('PARTS', k, len(v['parts']), len(e['parts'])); bad += 1
        txt = ' '.join([v['title'], v['tag']] + [a + ' ' + b for a, b in v['parts']])
        if re.search(r'[A-Za-z]{2,}', txt): print('LATIN', k, re.findall(r'[A-Za-z]{2,}', txt)); bad += 1
        if re.search(r'[ٹڈڑںےہکگچپژ]', txt): print('URDU', k, re.findall(r'\S*[ٹڈڑںےہکگچپژ]\S*', txt)[:5]); bad += 1
        for p, u in zip(e['parts'], v['parts']):
            x = sorted(re.findall(r'\d+', p[2])); y = sorted(re.findall(r'\d+', u[1]))
            if x != y: print('NUM?', k, '|', p[1], x, y)
        for q in re.findall(r'﴿([^﴾]+)﴾', txt):
            for piece in re.split(r'\s*\.\.\.\s*|…', q):
                n = norm(piece).replace(' ', '')
                if n and n not in QT_ns: print('QURAN NOT FOUND', k, '|', piece); bad += 1
        for h in re.findall(r'«([^»]+)»', txt):
            for piece in re.split(r'\s*\.\.\.\s*|…', h):
                n = norm(piece).replace(' ', '')
                if len(n) > 12 and n not in hadith_text() and n not in QT_ns: print('QUOTE NOT IN BOOKS', k, '|', piece)
print('files', len(files), 'hard problems', bad)
