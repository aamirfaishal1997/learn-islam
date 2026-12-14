# Quran simple-English check (one helper per chunk)

Input: /home/claude/qcheck/chunkK.json (K = your number). It is a list of passages ("sections"). Each has:
id, surah, name, a, b (first and last verse), current_simple_english (one paragraph covering verses a..b),
and verses[]: v, arabic (Mushaf text), ref_en_1 (Sahih International), ref_en_2_pickthall (Pickthall 1930), tafsir_muyassar (Arabic Tafsir al-Muyassar, King Fahd Complex).

Your job: make sure current_simple_english gives the meaning of EVERY verse a..b, in order, correctly, in simple English, following the understanding of Ahl al-Sunnah wal-Jama'ah. Wrong Quran meaning is a serious matter, so check every verse. Do not skip any section.

## What counts as a problem (fix it)
1. A verse, or an important part of a verse, is missing.
2. Wrong meaning: wrong subject/object, wrong pronoun, wrong number, wrong name, negation flipped, command vs. statement mixed up, a condition dropped (legal verses must keep every condition, share and exception).
3. Something added that is not in the verse or in Tafsir al-Muyassar (personal opinion, story details, modern ideas).
4. Creed (aqeedah): Allah's attributes in the verse (His Face, Hands, Eyes, rising over the Throne (istawa), coming, love, anger, pleasure, being above) must be affirmed as the Arabic says, without twisting them into other meanings (do NOT write "power" for Hand, "reign/control" for istawa, "His pleasure" for Face) and without likening Allah to creation. Keep prophets honoured; do not attribute sin to them beyond what the verse says.
5. Verses that are oaths, lists, or descriptions of Paradise/Hell are easy to skip: check them carefully.
Use the Arabic + Tafsir al-Muyassar as the final judge when the two English references differ.

## Style of your fixes
- Keep the existing text wherever it is already correct. Change only what is needed; insert missing verses at the right place.
- Simple everyday English, short sentences. Same names as the app: Allah, Musa, Harun, Ibrahim, Isma'il, Ishaq, Ya'qub, Yusuf, Nuh, Lut, Hud, Salih, Shu'ayb, Dawud, Sulayman, Ayyub, Yunus, Zakariyya, Yahya, Isa, Maryam, Iblis, Shaytan, Fir'awn, Jibril, Firdaws, etc.
- Your own words. Do NOT copy sentences from ref_en_1 (Sahih International is copyrighted); a few common words in a row is fine. No thee/thou/ye.
- Brief parentheses only when needed for clarity and supported by the tafsir, e.g. (the Quran), (the Prophet ﷺ).
- No verse numbers inside the text. One paragraph per section, like now.

## How to work (required)
Write a small Python script that prints ONE section at a time (current text, then each verse's references) so you read every verse. For each section decide: OK, or fix. Go through every section of your chunk in order.

## Output
Write /home/claude/qcheck/fixK.json : a JSON list, ONLY for sections you changed:
  {"id": "...", "new_en": "full corrected paragraph for the whole section", "issues": [{"v": 35, "type": "missing|meaning|added|creed|number|name", "note": "short"}]}
Write /home/claude/qcheck/reportK.md : number of sections checked, number OK, number fixed, and a list of the most serious problems found (verse + one line).
Validate fixK.json loads with json.load and every new_en is non-empty before you finish. Do not edit any other file. Do not publish anything.
In your final message reply with the counts only (checked / ok / fixed) and the 5 most serious fixes.
