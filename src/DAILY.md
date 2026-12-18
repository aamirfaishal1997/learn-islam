# Learn Islam: daily improvement guide

Owner: Aamir Faishal (aamir.faishal@outlook.in). App for the public: Quran, hadith, duas, Umrah, true stories, places, timeline, words. Three languages: English, Urdu (اردو, RTL), Arabic (العربية, RTL).

Live copies (BOTH must be updated on every change):
- GitHub Pages: https://aamirfaishal1997.github.io/learn-islam/ (repo aamirfaishal1997/learn-islam, branch main, root = site)
- Claude artifact: slug f7f0d08f-a878-4526-86a0-dec801967e2d (public). Publish with publish_files, shared_live "public", artifact_title "Learn Islam", base_version = live version from get_artifact.

## Setup in a fresh session
1. add_repo owner aamirfaishal1997 repo learn-islam access push; clone to /home/claude/learn-islam.
2. `mkdir -p /home/claude/app && cp -r /home/claude/learn-islam/src/. /home/claude/app/ && cp -r /home/claude/learn-islam/data /home/claude/app/data && cp -r /home/claude/learn-islam/pwa /home/claude/learn-islam/sw.js /home/claude/learn-islam/manifest.webmanifest /home/claude/app/`
3. Font: `mkdir -p /home/claude/dlfont/x/package/files && cp /home/claude/app/fonts/amiri-arabic-400-normal.woff2 /home/claude/dlfont/x/package/files/`
4. Tests: `pip install playwright --break-system-packages && python3 -m playwright install chromium` if missing; copy src/tests/*.py to /tmp/.
5. Local server: `cd /home/claude/app && (nohup python3 -m http.server 8765 >/dev/null 2>&1 &)`

## Build
Edit template.html (never index.html). Rebuild index.html:
```
python3 -I - <<'EOF'
import base64
t=open('template.html').read()
font=base64.b64encode(open('/home/claude/dlfont/x/package/files/amiri-arabic-400-normal.woff2','rb').read()).decode()
open('index.html','w').write(t.replace('__FONT__',font).replace('const TOPICS_AND_WORDS = true;\n__TOPICS__',open('topics.js').read()))
EOF
```
Stories: edit English in the story source files, Urdu in urdu_*.py, Arabic in arabic_*.py, then `python3 build_stories.py`. Arabic check: `python3 -I check_arabic.py` must report hard problems 0. Duas: duas_src.py / umrah_ar.py then `python3 build_duas.py`.

## Test (must pass before publishing)
- `python3 /tmp/qa.py` → TOTAL problems: 0 (all routes, en/ur/ar).
- `python3 /tmp/sw.py` → no sideways scroll on 390px phone and 1366px computer.
- `python3 /tmp/hdr.py` → top bar, menu, back button OK.
- Look at screenshots of whatever you changed, phone and computer, in all three languages.
- Language switch in tests: click #menubtn first, then #langsw [data-lang=".."].

## Publish
- GitHub: copy changed files into /home/claude/learn-islam (index.html, data/*, sw.js, and src/ copies of changed sources), bump CACHE name in sw.js when index.html or data changes, commit as `git -c user.name="Aamir Faishal" -c user.email="aamir.faishal@outlook.in" commit`, `git -c push.negotiate=true push`.
- Artifact: publish_files with the changed index.html / data files.
- Add a dated line to src/PROGRESS.md.

## Hard rules (never break)
- QURAN MEANING (Aamir, 14 Dec 2026): never add or change any Quran translation/meaning without checking it verse by verse against the Arabic, Tafsir al-Muyassar and a trusted translation. Every verse a..b must be present, in order, nothing added. Arabic, Urdu (Junagarhi) and tafsir text must stay letter-identical to the published editions. No archaic English (Lo, thee, thou, ye, hath) anywhere users read.
- Quran and hadith only from Ahl al-Sunnah wal-Jama'ah sources already in the app. Never invent or paraphrase a verse or hadith as if exact. Arabic quotes: Quran in ﴿ ﴾ must match data/quran.json; hadith in « » must match data/h/*-ar.json.
- Any new religious content (story, dua, fact) needs a source (Quran ref, hadith book+number with grade, or named history book). If unsure, do not add it.
- Urdu mode shows no English; Arabic mode shows no English or Urdu. Every new UI text needs all three languages.
- No 6- or 8-point star shapes anywhere (owner rejected them). Mosque/crescent motifs only.
- Keep copy protection, read-only for visitors, Quran/hadith audio as is (stories: Urdu audio only).
- Only email is shown publicly; never a phone number.
- Do not delete or unshare the artifact (old is.gd links point to it).
- Small, safe change per day. Never a big redesign without the owner asking. If a change fails tests and can't be fixed, publish nothing that day.

## Backlog (pick the top unfinished item; mark done with date)
0. DONE 2026-12-14. HAJJ TAB (Aamir's request, 14 Dec 2026; top priority until done): a separate Hajj tab like Umrah, in EN/UR/AR. (a) Book part, start to end, Ahl al-Sunnah wal-Jama'ah sources only: what Hajj is and who must go, the 3 types (Tamattu, Qiran, Ifrad) compared, miqat, ihram and what is forbidden, each day 8-13 Dhul Hijjah, farewell tawaf, women's rules, common mistakes, duas, sources. (b) Visual part: a map of Makkah -> Mina -> Arafat -> Muzdalifah -> Mina (Jamarat) -> Makkah; tap a day to light the route and show that day's steps; a "play the journey" animation. Everything Hajj has, nothing missing.
00. (Daily, ongoing. 2026-12-14: added "cloudgarden" (Muslim 7473); NEW badge + "Did you know?" newest-first DONE 2026-12-14. 2026-12-15: added "halfdate" (Muslim 6694 + 6693). 2026-12-16: added "angelroad" (Muslim 6549 + 6548). 2026-12-17: added "thornbranch" (Bukhari 2472, Muslim 6669/6670/6671). 2026-12-18: added "loudvoice" (Thabit bin Qays: Quran 49:2, Bukhari 3613/4846/2845, Muslim 314/315). Next day: add the next story with an ADDED date in stories_wonders.py.) EVERY DAY FIRST (Aamir's request, 14 Dec 2026): add ONE new "Stories you won't believe are true" story (cat "wonders") in EN/UR/AR, written into stories_wonders.py (+ urdu_e.py, arabic_s21.py), appended to WONDER_ORDER. Rules: only from sahih hadith (Bukhari/Muslim first) or the Quran, every detail checked against data/h/*-en.json by number before writing; Arabic checked with check_arabic.py; the tag is a one-line hook with a twist; end each story with what we learn. Ideas not used yet (verify each one in the books first; skip any you cannot find): the two angels of Babylon (Quran), the youngest martyr Umayr, the man who asked for the Prophet's cloak as his shroud (Bukhari), the Jew boy who became Muslim on his deathbed (Bukhari). Also show a small NEW badge for stories added in the last 3 days (add an "added" date field) and make "Did you know?" prefer the newest story on the first visit of the day.
1. DONE 2026-12-14 (share picture + text). Share button on ayah, hadith and story parts (copies text + source + app link; uses navigator.share on phones).
2. Ayah of the day DONE 2026-12-14; Hadith of the day still to do. "Ayah of the day" and "Hadith of the day" card on home (sahih only, rotates by date, all 3 languages).
3. Hijri date next to the prayer bar (Umm al-Qura calendar via Intl, en/ur/ar).
4. Qibla direction (compass from location, falls back to a degree number).
5. Tasbih counter page (33/33/34 after salah, saved on device).
6. Remember font size per section; larger default Arabic on phones if tests show it fits.
7. Speed: lazy-load slide images, check first-load size on phone.
8. Accessibility: labels on icon buttons, focus outlines, contrast check.
9. Search: show "did you mean" for misspelled English words; Urdu-script search tests.
10. More duas from sahih sources (morning/evening adhkar, before sleep, anxiety, exams) in all 3 languages.
11. Proof-read pass: one story per day in Urdu and Arabic for typos and consistency.
12. Offline: pre-cache the hadith book the user opens most.
