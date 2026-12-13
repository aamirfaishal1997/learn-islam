# Guide for helpers writing content for the "Learn Islam" app

The app is at /home/claude/app. Data: data/quran.json (surahs: n, name, total, v = Uthmani Arabic per verse,
p = Pickthall English per verse, secs = ruku sections), data/h/<book>-en.json (hadith: rows [number, english, grades, chapter, grade_cat]),
books: bukhari, muslim, abudawud, tirmidhi, nasai, ibnmajah, malik, nawawi, qudsi, dehlawi. Sahih Muslim numbers are this dataset's own numbering.

## Hadith lookups
/home/claude/hf2.py defines find(label, regex, books, n). Use it like:
  python3 -I - <<'X'
  exec(open('/home/claude/hf2.py').read())
  find("label", r"regex", ('bukhari','muslim'), 3)
  X
Before citing any hadith number, READ its full text in data/h/<book>-en.json. If it is not sahih (row[4] != 'sahih'), say its grade.

## A. Quran simple-meaning files (sections_q_*.py)
Python file with three variables, same format as /home/claude/app/sections5.py (read it first as the model):
  INTRO = {surah_number: ("English title", "one or two sentence summary")}
  SEC = [(surah, from_verse, to_verse, "Heading" or None, "one connected paragraph of meaning"), ...]
  NOTES = {"surah:verse": "short factual note"}
Rules: plain everyday English, faithful to the Arabic meaning, own words (do not copy Pickthall), no added opinion; legal verses precise.
Sections follow the ruku breaks in quran.json (merge or split by theme). Every verse 1..total covered exactly once.
Check coverage with a script before finishing. Do not edit quran.json.

## B. Story files (deep_*.py)
Python file: DEEP = {id: dict(tag="one line", parts=[(label, heading, text), ...], q=["surah:verse" or "surah:a-b", ...], h=[(book, "number"), ...])}
Labels: Q (Quran), H (sahih hadith), HH (hadith, grade stated), HIS (history books), DIFF (scholars differ), NC (not confirmed / Isra'iliyyat / folklore).
Combos allowed: "Q / H". Existing short versions are in stories1.py, stories2.py, stories3.py, deep1.py, deep1b.py, deep2.py: read and expand.
Length: MORE THAN 3 PAGES: 1,500 to 3,000 words per entry (places: full history from earliest times to today, not only Islamic).
Where trusted sources are truly few, do not invent: say so, and expand only with verses explained, scholars' discussion and lessons.
Point of view: Quranic and Islamic, mainstream Sunni scholarship, other Muslim views noted fairly. Honest history. Plain simple English.
Check with: python3 -I /home/claude/app/check_deep.py <your file>   (must print ERRORS: 0).

## Do NOT
Edit any file other than your own output file. Run build_stories.py or merge_quran.py. Publish anything. Write song lyrics or copy translations.
When done, report each surah / id and word counts.

## C. Urdu translation of stories (urdu_*.py)
Source: /home/claude/app/data/stories.json (items: id, title, tag, parts = [label, heading, text]). Translate the CURRENT text there.
Output Python file: UR = {id: dict(title="Urdu title", tag="Urdu tag line", parts=[("Urdu heading", "Urdu text"), ...])}
- parts must have EXACTLY the same number and order as the English parts of that id (labels are not translated; the app keeps them).
- Clear, simple, everyday Urdu (Nastaliq/Arabic script), easy for ordinary readers, not heavy literary Urdu.
- Honorifics: ﷺ for the Prophet, علیہ السلام for prophets, رضی اللہ عنہ / عنہا for companions.
- Quran verse references like (3:59) and hadith references like (Bukhari 3364) stay as they are, in English digits.
- Translate faithfully; do not add or remove facts. Keep names in their usual Urdu spelling (موسیٰ, عیسیٰ, ابراہیم, ...).
- Save after every few entries so nothing is lost; keep the file valid Python.
- Check: for every id, len(UR[id]['parts']) == number of English parts in stories.json. Print a table of id, parts, OK.
Do not edit any other file. Do not publish.
- C extra: in Urdu text write hadith book names in Urdu (بخاری، مسلم، ترمذی، ابو داؤد، نسائی، ابن ماجہ). No English or Latin-letter words at all, not even in brackets. Numbers stay as English digits.
