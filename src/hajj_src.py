# Hajj content: English, Urdu, Arabic. Lines inside a text are separate points (rendered as a list).
def L(en, ur, ar): return {"en": en, "ur": ur, "ar": ar}
def H(b, n): return {"t": "h", "b": b, "n": str(n)}
def Q(s, a, b=None): return {"t": "q", "s": s, "a": a, "b": b or a}

INTRO = dict(
 title=L("Hajj, from start to end", "حج، شروع سے آخر تک", "الحج من أوله إلى آخره"),
 text=L(
  "Hajj is the fifth pillar of Islam: a journey to Makkah in the month of Dhul Hijjah to worship Allah at set places on set days, following the way of the Prophet ﷺ.\n"
  "It is fard (obligatory) once in a lifetime on every Muslim who is adult, sane and able: healthy enough, with enough money for the journey and for the family left at home, and a safe way to get there.\n"
  "Whoever does Hajj for Allah without intimacy with the spouse and without sin returns free of sins like the day his mother gave birth to him, and the reward of an accepted Hajj (mabrur) is nothing less than Paradise.\n"
  "A woman travels for Hajj with a mahram (husband, or a man she can never marry). Scholars differ on some details of this; ask a scholar for your case.",
  "حج اسلام کا پانچواں رکن ہے: ذوالحجہ کے مہینے میں مکہ کا سفر، تاکہ مقررہ دنوں میں مقررہ جگہوں پر نبی ﷺ کے طریقے کے مطابق اللہ کی عبادت کی جائے۔\n"
  "یہ زندگی میں ایک بار ہر اس مسلمان پر فرض ہے جو بالغ، عاقل اور استطاعت رکھتا ہو: صحت ہو، سفر کا خرچ اور پیچھے گھر والوں کا خرچ ہو، اور راستہ محفوظ ہو۔\n"
  "جو اللہ کے لیے حج کرے، نہ بیوی سے قربت کی بات کرے اور نہ گناہ کرے، وہ گناہوں سے ایسے پاک لوٹتا ہے جیسے آج ماں نے جنا ہو، اور حجِ مبرور کا بدلہ جنت ہی ہے۔\n"
  "عورت حج کا سفر محرم (شوہر، یا ایسا مرد جس سے کبھی نکاح نہ ہو سکے) کے ساتھ کرے۔ اس کی بعض تفصیلات میں علماء کا اختلاف ہے؛ اپنے معاملے میں کسی عالم سے پوچھیں۔",
  "الحج هو الركن الخامس من أركان الإسلام: سفر إلى مكة في شهر ذي الحجة لعبادة الله في أماكن معيّنة وأيام معيّنة، على هدي النبي ﷺ.\n"
  "وهو فرض مرة واحدة في العمر على كل مسلم بالغ عاقل مستطيع: صحيح البدن، يملك نفقة السفر ونفقة أهله الذين يتركهم، وطريقه آمن.\n"
  "من حجّ لله فلم يرفث ولم يفسق رجع من ذنوبه كيوم ولدته أمه، والحج المبرور ليس له جزاء إلا الجنة.\n"
  "وتسافر المرأة للحج مع محرم (زوج أو رجل يحرم عليها نكاحه على التأبيد). وللعلماء تفصيل في بعض المسائل؛ فاسألي عالمًا عن حالتك."),
 refs=[Q(3, 97), H("muslim", 102), H("bukhari", 1521), H("bukhari", 1773), H("bukhari", 1862)])

TYPES = [
 dict(id="tamattu", name=L("Tamattu", "تمتع", "التمتع"), niy="لَبَّيْكَ عُمْرَةً … ثُمَّ: لَبَّيْكَ حَجًّا",
  text=L("Put on ihram for Umrah only, in the months of Hajj.\nDo the Umrah, then shave or trim your hair and come out of ihram. Live normally in Makkah.\nOn 8 Dhul Hijjah put on ihram again for Hajj, from where you are staying.\nA sacrifice (hady) is required. If you cannot afford it, fast 3 days during Hajj and 7 days after you return home.\nMost pilgrims who come from outside Makkah do this type.",
         "حج کے مہینوں میں صرف عمرہ کا احرام باندھیں۔\nعمرہ کریں، پھر بال منڈوائیں یا کٹوائیں اور احرام کھول دیں۔ مکہ میں عام طرح رہیں۔\n8 ذوالحجہ کو جہاں ٹھہرے ہیں وہیں سے حج کا احرام دوبارہ باندھیں۔\nقربانی (ہدی) واجب ہے۔ اگر طاقت نہ ہو تو 3 روزے حج کے دنوں میں اور 7 گھر لوٹ کر رکھیں۔\nباہر سے آنے والے اکثر حاجی یہی حج کرتے ہیں۔",
         "يُحرم بالعمرة وحدها في أشهر الحج.\nيؤدي العمرة، ثم يحلق أو يقصّر ويتحلّل، ويبقى في مكة حلالًا.\nوفي اليوم الثامن من ذي الحجة يُحرم بالحج من مكانه الذي هو فيه.\nويجب عليه الهدي، فإن لم يجد صام ثلاثة أيام في الحج وسبعة إذا رجع إلى أهله.\nوهو نسك أكثر الحجاج القادمين من خارج مكة."),
  refs=[Q(2, 196), H("bukhari", 1568)]),
 dict(id="qiran", name=L("Qiran", "قِران", "القِران"), niy="لَبَّيْكَ عُمْرَةً وَحَجًّا",
  text=L("Put on ihram for Umrah and Hajj together.\nStay in ihram all the way until the 10th of Dhul Hijjah.\nOne tawaf and one sa'i count for both, as most scholars say (the Hanafi school says two).\nA sacrifice (hady) is required.\nMost scholars say this is what the Prophet ﷺ did, because he brought his sacrificial animals with him.",
         "عمرہ اور حج کا احرام ایک ساتھ باندھیں۔\n10 ذوالحجہ تک احرام ہی میں رہیں۔\nاکثر علماء کے نزدیک ایک طواف اور ایک سعی دونوں کے لیے کافی ہے (حنفی مسلک میں دو)۔\nقربانی (ہدی) واجب ہے۔\nاکثر علماء کہتے ہیں کہ نبی ﷺ نے یہی حج کیا، کیونکہ آپ قربانی کے جانور ساتھ لائے تھے۔",
         "يُحرم بالعمرة والحج معًا.\nويبقى محرمًا حتى يوم النحر، العاشر من ذي الحجة.\nويكفيه طواف واحد وسعي واحد عند أكثر العلماء (وعند الحنفية طوافان وسعيان).\nويجب عليه الهدي.\nوقال أكثر العلماء إن النبي ﷺ حجّ قارنًا لأنه ساق الهدي."),
  refs=[H("muslim", 3028), H("bukhari", 1785)]),
 dict(id="ifrad", name=L("Ifrad", "اِفراد", "الإفراد"), niy="لَبَّيْكَ حَجًّا",
  text=L("Put on ihram for Hajj only.\nStay in ihram until the 10th of Dhul Hijjah.\nNo sacrifice is required.\nTawaf on arrival (tawaf al-qudum) is sunnah. If you do the sa'i of Hajj after it, you do not repeat sa'i after tawaf al-ifadah.",
         "صرف حج کا احرام باندھیں۔\n10 ذوالحجہ تک احرام میں رہیں۔\nقربانی واجب نہیں۔\nپہنچ کر طوافِ قدوم سنت ہے۔ اگر اس کے بعد حج کی سعی کر لی تو طوافِ افاضہ کے بعد دوبارہ سعی نہیں۔",
         "يُحرم بالحج وحده.\nويبقى محرمًا حتى يوم النحر.\nولا هدي عليه.\nوطواف القدوم سنة، فإن سعى بعده سعي الحج لم يُعد السعي بعد طواف الإفاضة."),
  refs=[H("bukhari", 1562)]),
]
BEST = dict(text=L(
 "All three types are valid; the Companions did all three with the Prophet ﷺ.\nThe Prophet ﷺ told the Companions who had no sacrificial animal with them to make their ihram into Umrah, that is, tamattu. So many scholars say tamattu is best for someone without an animal.",
 "تینوں قسمیں درست ہیں؛ صحابہ نے نبی ﷺ کے ساتھ تینوں طرح حج کیا۔\nنبی ﷺ نے ان صحابہ کو جن کے ساتھ قربانی کا جانور نہیں تھا، احرام کو عمرہ میں بدلنے یعنی تمتع کا حکم دیا۔ اس لیے بہت سے علماء کہتے ہیں کہ جس کے ساتھ جانور نہ ہو اس کے لیے تمتع افضل ہے۔",
 "الأنساك الثلاثة كلها صحيحة، وقد حجّ الصحابة مع النبي ﷺ بها جميعًا.\nوأمر النبي ﷺ من لم يسق الهدي من أصحابه أن يجعلوا إحرامهم عمرة، أي يتمتعوا؛ ولهذا قال كثير من العلماء إن التمتع أفضل لمن لم يسق الهدي."),
 refs=[H("bukhari", 1562), H("bukhari", 1785)])

MIQAT = dict(text=L(
 "The miqat is the boundary where pilgrims must put on ihram before passing it. There are five:\nDhul Hulayfah (Abyar Ali): for people coming from Madinah.\nAl-Juhfah (ihram now from Rabigh): for people of Sham, Egypt and the west.\nQarn al-Manazil (As-Sayl al-Kabir): for people of Najd, Riyadh and Taif.\nYalamlam: for people of Yemen and the south.\nDhat Irq: for people of Iraq.\nPeople living inside these boundaries put on ihram from their home, and people of Makkah from Makkah. If you fly, be ready in ihram before the plane passes the miqat.",
 "میقات وہ حد ہے جہاں سے گزرنے سے پہلے حاجی کو احرام باندھنا ضروری ہے۔ پانچ میقات ہیں:\nذوالحلیفہ (ابیار علی): مدینہ کی طرف سے آنے والوں کے لیے۔\nجحفہ (اب رابغ سے احرام): شام، مصر اور مغرب والوں کے لیے۔\nقرن المنازل (السیل الکبیر): نجد، ریاض اور طائف والوں کے لیے۔\nیلملم: یمن اور جنوب والوں کے لیے۔\nذاتِ عرق: عراق والوں کے لیے۔\nجو ان حدوں کے اندر رہتے ہیں وہ اپنے گھر سے، اور مکہ والے مکہ سے احرام باندھیں۔ ہوائی جہاز سے آئیں تو جہاز کے میقات سے گزرنے سے پہلے احرام میں ہوں۔",
 "الميقات هو الحدّ الذي يجب على الحاج أن يُحرم قبل أن يجاوزه، وهي خمسة:\nذو الحليفة (أبيار علي): لأهل المدينة ومن جاء من جهتها.\nالجحفة (ويُحرم الناس اليوم من رابغ): لأهل الشام ومصر والمغرب.\nقرن المنازل (السيل الكبير): لأهل نجد والرياض والطائف.\nيلملم: لأهل اليمن ومن جاء من الجنوب.\nذات عرق: لأهل العراق.\nومن كان دون هذه المواقيت أحرم من بيته، وأهل مكة من مكة. ومن جاء بالطائرة تهيّأ وأحرم قبل أن تحاذي الطائرة الميقات."),
 refs=[H("bukhari", 1524), H("muslim", 2809)])

IHRAM = dict(text=L(
 "Before ihram: take a bath (ghusl), clip nails, men put perfume on the body (not the sheets).\nMen wear two plain unstitched sheets and sandals that leave the ankles open; the head stays uncovered.\nWomen wear any normal modest clothes with hijab, but no niqab and no gloves.\nMake the intention in your heart and say the talbiyah of your type of Hajj. Then keep saying the talbiyah often.\nForbidden in ihram: perfume, cutting hair or nails, hunting, a marriage contract, intimacy with the spouse, and for men stitched clothes and covering the head.\nAlso avoid all sin, arguing and fighting.\nIf you do a forbidden thing by forgetting or not knowing, most scholars say there is no penalty for most of them. If you need to shave because of illness or lice, the penalty is to fast 3 days, or feed 6 poor people, or sacrifice a sheep.\nIntimacy with the spouse before the standing at Arafah ruins the Hajj, by agreement of the scholars.",
 "احرام سے پہلے: غسل کریں، ناخن کاٹیں، مرد جسم پر خوشبو لگائیں (چادروں پر نہیں)۔\nمرد دو سادہ بغیر سلی چادریں اور ایسی چپل پہنیں جس سے ٹخنے کھلے رہیں؛ سر کھلا رہے۔\nعورتیں کوئی بھی عام باپردہ لباس حجاب کے ساتھ پہنیں، مگر نقاب اور دستانے نہیں۔\nدل میں نیت کریں اور اپنے حج کی قسم کا تلبیہ کہیں۔ پھر کثرت سے تلبیہ کہتے رہیں۔\nاحرام میں منع: خوشبو، بال یا ناخن کاٹنا، شکار، نکاح، بیوی سے قربت، اور مردوں کے لیے سلا ہوا کپڑا اور سر ڈھانپنا۔\nہر گناہ، جھگڑے اور لڑائی سے بھی بچیں۔\nاگر بھول کر یا لاعلمی میں کوئی منع کام ہو جائے تو اکثر علماء کے نزدیک اکثر کاموں پر کوئی کفارہ نہیں۔ بیماری یا جوؤں کی وجہ سے سر منڈوانا پڑے تو کفارہ: 3 روزے، یا 6 مسکینوں کو کھانا، یا ایک بکری کی قربانی۔\nعرفات میں ٹھہرنے سے پہلے بیوی سے قربت حج کو باطل کر دیتی ہے، اس پر علماء کا اتفاق ہے۔",
 "قبل الإحرام: يغتسل، ويقلّم أظفاره، ويتطيّب الرجل في بدنه لا في ثياب إحرامه.\nيلبس الرجل إزارًا ورداءً غير مخيطين، ونعلين تكشفان الكعبين، ويبقى رأسه مكشوفًا.\nوتلبس المرأة ما شاءت من الثياب الساترة مع الحجاب، ولا تلبس النقاب ولا القفازين.\nينوي بقلبه ويلبّي بنسكه، ثم يُكثر من التلبية.\nمحظورات الإحرام: الطيب، وأخذ الشعر أو الأظفار، والصيد، وعقد النكاح، والجماع ومقدماته، ولبس المخيط وتغطية الرأس للرجل.\nويجتنب المعاصي والجدال والخصام.\nومن فعل محظورًا ناسيًا أو جاهلًا فلا شيء عليه في أكثرها عند أكثر العلماء. ومن احتاج إلى حلق رأسه لمرض أو أذى ففديته صيام ثلاثة أيام أو إطعام ستة مساكين أو ذبح شاة.\nوالجماع قبل الوقوف بعرفة يُفسد الحج باتفاق العلماء."),
 refs=[Q(2, 197), Q(2, 196), H("bukhari", 1542), H("bukhari", 1838), H("bukhari", 1814), H("bukhari", 1549)])

# place keys for the map: miqat, makkah, mina, arafat, muzdalifah, jamarat
DAYS = [
 dict(id="d0", day=L("Before 8th", "8 سے پہلے", "قبل الثامن"), path=["miqat", "makkah"], icon="🕋",
  title=L("Arrive: ihram at the miqat, then Makkah", "آمد: میقات پر احرام، پھر مکہ", "الوصول: الإحرام من الميقات ثم مكة"),
  cap=L("Ihram at the miqat, then to Makkah", "میقات پر احرام، پھر مکہ", "الإحرام من الميقات ثم إلى مكة"),
  text=L("Put on ihram at the miqat with the intention of your type of Hajj.\nTamattu: do the full Umrah (tawaf, sa'i, shave or trim), then come out of ihram until the 8th.\nQiran and Ifrad: do tawaf al-qudum (sunnah). You may do the sa'i of Hajj after it. Stay in ihram.\nMen uncover the right shoulder and walk quickly in the first 3 rounds of this first tawaf only.",
         "میقات پر اپنے حج کی قسم کی نیت سے احرام باندھیں۔\nتمتع: پورا عمرہ کریں (طواف، سعی، حلق یا قصر)، پھر 8 تاریخ تک احرام کھول دیں۔\nقران اور افراد: طوافِ قدوم کریں (سنت)۔ اس کے بعد حج کی سعی کر سکتے ہیں۔ احرام میں ہی رہیں۔\nمرد صرف اس پہلے طواف میں دایاں کندھا کھولیں اور پہلے 3 چکروں میں تیز چلیں۔",
         "يُحرم من الميقات بنية نسكه.\nالمتمتع: يؤدي العمرة كاملة (طواف وسعي وحلق أو تقصير)، ثم يتحلّل حتى اليوم الثامن.\nالقارن والمفرد: يطوف طواف القدوم (سنة)، وله أن يسعى بعده سعي الحج، ويبقى محرمًا.\nويضطبع الرجل ويرمُل في الأشواط الثلاثة الأولى من هذا الطواف الأول فقط."),
  refs=[H("bukhari", 1524), H("bukhari", 1602)]),
 dict(id="d8", day=L("8th", "8 ذوالحجہ", "الثامن"), path=["makkah", "mina"], icon="⛺",
  title=L("8 Dhul Hijjah, Day of Tarwiyah: to Mina", "8 ذوالحجہ، یومِ ترویہ: منیٰ", "اليوم الثامن، يوم التروية: إلى منى"),
  cap=L("Makkah to Mina, stay the night", "مکہ سے منیٰ، رات وہیں", "من مكة إلى منى والمبيت بها"),
  text=L("Tamattu pilgrims put on ihram again from their place in Makkah and say: لَبَّيْكَ حَجًّا.\nGo to Mina, ideally before noon, saying the talbiyah.\nPray Dhuhr, Asr, Maghrib, Isha and the next Fajr in Mina, each at its own time. Four-rakah prayers are shortened to two, but not joined.\nSpend the night in Mina. This day is sunnah.",
         "تمتع والے مکہ میں اپنی جگہ سے دوبارہ احرام باندھیں اور کہیں: لَبَّيْكَ حَجًّا۔\nتلبیہ کہتے ہوئے منیٰ جائیں، بہتر ہے دوپہر سے پہلے۔\nظہر، عصر، مغرب، عشاء اور اگلی فجر منیٰ میں پڑھیں، ہر نماز اپنے وقت پر۔ چار رکعت والی نماز دو رکعت پڑھیں، مگر جمع نہ کریں۔\nرات منیٰ میں گزاریں۔ یہ دن سنت ہے۔",
         "يُحرم المتمتع بالحج من مكانه في مكة ويقول: لَبَّيْكَ حَجًّا.\nويخرج إلى منى ملبّيًا، والأفضل قبل الظهر.\nويصلي بها الظهر والعصر والمغرب والعشاء وفجر اليوم التالي، كل صلاة في وقتها، يقصر الرباعية ولا يجمع.\nويبيت بمنى، وهذا اليوم سنة."),
  refs=[H("muslim", 2951), H("bukhari", 1568)]),
 dict(id="d9", day=L("9th", "9 ذوالحجہ", "التاسع"), path=["mina", "arafat"], icon="⛰️",
  title=L("9 Dhul Hijjah, Day of Arafah: the heart of Hajj", "9 ذوالحجہ، یومِ عرفہ: حج کی جان", "اليوم التاسع، يوم عرفة: ركن الحج الأعظم"),
  cap=L("Mina to Arafat, stay until sunset", "منیٰ سے عرفات، غروب تک ٹھہریں", "من منى إلى عرفة والوقوف حتى الغروب"),
  text=L("After sunrise go to Arafat. It is sunnah to stop at Namirah until noon.\nAfter noon, listen to the khutbah, then pray Dhuhr and Asr together at Dhuhr time, two rakahs each, with one adhan and two iqamahs.\nStay inside the boundary of Arafat (look for the signs) until sunset. All of Arafat is a place of standing; you do not need to climb the mountain.\nFace the qiblah, raise your hands and make dua, dhikr and talbiyah. This is the best day for dua: there is no day on which Allah frees more people from the Fire.\nThe Prophet ﷺ said: Hajj is Arafah. Whoever misses Arafat (from noon of the 9th until Fajr of the 10th) has missed the Hajj.\nPilgrims do not fast on this day; the Prophet ﷺ drank milk in front of the people at Arafat.",
         "طلوعِ آفتاب کے بعد عرفات جائیں۔ دوپہر تک نمرہ میں ٹھہرنا سنت ہے۔\nزوال کے بعد خطبہ سنیں، پھر ظہر اور عصر ظہر کے وقت جمع کر کے پڑھیں، دو دو رکعت، ایک اذان اور دو اقامت سے۔\nعرفات کی حد کے اندر (نشانات دیکھیں) غروب تک ٹھہریں۔ پورا عرفات ٹھہرنے کی جگہ ہے؛ پہاڑ پر چڑھنا ضروری نہیں۔\nقبلہ رخ ہو کر ہاتھ اٹھائیں، دعا، ذکر اور تلبیہ کریں۔ یہ دعا کا سب سے بہترین دن ہے: کسی دن اللہ اتنے لوگوں کو آگ سے آزاد نہیں کرتا جتنا عرفہ کے دن۔\nنبی ﷺ نے فرمایا: حج عرفہ ہے۔ جس کا عرفات (9 کی دوپہر سے 10 کی فجر تک) چھوٹ گیا، اس کا حج چھوٹ گیا۔\nحاجی اس دن روزہ نہیں رکھتے؛ نبی ﷺ نے عرفات میں لوگوں کے سامنے دودھ پیا۔",
         "بعد طلوع الشمس يسير إلى عرفة، ويُسنّ النزول بنمرة إلى الزوال.\nوبعد الزوال يستمع الخطبة، ثم يصلي الظهر والعصر جمعًا وقصرًا في وقت الظهر بأذان واحد وإقامتين.\nويقف داخل حدود عرفة (وانتبه للعلامات) حتى غروب الشمس. وعرفة كلها موقف، ولا يلزم صعود الجبل.\nيستقبل القبلة ويرفع يديه بالدعاء والذكر والتلبية؛ فهو خير يوم للدعاء، وما من يوم أكثر من أن يعتق الله فيه عبدًا من النار من يوم عرفة.\nوقال النبي ﷺ: الحج عرفة. فمن فاته الوقوف (من زوال التاسع إلى فجر العاشر) فاته الحج.\nولا يصوم الحاج هذا اليوم؛ فقد شرب النبي ﷺ اللبن بعرفة والناس ينظرون."),
  dua=dict(ar="لاَ إِلَهَ إِلاَّ اللَّهُ وَحْدَهُ لاَ شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ، وَهُوَ عَلَى كُلِّ شَيْءٍ قَدِيرٌ",
           t=L("The best dua is the dua of the Day of Arafah, and the best words: None has the right to be worshipped except Allah alone, with no partner. His is the dominion and His is the praise, and He has power over all things.",
               "سب سے بہترین دعا عرفہ کے دن کی دعا ہے، اور سب سے بہترین کلمات: اللہ کے سوا کوئی معبود نہیں، وہ اکیلا ہے، اس کا کوئی شریک نہیں۔ اسی کی بادشاہی ہے اور اسی کی تعریف، اور وہ ہر چیز پر قادر ہے۔",
               "خير الدعاء دعاء يوم عرفة، وخير ما قاله النبي ﷺ والنبيون من قبله هذا الذكر."),
           src=H("tirmidhi", 3585)),
  refs=[H("muslim", 2951), H("muslim", 2952), H("tirmidhi", 889), H("muslim", 3288), H("bukhari", 1661)]),
 dict(id="dm", day=L("Night 10th", "10 کی رات", "ليلة العاشر"), path=["arafat", "muzdalifah"], icon="🌙",
  title=L("Night of the 10th: Muzdalifah", "10 کی رات: مزدلفہ", "ليلة العاشر: مزدلفة"),
  cap=L("After sunset to Muzdalifah, sleep under the sky", "غروب کے بعد مزدلفہ، کھلے آسمان تلے رات", "بعد الغروب إلى مزدلفة والمبيت بها"),
  text=L("After sunset leave Arafat calmly, saying the talbiyah. Do not pray Maghrib at Arafat.\nAt Muzdalifah pray Maghrib and Isha together (Isha two rakahs) with one adhan and two iqamahs.\nSleep. Pray Fajr early, then stand facing the qiblah (at Al-Mash'ar al-Haram or anywhere in Muzdalifah) making dhikr and dua until it is very bright. Leave before sunrise.\nThe weak, the elderly, women and those with them may leave after the moon sets (around midnight).\nPick up small pebbles, a little bigger than a chickpea: 7 for tomorrow. You may also pick them in Mina. No need to wash them.",
         "غروب کے بعد اطمینان سے تلبیہ کہتے ہوئے عرفات سے نکلیں۔ مغرب عرفات میں نہ پڑھیں۔\nمزدلفہ میں مغرب اور عشاء جمع کر کے پڑھیں (عشاء دو رکعت)، ایک اذان اور دو اقامت سے۔\nسو جائیں۔ فجر جلدی پڑھیں، پھر قبلہ رخ ہو کر (مشعرِ حرام کے پاس یا مزدلفہ میں کہیں بھی) خوب روشنی ہونے تک ذکر اور دعا کریں۔ سورج نکلنے سے پہلے روانہ ہوں۔\nکمزور، بوڑھے، عورتیں اور ان کے ساتھی چاند ڈوبنے کے بعد (تقریباً آدھی رات) نکل سکتے ہیں۔\nچنے سے تھوڑی بڑی کنکریاں اٹھائیں: کل کے لیے 7۔ منیٰ سے بھی لے سکتے ہیں۔ دھونا ضروری نہیں۔",
         "بعد الغروب يدفع من عرفة بسكينة ملبّيًا، ولا يصلي المغرب بعرفة.\nفإذا وصل مزدلفة صلى المغرب والعشاء جمعًا، والعشاء ركعتين، بأذان واحد وإقامتين.\nثم ينام، ويصلي الفجر في أول وقتها، ثم يقف مستقبلًا القبلة (عند المشعر الحرام أو في أي مكان من مزدلفة) يذكر الله ويدعوه حتى يُسفر جدًا، ويدفع قبل طلوع الشمس.\nويجوز للضعفة والكبار والنساء ومن معهم الدفع بعد غياب القمر (نحو منتصف الليل).\nويلتقط حصى صغارًا أكبر قليلًا من الحمّص: سبعًا لرمي الغد، ويجوز أخذها من منى، ولا يُشرع غسلها."),
  refs=[Q(2, 198), H("muslim", 2951), H("bukhari", 1683), H("bukhari", 1676), H("bukhari", 1681)]),
 dict(id="d10", day=L("10th · Eid", "10 · عید", "العاشر · العيد"), path=["muzdalifah", "jamarat", "makkah", "mina"], icon="🐑",
  title=L("10 Dhul Hijjah, Day of Sacrifice (Eid)", "10 ذوالحجہ، یومِ نحر (عید)", "اليوم العاشر، يوم النحر (العيد)"),
  cap=L("Big Jamarah, sacrifice, shave, tawaf, back to Mina", "بڑا جمرہ، قربانی، حلق، طواف، واپس منیٰ", "جمرة العقبة، النحر، الحلق، الطواف، ثم منى"),
  text=L("1. Stone Jamrat al-Aqabah (the big one, nearest Makkah) with 7 pebbles, one at a time, saying Allahu akbar with each. Stop the talbiyah when you start.\n2. Sacrifice (hady) if you are doing tamattu or qiran. Buying an official sacrifice coupon is fine.\n3. Men shave the head (better) or trim it all over. Women cut about a fingertip's length from the end of their hair.\nAfter stoning and shaving you are partly out of ihram: everything is allowed except intimacy with the spouse.\n4. Go to Makkah for tawaf al-ifadah (a pillar of Hajj), then sa'i (for tamattu, and for qiran or ifrad if you did not do sa'i before). Now you are fully out of ihram.\nThe Prophet ﷺ did them in this order. If someone changes the order, he ﷺ said: do it, there is no harm.\nReturn to Mina for the night.",
         "1۔ جمرۂ عقبہ (بڑا جمرہ، مکہ کے قریب والا) کو 7 کنکریاں ایک ایک کر کے ماریں، ہر ایک کے ساتھ اللہ اکبر کہیں۔ رمی شروع کرتے ہی تلبیہ بند کر دیں۔\n2۔ تمتع یا قران والے قربانی (ہدی) کریں۔ سرکاری قربانی کوپن لینا بھی درست ہے۔\n3۔ مرد سر منڈوائیں (افضل) یا پورے سر کے بال کٹوائیں۔ عورتیں بالوں کے سرے سے انگلی کے پور کے برابر کاٹیں۔\nرمی اور حلق کے بعد احرام آدھا کھل جاتا ہے: بیوی سے قربت کے سوا سب جائز۔\n4۔ مکہ جا کر طوافِ افاضہ کریں (حج کا رکن)، پھر سعی (تمتع والے، اور قران یا افراد والے اگر پہلے سعی نہیں کی)۔ اب احرام پورا کھل گیا۔\nنبی ﷺ نے یہ کام اسی ترتیب سے کیے۔ جس نے ترتیب بدل دی، اسے آپ ﷺ نے فرمایا: کر لو، کوئی حرج نہیں۔\nرات کے لیے منیٰ واپس آئیں۔",
         "1. يرمي جمرة العقبة (الكبرى، وهي أقرب الجمرات إلى مكة) بسبع حصيات متعاقبات، يكبّر مع كل حصاة، ويقطع التلبية عند بدء الرمي.\n2. ينحر هديه إن كان متمتعًا أو قارنًا، ويجوز شراء صكّ الهدي الرسمي.\n3. يحلق الرجل رأسه (وهو أفضل) أو يقصّر من جميعه، وتقصّر المرأة من أطراف شعرها قدر أنملة.\nوبعد الرمي والحلق يحصل التحلّل الأول: يحلّ له كل شيء إلا النساء.\n4. ينزل إلى مكة فيطوف طواف الإفاضة (ركن)، ثم يسعى (المتمتع، والقارن والمفرد إن لم يكونا سعيا من قبل)، فيحصل التحلّل الكامل.\nوهكذا رتّبها النبي ﷺ، ومن قدّم شيئًا أو أخّر قال له: افعل ولا حرج.\nثم يرجع إلى منى فيبيت بها."),
  dua=dict(ar="اللَّهُ أَكْبَرُ", t=L("Say Allahu akbar with every pebble.", "ہر کنکری کے ساتھ اللہ اکبر کہیں۔", "يكبّر مع كل حصاة."), src=H("bukhari", 1751)),
  refs=[Q(22, 29), H("muslim", 2951), H("bukhari", 1727), H("bukhari", 1736), H("bukhari", 1754)]),
 dict(id="d11", day=L("11th–12th", "11 اور 12", "11 و12"), path=["mina", "jamarat"], icon="🪨",
  title=L("11 and 12 Dhul Hijjah: Days of Tashreeq in Mina", "11 اور 12 ذوالحجہ: ایامِ تشریق، منیٰ میں", "اليومان 11 و12: أيام التشريق بمنى"),
  cap=L("Stay in Mina, stone all three Jamarat after noon", "منیٰ میں رہیں، دوپہر کے بعد تینوں جمرات", "المبيت بمنى ورمي الجمرات الثلاث بعد الزوال"),
  text=L("Spend these nights in Mina (most of the night).\nEach day, after noon, stone all three Jamarat, 7 pebbles each, saying Allahu akbar with each:\nThe small one (near Masjid al-Khayf) first. Then step aside, face the qiblah and make a long dua.\nThen the middle one. Step aside and make a long dua again.\nThen the big one (Aqabah). Do not stop for dua after it.\nThese are days of eating, drinking and remembering Allah.\nIf you want to leave early, leave Mina on the 12th after stoning and before sunset. If the sun sets while you are still in Mina, most scholars say stay and stone on the 13th.\nSomeone sick, old or weak may ask another pilgrim to stone for them; he stones for himself first.",
         "یہ راتیں منیٰ میں گزاریں (رات کا اکثر حصہ)۔\nہر دن زوال کے بعد تینوں جمرات کو 7، 7 کنکریاں ماریں، ہر ایک کے ساتھ اللہ اکبر:\nپہلے چھوٹا جمرہ (مسجدِ خیف کے پاس)۔ پھر ایک طرف ہو کر قبلہ رخ لمبی دعا کریں۔\nپھر درمیانی جمرہ۔ ایک طرف ہو کر پھر لمبی دعا کریں۔\nپھر بڑا جمرہ (عقبہ)۔ اس کے بعد دعا کے لیے نہ رکیں۔\nیہ کھانے، پینے اور اللہ کو یاد کرنے کے دن ہیں۔\nجلدی جانا ہو تو 12 کو رمی کے بعد غروب سے پہلے منیٰ سے نکل جائیں۔ اگر منیٰ میں ہی سورج ڈوب گیا تو اکثر علماء کے نزدیک رک کر 13 کو رمی کریں۔\nبیمار، بوڑھا یا کمزور کسی دوسرے حاجی سے رمی کروا سکتا ہے؛ وہ پہلے اپنی رمی کرے۔",
         "يبيت بمنى هاتين الليلتين (معظم الليل).\nويرمي كل يوم بعد الزوال الجمرات الثلاث، كل جمرة بسبع حصيات، يكبّر مع كل حصاة:\nيبدأ بالصغرى (التي تلي مسجد الخيف)، ثم يتقدم ويستقبل القبلة ويدعو طويلًا.\nثم الوسطى، ثم يتقدم ويدعو طويلًا.\nثم جمرة العقبة، ولا يقف بعدها للدعاء.\nوهي أيام أكل وشرب وذكر لله.\nومن تعجّل خرج من منى يوم الثاني عشر بعد الرمي وقبل غروب الشمس، فإن غربت وهو بمنى لزمه عند أكثر العلماء المبيت ورمي اليوم الثالث عشر.\nويجوز للمريض والكبير والعاجز أن يوكّل من يرمي عنه، ويرمي الوكيل عن نفسه أولًا."),
  dua=dict(ar="اللَّهُ أَكْبَرُ", t=L("Allahu akbar with every pebble; long dua after the first and second Jamarah.", "ہر کنکری کے ساتھ اللہ اکبر؛ پہلے اور دوسرے جمرے کے بعد لمبی دعا۔", "التكبير مع كل حصاة، والدعاء الطويل بعد الأولى والثانية."), src=H("bukhari", 1751)),
  refs=[Q(2, 203), H("bukhari", 1746), H("bukhari", 1751), H("muslim", 2677), H("tirmidhi", 889)]),
 dict(id="d13", day=L("13th", "13 ذوالحجہ", "الثالث عشر"), path=["mina", "jamarat"], icon="⏳",
  title=L("13 Dhul Hijjah: for those who stay", "13 ذوالحجہ: جو رک جائیں", "اليوم الثالث عشر: لمن تأخّر"),
  cap=L("Optional: stone again, then leave Mina", "اختیاری: پھر رمی، پھر منیٰ سے روانگی", "لمن تأخّر: الرمي ثم الخروج من منى"),
  text=L("Staying for the 13th is better, as the Prophet ﷺ did. Stone all three Jamarat after noon, the same way, then leave Mina.\nAllah says: whoever hurries in two days, there is no sin on him, and whoever stays on, there is no sin on him, for whoever fears Allah.",
         "13 تک رکنا افضل ہے، جیسے نبی ﷺ نے کیا۔ زوال کے بعد اسی طرح تینوں جمرات کو رمی کریں، پھر منیٰ سے نکلیں۔\nاللہ فرماتا ہے: جو دو دن میں جلدی کرے اس پر کوئی گناہ نہیں، اور جو رک جائے اس پر بھی کوئی گناہ نہیں، اس کے لیے جو اللہ سے ڈرے۔",
         "التأخّر إلى الثالث عشر أفضل، كما فعل النبي ﷺ؛ فيرمي الجمرات الثلاث بعد الزوال كذلك، ثم يخرج من منى.\nقال الله تعالى: ﴿فَمَن تَعَجَّلَ فِي يَوۡمَيۡنِ فَلَآ إِثۡمَ عَلَيۡهِ وَمَن تَأَخَّرَ فَلَآ إِثۡمَ عَلَيۡهِۖ لِمَنِ ٱتَّقَىٰ﴾."),
  refs=[Q(2, 203)]),
 dict(id="dw", day=L("Farewell", "وداع", "الوداع"), path=["mina", "makkah"], icon="👋",
  title=L("Farewell tawaf: the last thing in Makkah", "طوافِ وداع: مکہ میں آخری کام", "طواف الوداع: آخر العهد بالبيت"),
  cap=L("Last tawaf of the Kaaba, then home", "کعبہ کا آخری طواف، پھر گھر", "آخر طواف بالكعبة ثم الرجوع"),
  text=L("When you are ready to leave Makkah, do 7 rounds of tawaf as the last thing. There is no sa'i with it.\nA woman who has her period at that time is excused from it.\nIf you delayed tawaf al-ifadah until you leave, many scholars say it counts for the farewell tawaf too.\nYour Hajj is complete. Keep the good you gained: an accepted Hajj shows in a better life after it.",
         "مکہ سے روانگی کے وقت آخری کام کے طور پر 7 چکر طواف کریں۔ اس کے ساتھ سعی نہیں۔\nجس عورت کو اس وقت حیض ہو اسے معافی ہے۔\nاگر طوافِ افاضہ روانگی تک مؤخر کیا تو بہت سے علماء کے نزدیک وہ طوافِ وداع کی جگہ بھی کافی ہے۔\nآپ کا حج مکمل ہوا۔ جو نیکی ملی اسے سنبھالیں: مقبول حج کی نشانی بعد کی بہتر زندگی ہے۔",
         "إذا أراد الخروج من مكة طاف بالبيت سبعة أشواط، ليكون آخر عهده بالبيت، ولا سعي معه.\nويسقط عن الحائض.\nومن أخّر طواف الإفاضة إلى وقت سفره أجزأه عن طواف الوداع عند كثير من العلماء.\nوقد تمّ حجك؛ فحافظ على ما اكتسبت، فمن علامات الحج المبرور أن يكون حال صاحبه بعده خيرًا مما قبله."),
  refs=[H("bukhari", 1755)]),
]

RULES = dict(text=L(
 "Pillars (rukn): without them Hajj is not complete. Ihram (the intention), standing at Arafat, tawaf al-ifadah, and sa'i (the Hanafi school counts sa'i as wajib).\n"
 "Obligations (wajib): if one is missed, a sheep is sacrificed in Makkah for the poor and the Hajj is still valid. Ihram from the miqat; staying at Arafat until sunset if you arrived in the day; the night at Muzdalifah; the nights of Mina; the stoning; shaving or trimming; the farewell tawaf.\n"
 "Sunnah: the 8th in Mina, tawaf al-qudum, stopping at Namirah, much talbiyah, dua at Arafat and after the stoning, and more.\n"
 "This list follows most scholars; the four madhhabs differ in a few details. Follow your own scholar.",
 "ارکان: ان کے بغیر حج مکمل نہیں۔ احرام (نیت)، وقوفِ عرفہ، طوافِ افاضہ، اور سعی (حنفی مسلک میں سعی واجب ہے)۔\n"
 "واجبات: کوئی چھوٹ جائے تو مکہ میں غریبوں کے لیے ایک بکری ذبح کی جائے، اور حج درست رہتا ہے۔ میقات سے احرام؛ دن میں پہنچنے والے کا غروب تک عرفات میں رہنا؛ مزدلفہ کی رات؛ منیٰ کی راتیں؛ رمی؛ حلق یا قصر؛ طوافِ وداع۔\n"
 "سنتیں: 8 تاریخ منیٰ میں، طوافِ قدوم، نمرہ میں ٹھہرنا، کثرت سے تلبیہ، عرفات میں اور رمی کے بعد دعا، وغیرہ۔\n"
 "یہ ترتیب اکثر علماء کے مطابق ہے؛ چاروں مسالک میں کچھ تفصیلات کا فرق ہے۔ اپنے عالم کی رہنمائی پر چلیں۔",
 "الأركان: لا يتم الحج إلا بها: الإحرام (النية)، والوقوف بعرفة، وطواف الإفاضة، والسعي (وعند الحنفية السعي واجب).\n"
 "الواجبات: من ترك واجبًا ذبح شاة في مكة تُوزّع على فقراء الحرم، وحجّه صحيح: الإحرام من الميقات، والوقوف بعرفة إلى الغروب لمن وقف نهارًا، والمبيت بمزدلفة، والمبيت بمنى ليالي التشريق، والرمي، والحلق أو التقصير، وطواف الوداع.\n"
 "السنن: المبيت بمنى يوم التروية، وطواف القدوم، والنزول بنمرة، والإكثار من التلبية، والدعاء بعرفة وبعد الرمي، وغير ذلك.\n"
 "وهذا على قول أكثر العلماء، وبين المذاهب الأربعة خلاف في بعض التفاصيل؛ فاتبع من تثق بعلمه."),
 refs=[H("tirmidhi", 889), Q(22, 29), Q(2, 158)])

WOMEN = dict(text=L(
 "Ihram: any normal modest clothes with hijab; no niqab and no gloves. When men pass close by, many scholars say she may let a cloth hang down over her face.\n"
 "No uncovering the shoulder and no fast walking in tawaf or between the green lights in sa'i.\n"
 "Period during Hajj: do everything the pilgrims do except tawaf. Wait until you are pure for tawaf al-ifadah.\n"
 "The farewell tawaf is excused for a woman on her period.\n"
 "Women and the weak may leave Muzdalifah after the moon sets.\n"
 "After Hajj she cuts about a fingertip's length of hair; she does not shave.",
 "احرام: کوئی بھی عام باپردہ لباس حجاب کے ساتھ؛ نقاب اور دستانے نہیں۔ جب مرد قریب سے گزریں تو بہت سے علماء کے نزدیک چہرے پر کپڑا لٹکا سکتی ہیں۔\n"
 "طواف میں کندھا کھولنا اور تیز چلنا نہیں، اور سعی میں سبز روشنیوں کے درمیان دوڑنا نہیں۔\n"
 "حج کے دوران حیض: طواف کے سوا وہ سب کام کریں جو حاجی کرتے ہیں۔ طوافِ افاضہ کے لیے پاک ہونے کا انتظار کریں۔\n"
 "حیض والی عورت کو طوافِ وداع کی معافی ہے۔\n"
 "عورتیں اور کمزور چاند ڈوبنے کے بعد مزدلفہ سے نکل سکتے ہیں۔\n"
 "حج کے بعد عورت انگلی کے پور کے برابر بال کاٹے؛ سر نہ منڈوائے۔",
 "الإحرام: تلبس ما شاءت من الثياب الساترة مع الحجاب، ولا تلبس النقاب ولا القفازين. وإذا حاذاها الرجال سدلت على وجهها عند كثير من العلماء.\n"
 "ولا اضطباع عليها ولا رمل في الطواف، ولا سعي شديد بين العلمين الأخضرين.\n"
 "إذا حاضت في الحج فعلت ما يفعل الحاج غير ألا تطوف بالبيت، وتنتظر الطهر لطواف الإفاضة.\n"
 "ويسقط عنها طواف الوداع إذا كانت حائضًا.\n"
 "ويجوز للنساء والضعفة الدفع من مزدلفة بعد غياب القمر.\n"
 "وتقصّر من شعرها قدر أنملة، ولا تحلق."),
 refs=[H("bukhari", 1838), H("bukhari", 294), H("bukhari", 1755), H("bukhari", 1681), H("bukhari", 1862)])

MISTAKES = dict(text=L(
 "Passing the miqat without ihram. Go back to it, or a sacrifice is due.\n"
 "Standing outside the boundary of Arafat, or leaving Arafat before sunset.\n"
 "Thinking you must climb the Mount of Mercy (Jabal ar-Rahmah). All of Arafat is a place of standing.\n"
 "Throwing shoes or big stones at the Jamarat, shouting at them, or pushing and hurting people.\n"
 "Stoning on the 11th, 12th or 13th before noon.\n"
 "Thinking pebbles must come from Muzdalifah or must be washed.\n"
 "Keeping the right shoulder uncovered for the whole of Hajj. It is only for the first tawaf.\n"
 "Pushing to touch or kiss the Black Stone and hurting others. Pointing to it from far is enough.\n"
 "Arguing, fighting and wasting the days on the phone. Allah says: no intimacy, no sin and no arguing in Hajj.",
 "میقات سے بغیر احرام کے گزر جانا۔ واپس جائیں، ورنہ قربانی لازم ہے۔\n"
 "عرفات کی حد سے باہر ٹھہرنا، یا غروب سے پہلے عرفات سے نکل جانا۔\n"
 "یہ سمجھنا کہ جبلِ رحمت پر چڑھنا ضروری ہے۔ پورا عرفات ٹھہرنے کی جگہ ہے۔\n"
 "جمرات پر جوتے یا بڑے پتھر پھینکنا، چیخنا، یا دھکے دے کر لوگوں کو تکلیف دینا۔\n"
 "11، 12 یا 13 تاریخ کو زوال سے پہلے رمی کرنا۔\n"
 "یہ سمجھنا کہ کنکریاں مزدلفہ ہی سے ہوں یا دھونا ضروری ہے۔\n"
 "پورے حج میں دایاں کندھا کھلا رکھنا۔ یہ صرف پہلے طواف میں ہے۔\n"
 "حجرِ اسود کو چھونے یا چومنے کے لیے دھکے دینا اور دوسروں کو تکلیف دینا۔ دور سے اشارہ کافی ہے۔\n"
 "جھگڑا، لڑائی اور دن موبائل میں ضائع کرنا۔ اللہ فرماتا ہے: حج میں نہ بے حیائی کی بات، نہ گناہ، نہ جھگڑا۔",
 "مجاوزة الميقات بغير إحرام؛ فليرجع إليه وإلا لزمه دم.\n"
 "الوقوف خارج حدود عرفة، أو الانصراف منها قبل غروب الشمس.\n"
 "اعتقاد وجوب صعود جبل الرحمة، وعرفة كلها موقف.\n"
 "رمي الجمرات بالأحذية أو الحجارة الكبيرة، أو الصياح عندها، أو مزاحمة الناس وإيذاؤهم.\n"
 "الرمي في أيام التشريق قبل الزوال.\n"
 "اعتقاد أن الحصى يجب أن يكون من مزدلفة أو أن يُغسل.\n"
 "الاضطباع في جميع أيام الحج، وإنما هو في طواف القدوم وطواف العمرة.\n"
 "المزاحمة لاستلام الحجر الأسود أو تقبيله وإيذاء الناس، ويكفي الإشارة إليه من بعيد.\n"
 "الجدال والخصام وإضاعة الأيام في الهاتف؛ قال الله تعالى: ﴿فَلَا رَفَثَ وَلَا فُسُوقَ وَلَا جِدَالَ فِي ٱلۡحَجِّ﴾."),
 refs=[Q(2, 197), H("bukhari", 1613), H("muslim", 2952), H("bukhari", 1746)])

DUAS = [
 dict(t=L("Talbiyah: from ihram until you start stoning on the 10th", "تلبیہ: احرام سے 10 کو رمی شروع کرنے تک", "التلبية: من الإحرام إلى بدء رمي جمرة العقبة"),
      ar="لَبَّيْكَ اللَّهُمَّ لَبَّيْكَ، لَبَّيْكَ لاَ شَرِيكَ لَكَ لَبَّيْكَ، إِنَّ الْحَمْدَ وَالنِّعْمَةَ لَكَ وَالْمُلْكَ، لاَ شَرِيكَ لَكَ",
      m=L("Here I am, O Allah, here I am. Here I am, You have no partner, here I am. All praise and blessings are Yours, and the dominion. You have no partner.",
           "حاضر ہوں اے اللہ، میں حاضر ہوں۔ حاضر ہوں، تیرا کوئی شریک نہیں، میں حاضر ہوں۔ بے شک سب تعریف اور نعمت تیری ہے اور بادشاہی بھی۔ تیرا کوئی شریک نہیں۔", ""),
      src=H("bukhari", 1549)),
 dict(t=L("Intention (niyyah) for Qiran", "قران کی نیت", "نية القِران"), ar="لَبَّيْكَ عُمْرَةً وَحَجًّا",
      m=L("Here I am, O Allah, for Umrah and Hajj.", "اے اللہ، میں عمرہ اور حج کے لیے حاضر ہوں۔", ""), src=H("muslim", 3028)),
 dict(t=L("Between the Yemeni Corner and the Black Stone", "رکنِ یمانی اور حجرِ اسود کے درمیان", "بين الركن اليماني والحجر الأسود"),
      ar="رَبَّنَا آتِنَا فِي الدُّنْيَا حَسَنَةً وَفِي الآخِرَةِ حَسَنَةً وَقِنَا عَذَابَ النَّارِ",
      m=L("Our Lord, give us good in this world and good in the Hereafter, and protect us from the punishment of the Fire.",
          "اے ہمارے رب! ہمیں دنیا میں بھلائی دے اور آخرت میں بھلائی دے، اور ہمیں آگ کے عذاب سے بچا۔", ""), src=H("abudawud", 1892)),
 dict(t=L("Day of Arafah: the best words", "یومِ عرفہ: سب سے بہترین کلمات", "يوم عرفة: خير ما يُقال"),
      ar="لاَ إِلَهَ إِلاَّ اللَّهُ وَحْدَهُ لاَ شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ، وَهُوَ عَلَى كُلِّ شَيْءٍ قَدِيرٌ",
      m=L("None has the right to be worshipped except Allah alone, with no partner. His is the dominion and His is the praise, and He has power over all things.",
          "اللہ کے سوا کوئی معبود نہیں، وہ اکیلا ہے، اس کا کوئی شریک نہیں۔ اسی کی بادشاہی ہے اور اسی کی تعریف، اور وہ ہر چیز پر قادر ہے۔", ""), src=H("tirmidhi", 3585)),
 dict(t=L("At the Jamarat, with every pebble", "جمرات پر، ہر کنکری کے ساتھ", "عند الجمرات مع كل حصاة"), ar="اللَّهُ أَكْبَرُ",
      m=L("Allah is the Greatest.", "اللہ سب سے بڑا ہے۔", ""), src=H("bukhari", 1751)),
]

AYAT = [(3, 97), (2, 196), (2, 197), (2, 198), (2, 199), (2, 200), (2, 203), (22, 27), (22, 28), (22, 29), (2, 158)]

UI = dict(
 tab=L("Hajj", "حج", "الحج"),
 sub=L("Following the way of the Prophet ﷺ, from the Quran and sahih hadith, as most scholars of Ahl al-Sunnah explain it. Small details differ between the madhhabs; ask a scholar for your own case.",
       "نبی ﷺ کے طریقے کے مطابق، قرآن اور صحیح احادیث سے، جیسا کہ اہلِ سنت کے اکثر علماء بیان کرتے ہیں۔ مسالک میں بعض تفصیلات کا فرق ہے؛ اپنے معاملے میں عالم سے پوچھیں۔",
       "على هدي النبي ﷺ، من القرآن والأحاديث الصحيحة، كما يبيّنه أكثر علماء أهل السنة. وبين المذاهب خلاف في بعض التفاصيل؛ فاسأل أهل العلم عن حالتك."),
 map=L("The Hajj journey", "حج کا سفر", "رحلة الحج"),
 maph=L("Tap a day to see the route and what to do. Map is a picture, not to scale.", "راستہ اور کام دیکھنے کے لیے کسی دن پر ٹیپ کریں۔ نقشہ تصویر ہے، پیمانے کے مطابق نہیں۔", "اضغط على يوم لترى الطريق والأعمال. الخريطة توضيحية وليست بمقياس رسم."),
 play=L("▶ Play the whole journey", "▶ پورا سفر دیکھیں", "▶ شاهد الرحلة كاملة"),
 stop=L("■ Stop", "■ روکیں", "■ إيقاف"),
 types=L("The 3 types of Hajj", "حج کی 3 قسمیں", "أنساك الحج الثلاثة"),
 niy=L("Talbiyah of intention", "نیت کا تلبیہ", "تلبية النية"),
 best=L("Which one is best?", "کون سی افضل ہے؟", "أيها أفضل؟"),
 miqat=L("Miqat: where ihram starts", "میقات: احرام کہاں سے", "المواقيت: من أين يُحرم"),
 ihram=L("Ihram and what is forbidden", "احرام اور اس کی پابندیاں", "الإحرام ومحظوراته"),
 days=L("Day by day", "دن بہ دن", "يومًا بيوم"),
 rules=L("Pillars, obligations and sunnah", "ارکان، واجبات اور سنتیں", "الأركان والواجبات والسنن"),
 women=L("For women", "خواتین کے لیے", "للنساء"),
 mistakes=L("Common mistakes to avoid", "عام غلطیاں جن سے بچیں", "أخطاء شائعة تُجتنب"),
 duas=L("Duas of Hajj", "حج کی دعائیں", "أدعية الحج"),
 ayat=L("Hajj in the Quran", "قرآن میں حج", "الحج في القرآن"),
 umrah=L("How to do the Umrah part (tawaf and sa'i) step by step", "عمرہ والا حصہ (طواف اور سعی) مرحلہ وار", "صفة العمرة (الطواف والسعي) خطوة بخطوة"),
 src=L("Sources", "ماخذ", "المصادر"),
 places=dict(miqat=L("Miqat", "میقات", "الميقات"), makkah=L("Makkah · Kaaba", "مکہ · کعبہ", "مكة · الكعبة"), mina=L("Mina", "منیٰ", "منى"),
             jamarat=L("Jamarat", "جمرات", "الجمرات"), muzdalifah=L("Muzdalifah", "مزدلفہ", "مزدلفة"), arafat=L("Arafat", "عرفات", "عرفة")),
)
