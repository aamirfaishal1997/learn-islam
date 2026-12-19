# Learn Islam app: work plan and progress

Artifact slug: f7f0d08f-a878-4526-86a0-dec801967e2d  (publish with publish_files, mode "patch", base_version = last version)
Last published version: 1796545992-3fae
Local test server: cd /home/claude/app && (nohup python3 -m http.server 8765 >/dev/null 2>&1 &)

## USER FEEDBACK (most important, 6 Dec 11:23)
Stories and places were too short ("one-liners"). The user wants EVERY story, person and place as a FULL, detailed account with
ALL information available from trusted sources, without him having to ask for each detail. Example of what was missing:
Damascus only said "Isa descends here"; Egypt only "land of Musa"; Sulayman did not mention the jinn building for him
(maharib, statues, basins), the wind, Bilqis's throne, building Bayt al-Maqdis.
Standard now: like deep1.py (Isa 20 parts, Sulayman 18, Egypt 14, Damascus 9). Cover every Quran passage about the subject,
every relevant sahih/hasan hadith (verify number + text in data/h first, show grade), and the main history (classical + modern).
Label every part (Q, H, HH, HIS, DIFF, NC). Places: full history from earliest times to today + every Quran/hadith link.

## NEW LENGTH STANDARD (user, 11:31): every topic MORE THAN 3 PAGES (aim 1,500 to 3,000 words).
- Places: full history from earliest times to today (geography, ancient peoples, every Quran/hadith link, Islamic history,
  landmarks, scholars, later history, today), not only Islamic/Quranic history.
- Stories/people: background, full narrative step by step, every relevant verse explained, every relevant hadith
  (verified, with grade), scholars' explanations and differences, lessons, related places, what happened after.
- Where trusted sources truly have little (e.g. Idris, Dhul-Kifl, Ishaq, Ilyas, Al-Yasa), do NOT invent: expand with the
  verses explained, scholars' discussion, historical background and lessons, clearly labelled, and say plainly sources are few.
- Entries done so far (deep1, deep1b, deep2) are 400 to 1,600 words: they must be EXPANDED to the new standard too (deep*_x.py).
- Mughal Empire: user asked why it is included. Answered; waiting on whether to keep it.

## Done
- Quran Arabic all 114 + Pickthall fallback; hadith 10 books; search + topics; Stories 104 entries; Places 29; Timeline; Words.
- Simple meaning: 76 surahs (1, 2 partial, 18, 36, 43-114). Files sections.py, sections2-5.py.
- Detailed (deep) entries: isa, sulayman, damascus, egypt (deep1.py). build_stories.py merges deep*.py and checks refs.

## 11:37 QURAN HELPERS: 7 more helpers write sections_q_a.py (37-42), _b (19-25), _c (26-35), _d (10-17), _e (6-9), _f (3-5), _g (2 full).
Merge each with: python3 -I merge_quran.py sections_q_X.py, test, publish data/quran.json. No more scheduled send_later runs needed:
merge and publish as each helper's completion notification arrives.

## 11:35 HELPERS: 7 parallel helpers are writing ALL stories/places at 3+ pages into deep_a_prophets1.py, deep_b_prophets2.py,
deep_c_seerah.py, deep_d_people.py, deep_e_unseen.py, deep_f_history.py, deep_g_places.py. When each finishes:
check_deep.py it, then build_stories.py, test, publish data/stories.json. Main thread / scheduled runs do ONLY the Quran batches
(Q2 37-42, Q3 19-35, Q4 10-17, Q5 6-9, Q6 3-5, Q7 rest of 2) until all helpers are merged.

## Remaining work, in this order (D-items now handled by helpers) (alternate deep-story batches with Quran batches)
D1. DONE (first pass, needs expansion to 3+ pages): adam..yusuf -> deep2.py; also deep1b.py: dajjal, badr, uhud, khandaq
Q2. Quran: 37-42 -> sections6.py
D2. Deep: ayyub, shuayb, musa, harun, dhulkifl, dawud, ilyas, alyasa, yunus, zakariya, yahya, maryam -> deep3.py
D3. Deep: muhammad (full seerah, very detailed), khulafa (abubakr, umar, uthman, ali) -> deep4.py
Q3. Quran: 19-35
D4. Deep: quran stories (khidr, dhulqarnayn, kahf, luqman) + people (13 entries) -> deep5.py
D5. Deep: unseen (6) + endtimes (mahdi, dajjal, yajuj, isareturn, minorsigns, majorsigns) -> deep6.py
Q4. Quran: 10-17
D6. Deep: empires (8) + events (8) -> deep7.py
D7. Deep: places (all except damascus, egypt) -> deep8.py
Q5. Quran: 6-9
Q6. Quran: 3-5
Q7. Quran: rest of 2
Then: way-of-life section, more biographies (more sahabah, tabi'in, scholars, rulers), in-app map, Arabic root search.

## How each Quran batch is done
- sectionsN.py with INTRO, SEC (surah, from, to, heading, paragraph), NOTES. Plain English, faithful, every verse covered once.
- Merge into data/quran.json with the coverage assert (same code as used for sections5.py). Test, publish data/quran.json.

## How each deep batch is done
- deepN.py with DEEP[id] = dict(tag=..., parts=[(label, heading, text)...], q=[...], h=[(book, num)...]).
- Look up hadith with /home/claude/hf2.py (find()) and read full text before citing. Muslim numbering is this dataset's.
- python3 -I build_stories.py (asserts refs), test, publish data/stories.json.
- 11:43 sections_q_d.py (10-17) DONE and merged; do NOT start a new 10-17 helper.

## 14:40 USER: STOP. All helpers stopped, scheduled task deleted. Do NOT start helpers or scheduled tasks until the user says so.
Last published version: 1796557018-6f0f (cosmic Islamic theme). Helper guide for restarting later: HELPER_GUIDE.md.
Still to do when user resumes: sections_q_c (26-35), sections_q_e (5-9), deep_b (Ayyub..Isa etc.), deep_d (people), deep_g (places),
end-times entries, remaining events (badr..jerusalem637 expansion), expand umar/uthman/ali.
- 17:15 Added Urdu (Junagarhi Quran in quran.json field u; 7 hadith books data/h/*-ur.json) + Listen buttons (browser speech). App is PUBLIC now:
  every publish must pass shared_live "public" and artifact_title "Learn Islam". Last version 1796566553-966d. Still paused for content helpers.
- 17:21 USER: stories/places get Urdu TEXT ONLY (no audio). Story Listen button removed. Plan agreed: step 1 Quran 15 surahs; step 2 English stories 2a-2f;
  step 3 Urdu text for stories (prophets first); step 4 scholar review + copyright. One helper at a time, only when user says "start".
- 17:24 USER: KEEP English+Urdu audio on Quran and hadith as is. Stories/places (no audio yet): Urdu text + Urdu audio only, no English audio (step 3).
- STEP 1 DONE: all 114 surahs simple English (sections_q_e 5-9, sections_q_c 26-35 merged). Next: step 2 (2a..2f) when user says start.
- Dec 6: Language switch added (English / اردو at top). Urdu mode = RTL, no English anywhere; untranslated stories/places/words show "translation coming". English mode unchanged. Script: add_lang.py. build_stories.py cleans Latin words/book names in Urdu (urc). Published 1797171875-62c9 with 11 Urdu prophet stories.
- Dec 6 17:59: user said stop. Part-2 Urdu helper stopped. urdu_b.py partial (not built/published). Resume only when user asks.
- Dec 6: Duas tab added (health, rizq, barakah, hidayah: 21 duas; Umrah guide 7 steps men/women). Files duas_src.py -> build_duas.py (checks Arabic vs source) -> data/duas.json; UI add_duas_ui.py. Published 1797171875-62c9. 'hiyah' read as hidayah.
- Dec 6: Umrah moved to its own top tab (#umrah). Published 1797171875-62c9.
- Dec 6: Umrah page Men/Women buttons (store umrahWho). Published 1797171875-62c9.
- Dec 6: Short link made by user: https://is.gd/AamirFaishal -> app (checked, 302 to artifact URL).
- Dec 6: Describe-it search (2+ words: stopwords removed, stemming, number words, small SYN map, IDF ranking via dscore/drank) + Google 'search by meaning' button (sunnah.com/quran.com). Script add_smart_search.py. Published 1797171875-62c9. Semantic AI model option deferred (HF blocked; npm third-party MiniLM packages exist).
- Dec 6: urdu_b.py renamed hold_urdu_b_partial.py (38 unchecked entries) so builds skip it until user resumes. Delhi place removed (REMOVED set in build_stories.py). Search hint changed.
- Dec 6: Back button (in-app stack, parent fallback) + prayer countdown bar (on-device calc, method by timezone, 33 cities, Asr Hanafi toggle; Riyadh matches Umm al-Qura within ~1 min). Script add_back_prayer.py. Published 1797171875-62c9.
- Dec 6: Home page (#home default; mihrab gate with 4 SVG slides Makkah/Madinah/Aqsa/Safa-Marwa), Home + Refresh buttons, bookmarks (🏷️/🔖 on Quran passages, hadith cards, stories; list on home), auto-saved reading place (pos_q verse, pos_s/pos_h scroll), prayer location automatic via geolocation (fallback timezone city; manual pick stays manual). Scripts add_home.py. Published 1797171875-62c9.
- Dec 6: Back shown on every page except home (falls back to home); Asr choice is a dropdown (Standard/Hanafi). Published 1797171875-62c9.
- Dec 6: Save button text + gold burst effect; home icon ۞; top row tightened. Published 1797171875-62c9. Real photos: blocked (wikimedia/unsplash unreachable); waiting for user to attach photos.
- Dec 6: Loading screen (gold 8-point star, Bismillah, shimmer bar; fades after first render, min 0.7s, failsafe 15s). Published 1797171875-62c9.
- Dec 6: Tap an ayah -> 'Save ayah N' popup (exact ayah bookmark, gold underline, continue jumps + highlights); big SVG home star button. Published 1797171875-62c9. Next: helper drawing detailed SVG slides into slides/*.svg.
- Dec 6: User said loader star looked like Star of David: replaced loader + home icon with gold mosque (dome, crescent, minarets). Avoid two-squares star shapes. Published 1797171875-62c9.
- Dec 6: Refresh button same size/gold style as Home (SVG arrow, spins on tap). Published 1797171875-62c9.
- Dec 6: Detailed SVG slides (slides/*.svg by helper) in home gate; gate badge now crescent (no 8-point stars anywhere visible). Published 1797171875-62c9.
- Dec 6: 10 more slides (arafat mina hira quba qiblatayn uhud hagiasophia cordoba desert fajr) -> 14 total with EN/UR captions. index.html ~448KB. Published 1797171875-62c9.
- Dec 6: Arabic tafsir toggle (Tafsir al-Muyassar, King Fahd Complex, fawazahmed0 ara-kingfahadquranc via GitHub raw) -> data/tafsir-ar.json 2.5MB lazy-loaded; button 'Arabic tafsir' in Quran toggles. Full Arabic UI mode NOT built (user chose tafsir). Published 1797171875-62c9.
- Dec 7: Umrah step 4 'cover shoulder (men)' moved from shared text to Men box. Published 1797171875-62c9.
- Dec 7: Added slides/qibli.svg (Al-Aqsa Qibli mosque) as slide 3; golden dome slide renamed 'Dome of the Rock'. 15 slides. Full QA run (268 routes en + ur set): 0 problems. Published 1797171875-62c9.
- Dec 7: Home slideshow swipe (touch), arrows, tappable dots; pauses 8s after manual change. Published 1797171875-62c9.
- Dec 7: Home gate = scalloped ogee multifoil arch (clipPath #gateClip + gframe svg w/ circle lattice), Dua/Umrah titles = gold cartouche banners. Girih pattern skipped (star shapes). User's Adobe Stock refs used for shapes only. Published 1797171875-62c9. Slides helper in progress (8/15 new done at 00:57).
- Dec 7: Arch made shallower (inner scale_y .62, outer .52) so minarets not cut; all 15 slides checked. Published 1797171875-62c9.
- Dec 7: 30 slides total; only makkah inline, rest in data/slides.json loaded 0.6s after home shows (index 306KB). Published 1797171875-62c9.
- Dec 7: Removed desert, rain, fajr slides (user request) -> 27 slides. Published 1797171875-62c9.
- Dec 7: Slide dots hidden (keep curiosity); swipe + arrows remain. Published 1797171875-62c9.
- Dec 7: Gate moon badge removed; gate margin-top 26px; arch paths offset down (inner scale .60 off .045, outer .50 off .035) so top lobes not trimmed. Published 1797171875-62c9.
- Dec 7: Arch top now pointed ogee (scalloped sides + inward Bezier rise to sharp apex). Published 1797171875-62c9.
- Dec 7: Slides padded with 34 units of matching sky on top (viewBox 0 -34 320 234, data-padded) so arch doesn't touch minarets. Published 1797171875-62c9.
- Dec 7: About page maker card (Made by Aamir Faishal, why, report mistakes, email aamir.faishal@outlook.in + LinkedIn, privacy note) EN+UR. No phone. Published 1797171875-62c9.
- Dec 7: Floating round gold Back button (#fback) bottom-left (RTL right), shows when header scrolled off and not on home. Published 1797171875-62c9.
- Dec 7: Some users couldn't open is.gd links ('connection interrupted'). Verified artifact opens signed-out in built-in browser. GitHub connected (aamirfaishal1997) but decided NOT to move to GitHub Pages (public files + old links). Keep claude.ai hosting; share full link as fallback. Don't delete artifact or turn off public.
- Dec 7: MOVED TO ALSO HOST ON GITHUB PAGES: https://aamirfaishal1997.github.io/learn-islam/ (repo aamirfaishal1997/learn-islam, public, branch main root, .nojekyll). Clone at /home/claude/learn-islam. TO UPDATE: copy /home/claude/app/index.html + data/* into the clone, commit, git push (push works via Claude GitHub App on that repo). Keep claude.ai artifact updated too (old is.gd links point there). Pages API blocked through proxy; settings changed in browser pane.
- Dec 7: Travel duas group (8: leaving home AD5095, riding AD2602, safar M3275, Nuh 11:41, stopping M6878, farewell AD2600, for traveller T3444, return M3275). Published claude 1797171875-62c9 + GitHub push.
- Dec 13: Umrah duas & niyyah group (umrahdua, 10 items: niyyah M2995, ishtirat B5089, talbiyah B1549, enter masjid M1652, rabbana AD1892, maqam 2:125, zamzam IM3062, safa start + dhikr M2951, leave masjid M1652); link card on Umrah page. Published 1797171875-62c9 + GitHub.
- Dec 13: About line: all sources Ahl al-Sunnah wal-Jama'ah (EN+UR). Published + GitHub.
- 2026-12-13: Arabic mode (العربية) added: Arabic UI via ar_i18n layer, Arabic search (Quran+hadith), Tafsir al-Muyassar shown by default, Arabic About; stories/places/timeline/words/umrah show 'coming soon'. Published artifact + GitHub.
- 2026-12-13: Urdu now 103/103 (urdu_b from hold file, urdu_c events, urdu_d places). Arabic: arabic_*.py -> e.arb via build_stories; swapST() swaps e.ur in AR mode. arabic_places.py done (28). Remaining Arabic: prophets, quran, khulafa, people, unseen, endtimes, empires, events; words; umrah guide.
- 2026-12-13: USER ORDER: finish ALL Arabic first, then Urdu. Arabic stories method: write arabic_sN.py (AR dict, same parts count as English),
  Quran quotes ONLY inside ﴿ ﴾ with exact Quran wording, hadith quotes inside « » with exact wording from data/h/*-ar.json, else reported speech.
  Run: python3 -I check_arabic.py  (must say hard problems 0; check QUOTE NOT IN BOOKS lines by hand). Then build_stories.py, publish stories.json + git push.
  Done Arabic: places(28), s1 short prophets+quran stories(16), s2 idris ishaq, s3 hud salih lut = 49/103. s4 ismail yaqub, s5 yusuf sulayman, s6 adam nuh, s7 ibrahim isa = 57/103. s8 muhammad, s9 short people/signs/events, s10 abubakr umar, s11 uthman ali = 83/103. s12-14 unseen done = 89. LEFT: dajjal, empires x8, hijrah badr uhud khandaq hudaybiyyah.
  TODO Arabic: adam nuh ibrahim ismail yaqub yusuf sulayman isa muhammad; khulafa, people, unseen, endtimes, empires, events; Words tab; Umrah guide.
- 2026-12-13 (night): ARABIC COMPLETE 103/103 stories (arabic_s1..s20 + arabic_places), Umrah guide (umrah_ar.py -> tar/tx/mx/wx in duas.json), Words (GLOSSARY_AR in topics.js), stories back in Arabic search. QA 0 problems en/ur/ar. NEXT: Urdu Words tab (still 'coming soon' in Urdu).
- Urdu Words tab done (GLOSSARY_UR). Everything now in EN/UR/AR.
- 2026-12-14: readers counter at top (countapi.mileshilliard.com key aamirfaishal-learn-islam-readers, 1 hit per browser via localStorage li_counted; hidden if unreachable). Live 'online now' not possible for public on Claude link (room capability excludes public-link viewers).
- 2026-12-14: new top bar: home | title+readers | install icon | menu (EN/اردو/ع ▾ with languages, install, refresh). Back = floating gold button only. Backup template_before_hdr.html. Tests: open #menubtn before clicking #langsw [data-lang].
- 2026-12-14: hook features: 16 wonder stories (cat wonders, EN/UR/AR: stories_wonders.py, urdu_e.py, arabic_s21.py), home streak + Did you know + Ayah of the day + wonders swipe row + share-app button, end-of-story share + next-story teaser, Share picture (1080x1920 status card, canvas) for ayah popup/hadith/story/app. Places card removed from Stories list (Places tab stays). sw cache v5.
- 2026-12-14: Hajj tab (data/hajj.json from hajj_src.py via build_hajj.py; renderHajj with SVG journey map, day chips, play animation; types, miqat, ihram, days 8-13, rules, women, mistakes, duas, ayat; EN/UR/AR). Install button now everywhere; on Claude link it opens github page with ?lang=. ?lang= param sets language. Readability CSS over galaxy (stronger text, darker cards, text-shadow). sw v6.
- 2026-12-14: Quran simple English verse-by-verse check (8 helpers, all 6236 verses vs Arabic, Muyassar, Sahih Intl, Pickthall): 160 sections fixed (missing verses/endings, meaning, creed), names normalised (Fir'awn, Isma'il, Ya'qub, Zakariyya, Shu'ayb). Fixes kept in quran_fixes.json and re-applied by merge_quran.py. Arabic/Urdu/tafsir verified letter-identical to fawazahmed0 editions. AOD has own modern English (AOD_EN); Pickthall elsewhere passed through modEn. sw v7.
- 2026-12-14 (evening run): new wonder story "The cloud that knew his name" (cloudgarden, Muslim 7473, EN/UR/AR, checked against muslim-en/ar/ur 7473; check_arabic 0). ADDED dict in stories_wonders.py -> e.added in stories.json; NEW badge (3 days) on home swipe row (new first), Did you know (prefers newest unread on first visit of the day, key li_dyk_day) and category list. QA 0, no sideways 390/1366. sw v8. Published artifact 1797271249-5f69 + GitHub. Noticed (not fixed, all stories): source "(مسلم 1234)" at end of Arabic/Urdu paragraphs shows a flipped bracket in RTL.
- 2026-12-15: Tawaf and Sa'i counter (#umrah-counter, renderCounter/tc* in template; EN/UR/AR; tap or hold, per-round timer, ETA, pause, guard, history in li_tc; duas reused from duas.json umrahdua). Links on Umrah page, Hajj page, home tile. Published artifact 1797334586-66db + GitHub.
- 2026-12-15 (evening run): new wonder story "Half a date" (halfdate, Muslim 6694, with the one-date version Muslim 6693; EN/UR/AR, checked against muslim-en/ar/ur; check_arabic hard 0). Fixed qa.py: umrah-counter route was reported as a broken link (test gap from the counter change). QA 0, no sideways 390/1366. sw v9. Published artifact 1797357853-f2b7 + GitHub.
- 2026-12-16 (evening run): new wonder story "The angel on the road" (angelroad, Muslim 6549, with the shade hadith Muslim 6548; EN/UR/AR, checked against muslim-en/ar/ur; Arabic dialogue quoted exactly in « »; check_arabic hard 0). QA 0, no sideways 390/1366, header OK. sw v10. Published artifact 1797443973-0a9b + GitHub. Note: artifact publish warns that the share-picture download link does nothing on the Claude link (would need the downloads capability); works on GitHub Pages.
- 2026-12-17: Counter now counts every opening (views) and shows live readers (per-minute check-in key aamirfaishal-li-live-<minute>, max of this and last minute, refreshed every 30s, reloads in the same tab not double counted). qa.py stubs countapi. sw v11.
- 2026-12-17 (evening run): new wonder story "The thorny branch" (thornbranch, Bukhari 2472 + Muslim 6669, 6670, 6671; EN/UR/AR, checked against bukhari/muslim en/ar/ur; Arabic quotes exact in « »; check_arabic hard 0). QA 0, no sideways 390/1366, header OK. sw v12. Published artifact 1797530280-b3d6 + GitHub.
- 2026-12-18: Fonts: Quran text now KFGQPC Uthmanic Hafs (official Madinah Mushaf font, fonts/kfgqpc-hafs.woff2); other Arabic (hadith, duas, stories, Words, Arabic mode UI) Scheherazade New 400/700 (clear large harakat). Urdu stays Amiri. Fonts precached in sw v12. Both fonts cover every character in the data (checked with fontTools).
- 2026-12-18: Option 2 for all Arabic: KFGQPC Hafs for every Arabic text (ArHafs face with unicode-range so ، ؛ ؟, numbers and ﷺ fall back to Scheherazade New). Quran keeps full QHafs (verse-number ornaments). Urdu unchanged. sw v14.
- 2026-12-18 (evening run): new wonder story "The voice that was too loud" (loudvoice: Thabit bin Qays and Quran 49:2; Bukhari 3613, 4846, 2845, Muslim 314, 315; EN/UR/AR, checked against bukhari/muslim en/ar/ur; verse text from data/quran.json (app English, Junagarhi Urdu, Arabic in ﴿ ﴾); check_arabic hard 0). QA 0, no sideways 390/1366, header OK. sw v15. Published artifact 1797616798-bbf4 + GitHub.

- 2026-12-19 (evening run): new wonder story "The boy who looked at his father" (jewishboy: the Jewish boy who served the Prophet, fell ill and embraced Islam when his father said "Obey Abul-Qasim"; Bukhari 1356, 5657; EN/UR/AR, checked against bukhari en/ar/ur; Arabic quotes exact in « »; check_arabic hard 0). QA 0, no sideways 390/1366, header OK. sw v16. Published artifact 1797703185-cc7b + GitHub.
