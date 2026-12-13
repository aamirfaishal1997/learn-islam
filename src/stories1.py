# Stories part 1: prophets and Quran stories.
# Entry: id, cat, title, ar, tag, era, parts[(label, heading, text)], q[refs], h[(book,num)]
# Labels: Q = From the Quran, H = From sahih hadith, HH = From hadith (grade shown), HIS = From history books,
#         DIFF = Scholars differ, NC = Not confirmed (Isra'iliyyat)
P = []
def add(id, cat, title, ar, tag, era, parts, q=(), h=()):
    P.append(dict(id=id, cat=cat, title=title, ar=ar, tag=tag, era=era, parts=parts, q=list(q), h=list(h)))

add("adam","prophets","Adam (AS)","آدم","The first human and the first prophet","Beginning of humankind",[
 ("Q","Created by Allah's hand","Allah told the angels He was placing a khalifah (successor, caretaker) on earth. He created Adam from clay, breathed life into him and taught him the names of all things. The angels could not name them, and Adam could, showing the honour Allah gave him."),
 ("Q","Iblis refuses","Allah ordered the angels to bow to Adam. They all bowed except Iblis, who was from the jinn. He said: \"I am better than him. You made me from fire and him from clay.\" Because of his pride he was thrown out, and he asked for time until the Day of Resurrection to mislead Adam's children."),
 ("Q","The garden and the tree","Adam and his wife lived in the garden and could eat from anything except one tree. Shaytan whispered to them until they ate from it. They felt ashamed and said: \"Our Lord, we have wronged ourselves. If You do not forgive us and have mercy on us, we will be among the losers.\" Allah accepted their repentance and sent them down to earth, where people would live, die and be raised again."),
 ("H","What the hadith add","The Prophet ﷺ said Allah created Adam sixty cubits tall, and that Adam's greeting to the angels became the greeting of his children: as-salamu alaykum. People in Paradise will have Adam's form and height."),
 ("DIFF","His wife's name","The Quran does not name Adam's wife. The name Hawwa (Eve) comes from hadith reports and the earlier scriptures, and is widely used by Muslims."),
], q=["2:30-39","7:11-25","15:26-44","20:115-123","38:71-85"], h=[("bukhari","3326")])

add("idris","prophets","Idris (AS)","إدريس","A truthful prophet raised to a high place","Early prophets (date unknown)",[
 ("Q","In the Quran","The Quran calls Idris a man of truth and a prophet, and says Allah raised him to a high station. He is also named among the patient ones, with Ismail and Dhul-Kifl."),
 ("H","On the night of the Mi'raj","In the hadith of the Night Journey, the Prophet ﷺ met Idris in the fourth heaven."),
 ("DIFF","Who he was","Many scholars say he lived between Adam and Nuh and was the first to write with a pen. Some link him with Enoch of the Bible. These details are not in the Quran or sahih hadith, so they are uncertain."),
], q=["19:56-57","21:85-86"], h=[("bukhari","3207")])

add("nuh","prophets","Nuh (AS) / Noah","نوح","Called his people for 950 years; the ark and the flood","Ancient times",[
 ("Q","Calling his people","Nuh was sent to a people who worshipped idols named Wadd, Suwa', Yaghuth, Ya'uq and Nasr. He called them day and night, openly and in private, for 950 years. They put their fingers in their ears, mocked him, and only a few believed."),
 ("Q","The ark","Allah told Nuh to build an ark under His watch. His people laughed as they passed. When the command came, the water burst from the earth and poured from the sky. Nuh carried believers and a pair of every kind of animal."),
 ("Q","His son","One of Nuh's sons refused to come aboard and said he would climb a mountain. A wave came between them and he drowned. Nuh asked Allah about him, and Allah told him: \"He is not of your family; his deeds were not righteous.\""),
 ("Q","After the flood","The ark came to rest on al-Judi. The Quran says Allah made the ark a sign for all people."),
 ("H","First messenger","On the Day of Resurrection people will go to Nuh for intercession, calling him the first messenger Allah sent to the people of the earth."),
 ("DIFF","Where the ark landed","Al-Judi is commonly identified with a mountain in south-east Turkey (Cudi Dağı), near the Iraq border. Others say Mount Ararat. The Quran gives only the name."),
], q=["11:25-49","23:23-30","71:1-28","29:14-15","54:9-15"], h=[("bukhari","4712")])

add("hud","prophets","Hud (AS)","هود","Sent to the mighty people of 'Ad","After Nuh",[
 ("Q","The people of 'Ad","'Ad were a strong people who built tall structures on every high place and lived in Iram \"of the pillars\", in the land of al-Ahqaf (the sand dunes). Allah sent them their brother Hud, who called them to worship Allah alone and to stop acting like tyrants."),
 ("Q","The wind","They said: \"Who is stronger than us?\" They saw a cloud coming and thought it would bring rain. It was a furious, freezing wind that blew for seven nights and eight days, leaving them like hollow palm trunks. Hud and the believers were saved."),
 ("DIFF","Where 'Ad lived","Al-Ahqaf is generally placed in southern Arabia, between Oman and Yemen (the Empty Quarter region). The exact site of Iram is not known for certain."),
], q=["7:65-72","11:50-60","26:123-140","46:21-26","69:6-8","89:6-8"])

add("salih","prophets","Salih (AS)","صالح","Sent to Thamud; the she-camel","After 'Ad",[
 ("Q","Thamud","Thamud carved homes out of mountains. Allah sent them Salih, who called them to worship Allah alone. They asked for a sign, and a she-camel came as Allah's sign. They were told to let her graze freely and share the water with her on alternate days."),
 ("Q","The punishment","The worst of them killed the she-camel. Salih told them they had three days. Then a mighty blast seized them, and they lay dead in their homes. Salih and the believers were saved."),
 ("H","The Prophet ﷺ at their land","On the way to Tabuk the companions stopped at al-Hijr, the land of Thamud. The Prophet ﷺ told them not to drink its water or use it for dough, and to pass by such places weeping, in fear of the same fate."),
 ("HIS","Where they lived","Al-Hijr is identified with Hegra (Mada'in Salih) near Al-Ula in north-west Saudi Arabia. The carved tombs seen there today were made by the Nabataeans, a later people, which historians note."),
], q=["7:73-79","11:61-68","26:141-159","91:11-15"], h=[("bukhari","3379")])

add("ibrahim","prophets","Ibrahim (AS) / Abraham","إبراهيم","Khalil Allah, the father of prophets","About 2000 BCE (historians' estimate)",[
 ("Q","Searching for the truth","Ibrahim grew up among idol worshippers; his father Azar made idols. Looking at a star, the moon and the sun, he showed his people that whatever sets cannot be God, and said: \"I have turned my face to the One who created the heavens and the earth.\""),
 ("Q","Breaking the idols","While his people were away, he broke their idols except the biggest one. When they asked, he told them to ask the big one, if it could speak. They admitted idols cannot speak, yet still threw him into a huge fire. Allah said: \"O fire, be cool and safe for Ibrahim.\""),
 ("H","Allah is enough","The Prophet ﷺ said Ibrahim's last words as he was thrown into the fire were: \"Hasbunallahu wa ni'mal wakil\" (Allah is enough for us, and He is the best One to rely on)."),
 ("Q","The sacrifice","Ibrahim saw in a dream that he was sacrificing his son. His son said: \"Father, do as you are commanded. You will find me, if Allah wills, patient.\" When both submitted, Allah called out and replaced the son with a great sacrifice. Eid al-Adha remembers this."),
 ("Q","The Kaaba","Ibrahim and Ismail raised the foundations of the House in Makkah, praying: \"Our Lord, accept this from us.\" Allah told Ibrahim to call people to Hajj."),
 ("H","Hajar and Zamzam","Ibrahim left Hajar and baby Ismail in the empty valley of Makkah by Allah's command. She ran between Safa and Marwah looking for water, and the angel uncovered the spring of Zamzam. Pilgrims walk between Safa and Marwah to this day."),
 ("DIFF","Which son was to be sacrificed","Most Muslim scholars say it was Ismail, because the Quran gives the good news of Ishaq after the sacrifice story. The Bible says Isaac."),
], q=["6:74-83","21:51-73","37:83-113","2:124-132","14:35-41","22:26-27"], h=[("bukhari","4564"),("bukhari","3364")])

add("lut","prophets","Lut (AS) / Lot","لوط","Sent to the people of Sodom","Time of Ibrahim",[
 ("Q","His people","Lut was Ibrahim's nephew who believed in him. He was sent to a people who did an indecency no nation had done before: men going to men instead of women, and committing highway robbery. He warned them, and they threatened to drive him out."),
 ("Q","The angels","Angels came to Lut in the form of men. His people rushed to them. The angels told Lut to leave at night with his family, except his wife, who would stay behind with the wrongdoers."),
 ("Q","The punishment","At dawn their town was turned upside down and stones of baked clay rained on it."),
 ("DIFF","Where it was","The towns are usually placed near the Dead Sea, in the Jordan valley. The exact site is not known for certain."),
], q=["7:80-84","11:69-83","15:51-77","26:160-175"])

add("ismail","prophets","Ismail (AS) / Ishmael","إسماعيل","Son of Ibrahim, builder of the Kaaba, ancestor of the Arabs","Time of Ibrahim",[
 ("Q","In the Quran","The Quran calls Ismail true to his promise, a messenger and a prophet, who told his family to pray and give zakah, and who was pleasing to his Lord."),
 ("H","Growing up in Makkah","He grew up in Makkah with his mother Hajar, near Zamzam. The tribe of Jurhum settled there, and he learned Arabic from them and married among them. With his father he built the Kaaba."),
 ("HIS","His descendants","The Prophet Muhammad ﷺ is a descendant of Ismail, through the tribe of Quraysh."),
], q=["19:54-55","2:127-129","37:101-107"], h=[("bukhari","3364")])

add("ishaq","prophets","Ishaq (AS) / Isaac","إسحاق","Son of Ibrahim and Sarah","Time of Ibrahim",[
 ("Q","The good news","Angels came to Ibrahim as guests and gave him and his wife Sarah, who was old, the good news of Ishaq, and after him Yaqub. Sarah laughed in surprise."),
 ("Q","A prophet","The Quran says Allah made Ishaq a prophet among the righteous and blessed him, and that from him came the prophets of the Children of Israel."),
], q=["11:69-73","37:112-113","21:72-73"])

add("yaqub","prophets","Yaqub (AS) / Jacob","يعقوب","Also called Israel; father of the twelve tribes","After Ishaq",[
 ("Q","His advice to his sons","At his death Yaqub asked his sons: \"What will you worship after me?\" They said: \"Your God, the God of your fathers Ibrahim, Ismail and Ishaq, One God.\""),
 ("Q","Patience over Yusuf","When his sons took Yusuf and returned with a shirt stained with false blood, he said: \"Beautiful patience.\" He wept until his eyes turned white but never lost hope in Allah, and was reunited with Yusuf in Egypt."),
 ("HIS","Israel","Yaqub is also called Israel. His twelve sons are the fathers of the twelve tribes of the Children of Israel (Bani Isra'il)."),
], q=["2:132-133","12:4-18","12:83-100"])

add("yusuf","prophets","Yusuf (AS) / Joseph","يوسف","\"The best of stories\": from the well to the throne of Egypt","Time of Yaqub",[
 ("Q","The dream and the well","As a boy Yusuf dreamt that eleven stars, the sun and the moon bowed to him. His jealous brothers threw him into a well and told their father a wolf ate him. Travellers found him and sold him in Egypt."),
 ("Q","The test","He grew up in the house of al-Aziz, a high official. The official's wife tried to seduce him. He refused and said: \"I seek refuge in Allah.\" Even though he was innocent, he was put in prison, and said prison was dearer to him than sin."),
 ("Q","From prison to power","In prison he called his fellow prisoners to Allah and explained their dreams. Later he explained the king's dream: seven years of plenty and seven years of famine. He was made in charge of Egypt's stores."),
 ("Q","Forgiveness","In the famine his brothers came to buy food and did not recognise him. In the end he told them who he was and said: \"No blame on you today. Allah will forgive you.\" His parents came to Egypt and they all bowed, as in the dream."),
 ("H","The noblest","The Prophet ﷺ called Yusuf the most honourable of people by lineage: a prophet, son of a prophet, son of a prophet, son of Allah's khalil Ibrahim."),
], q=["12:1-111"], h=[("bukhari","3353")])

add("ayyub","prophets","Ayyub (AS) / Job","أيوب","The example of patience","Date unknown",[
 ("Q","Tested with hardship","Ayyub was tested with illness and loss. He called his Lord: \"Harm has touched me, and You are the Most Merciful of the merciful.\" Allah answered him, told him to strike the ground with his foot, and a spring came out to wash and drink from. He was healed and his family returned to him, with as many again."),
 ("Q","The Quran's praise","Allah said: \"We found him patient. What an excellent servant. He always turned back to Allah.\""),
 ("H","Golden locusts","The Prophet ﷺ said that when Ayyub was bathing, golden locusts fell on him and he gathered them. Allah asked: \"Did I not make you rich enough?\" He said: \"Yes, but I can never have enough of Your blessings.\""),
 ("NC","Length of his illness","Popular stories give exact numbers of years for his illness. These come from Isra'iliyyat and are not confirmed."),
], q=["21:83-84","38:41-44"], h=[("bukhari","279")])

add("shuayb","prophets","Shuayb (AS)","شعيب","Sent to Madyan; honesty in trade","After Ibrahim",[
 ("Q","His message","Shuayb was sent to the people of Madyan and al-Aykah. Besides calling them to worship Allah alone, he told them to give full measure and weight and not cheat people of their things."),
 ("Q","Their answer and end","They mocked him: \"Does your prayer tell you that we must leave what our fathers worshipped, or stop doing what we like with our money?\" A terrible punishment took them: an earthquake, a blast, and a day of a shading cloud."),
 ("DIFF","Was he Musa's father-in-law?","The Quran tells of an old man in Madyan whose daughter Musa married. Many say this was Shuayb; others, including Ibn Kathir, say it was another righteous man, since the Quran does not name him."),
], q=["7:85-93","11:84-95","26:176-191","28:22-28"])

add("musa","prophets","Musa (AS) / Moses","موسى","Kalim Allah: the one Allah spoke to; Pharaoh, the sea, the Torah","About 1300 BCE (historians' estimate)",[
 ("Q","Born under Pharaoh","Pharaoh enslaved the Children of Israel and killed their baby boys. Allah inspired Musa's mother to put him in a box on the river. He was taken into Pharaoh's own house, and Pharaoh's wife Asiyah said: \"Do not kill him.\" Allah returned him to his mother to nurse."),
 ("Q","Madyan and the fire","As a young man he accidentally killed an Egyptian in a fight and fled to Madyan, where he married and worked for years. Coming back, he saw a fire at Mount Tur. There Allah spoke to him: \"I am Allah. Worship Me.\" He was given the signs of the staff that became a snake and the hand that shone white."),
 ("Q","Musa and Pharaoh","With his brother Harun, he went to Pharaoh, who claimed to be god. Pharaoh's magicians threw ropes that looked like snakes; Musa's staff swallowed them. The magicians fell down in sajdah and believed, even when Pharaoh threatened to crucify them."),
 ("Q","The sea","Musa led the Children of Israel out at night. Pharaoh's army chased them to the sea. Allah told Musa to strike it with his staff, and it parted. They crossed, and Pharaoh and his army drowned. As he drowned Pharaoh said he believed, but it was too late; Allah said his body would be kept as a sign."),
 ("Q","The Torah and the calf","At the mountain Musa received the Tawrah (Torah) on tablets. While he was away, as-Samiri made a golden calf and many worshipped it. Musa was angry, and the people repented."),
 ("Q / H","Musa and al-Khidr","Musa travelled to meet a servant of Allah with special knowledge, al-Khidr. He saw him make a hole in a boat, kill a boy, and repair a wall for no payment. Each had a hidden wise reason, which al-Khidr explained in the end. The Prophet ﷺ told this story in detail."),
 ("DIFF","Where Mount Tur is","The traditional site is Jabal Musa in the Sinai, Egypt. Some modern writers suggest a mountain in north-west Arabia. The Quran does not settle it."),
], q=["28:3-46","20:9-98","7:103-162","26:10-68","10:75-92","18:60-82"], h=[("bukhari","3401"),("bukhari","3438")])

add("harun","prophets","Harun (AS) / Aaron","هارون","Musa's brother and helper","Time of Musa",[
 ("Q","Musa's request","At the mountain Musa asked Allah to make his brother Harun his helper, because Harun spoke more clearly. Allah granted it and made Harun a prophet."),
 ("Q","The golden calf","When Musa went to the mountain he left Harun in charge. While he was away the people worshipped the calf. Harun warned them but they would not listen until Musa came back. Harun told Musa he was afraid of causing a split among them."),
], q=["20:29-36","20:90-94","19:53"])

add("dhulkifl","prophets","Dhul-Kifl (AS)","ذو الكفل","Named among the patient and the best","Date unknown",[
 ("Q","In the Quran","Dhul-Kifl is named twice, with Ismail and Idris, as one of the patient and one of the best. The Quran says nothing more about him."),
 ("DIFF","Who he was","Scholars differ on whether he was a prophet or a righteous man, and who he was. Some link him with Ezekiel of the Bible. Nothing certain is known."),
], q=["21:85-86","38:48"])

add("dawud","prophets","Dawud (AS) / David","داود","King, prophet, and given the Zabur","About 1000 BCE",[
 ("Q","Dawud and Jalut","As a young man in Talut's (Saul's) army, Dawud killed Jalut (Goliath). Allah gave him kingship and wisdom."),
 ("Q","His gifts","Allah gave him the Zabur (Psalms). The mountains and birds glorified Allah with him, and Allah softened iron for him to make coats of armour."),
 ("H","His worship","The Prophet ﷺ said the most beloved fasting to Allah is the fasting of Dawud: fasting one day and not the next. He also slept half the night, prayed a third and slept a sixth."),
], q=["2:249-251","34:10-11","38:17-26","21:78-80"], h=[("bukhari","3420")])

add("sulayman","prophets","Sulayman (AS) / Solomon","سليمان","Son of Dawud, with a kingdom like no other","After Dawud",[
 ("Q","A unique kingdom","Sulayman asked Allah for a kingdom no one after him would have. Allah made the wind run at his command, gave him rule over jinn who built for him, and taught him the speech of birds."),
 ("Q","The ant and the hoopoe","Marching with his army, he heard an ant warn the other ants. He smiled and thanked Allah. The hoopoe bird brought him news of a queen of Saba (Sheba) whose people worshipped the sun."),
 ("Q","The Queen of Saba","Sulayman wrote to her, calling her to Islam. Her throne was brought to him in the blink of an eye. When she came she saw his palace and said: \"I submit, with Sulayman, to Allah, Lord of the worlds.\""),
 ("Q","His death","He died leaning on his staff, and the jinn kept working, not knowing, until a creature of the earth ate the staff and he fell. Then the jinn realised they did not know the unseen."),
], q=["27:15-44","38:30-40","34:12-14","21:81-82"])

add("ilyas","prophets","Ilyas (AS) / Elijah","إلياس","Called his people away from the idol Ba'l","After Sulayman",[
 ("Q","In the Quran","Ilyas called his people: \"Do you call on Ba'l and leave the best of creators, Allah, your Lord and the Lord of your forefathers?\" They denied him, except Allah's sincere servants."),
], q=["37:123-132","6:85"])

add("alyasa","prophets","Al-Yasa (AS) / Elisha","اليسع","Named among the best","After Ilyas",[
 ("Q","In the Quran","Al-Yasa is named twice among the prophets Allah favoured and among the best. The Quran gives no story about him."),
 ("HIS","Who he was","Historians say he was a follower and successor of Ilyas, as in the Bible."),
], q=["6:86","38:48"])

add("yunus","prophets","Yunus (AS) / Jonah","يونس","Dhun-Nun: the man of the whale","Date unknown",[
 ("Q","Leaving in anger","Yunus was sent to a people who did not believe. He left them in anger before Allah allowed him, and boarded a ship. Lots were drawn and he was thrown into the sea, where a great fish swallowed him."),
 ("Q","The prayer in the darkness","In the darkness he called: \"La ilaha illa anta, subhanaka, inni kuntu min az-zalimin\" (There is no god but You. Glory be to You. I was among the wrongdoers). Allah saved him, and the fish threw him onto the shore, where a gourd plant grew over him."),
 ("Q","A people who believed","His people of over a hundred thousand believed, and Allah removed the punishment from them. The Quran says they are the only town that believed when they saw the punishment and benefited from it."),
 ("H","Humility","The Prophet ﷺ said: \"No one should say I am better than Yunus bin Matta.\""),
 ("HIS","Where","His people are usually placed at Nineveh, near Mosul in Iraq."),
], q=["37:139-148","21:87-88","10:98","68:48-50"], h=[("bukhari","3395")])

add("zakariya","prophets","Zakariya (AS)","زكريا","Guardian of Maryam, father of Yahya","Time of Maryam",[
 ("Q","Maryam's guardian","Zakariya looked after Maryam in her prayer room. Every time he came in, he found food with her. She said: \"It is from Allah.\""),
 ("Q","A secret prayer","Old, with a wife who could not have children, he called Allah quietly for a son to carry on. The angels gave him the news of Yahya, and as a sign he could not speak to people for three nights except by signs."),
 ("H","His work","The Prophet ﷺ said Zakariya was a carpenter."),
], q=["3:37-41","19:2-11","21:89-90"], h=[("muslim","6162")])

add("yahya","prophets","Yahya (AS) / John","يحيى","Gentle, pure, and given wisdom as a child","Time of Isa",[
 ("Q","In the Quran","Allah told Yahya: \"Hold the Book firmly,\" and gave him wisdom as a child, tenderness and purity. He was dutiful to his parents, not arrogant. \"Peace on him the day he was born, the day he dies, and the day he is raised alive.\""),
 ("H","With Isa","On the night of the Mi'raj, the Prophet ﷺ met Yahya and Isa together in the second heaven. They were cousins."),
], q=["19:12-15","3:39"], h=[("bukhari","3430")])

add("isa","prophets","Isa (AS) / Jesus","عيسى","The Messiah, son of Maryam; raised up and will return","About 2,000 years ago",[
 ("Q","His birth","The angels gave Maryam the news of a son, \"his name the Messiah, Isa son of Maryam\". She asked how, when no man had touched her. Allah said: \"Be,\" and it is. She gave birth under a palm tree, and as a baby in the cradle Isa spoke: \"I am a servant of Allah. He gave me the Book and made me a prophet.\""),
 ("Q","His miracles","By Allah's permission he made a bird from clay and it flew, healed the blind and the leper, and brought the dead to life. Allah gave him the Injil (Gospel) and support from Ruh al-Qudus (Jibril)."),
 ("Q","His message","He called people to worship Allah alone: \"Allah is my Lord and your Lord, so worship Him.\" The Quran says he was not God or son of God, and that his creation is like Adam's, created from dust. On the Last Day he will deny ever telling people to worship him."),
 ("Q","Not killed, not crucified","His enemies plotted against him. The Quran says: \"They did not kill him and they did not crucify him, but it was made to appear so to them... Allah raised him up to Himself.\""),
 ("H","He will return","The Prophet ﷺ said the son of Mary will descend as a just ruler, break the cross, kill the pig and abolish the jizyah, and wealth will be so plentiful no one will take it. He will kill the Dajjal. See: End times."),
 ("H","Closest to the Prophet ﷺ","The Prophet ﷺ said: \"I am the closest of all people to the son of Mary. There was no prophet between me and him.\""),
 ("DIFF","How he was raised","Most scholars say he was raised alive, body and soul. A minority say he was made to sleep first. Who was made to look like him is not stated in the Quran; reports on it are not certain."),
], q=["3:42-59","19:16-36","5:110-118","4:157-159","61:6","43:57-61"], h=[("bukhari","3448"),("bukhari","3442"),("muslim","7373")])

add("muhammad","prophets","Muhammad ﷺ","محمد","The final messenger, sent to all people","570 to 632 CE",[
 ("HIS","Birth and youth","Born in Makkah around 570 CE, the Year of the Elephant, into the Banu Hashim clan of Quraysh. His father Abdullah died before his birth, his mother Aminah when he was six, then his grandfather Abd al-Muttalib; his uncle Abu Talib raised him. He was known as al-Amin, the trustworthy. At 25 he married Khadijah."),
 ("H","The first revelation (610 CE)","At about 40 he used to go to the cave of Hira. There Jibril came and said: \"Read!\" and gave him the first verses of Surah al-Alaq. He came home trembling, and Khadijah comforted him: \"Allah will never disgrace you.\""),
 ("HIS","Makkah: 13 years","He called people to Islam, first privately then openly. Quraysh persecuted the Muslims: Bilal was tortured, Sumayyah was killed. Some Muslims moved to Abyssinia. The family was boycotted for about three years. In the Year of Sorrow both Khadijah and Abu Talib died, and the people of Ta'if stoned him."),
 ("Q / H","Isra and Mi'raj","In one night he was taken from Makkah to Masjid al-Aqsa in Jerusalem, where he led the prophets in prayer, then up through the heavens. The five daily prayers were made obligatory then."),
 ("HIS","Hijrah (622 CE)","After the people of Yathrib accepted Islam, he moved there with Abu Bakr, hiding three nights in the cave of Thawr. Yathrib became al-Madinah. The Islamic calendar starts from this year."),
 ("HIS","Madinah: 10 years","He built the mosque, joined the Muhajirun and Ansar as brothers and set up the Constitution of Madinah. Battles followed: Badr (624), Uhud (625), the Trench (627). The Treaty of Hudaybiyyah (628) opened the way, and Makkah was taken almost without a fight in 630, when he forgave his old enemies."),
 ("HIS","Farewell and death (632 CE)","He made his only Hajj in 632 and gave the Farewell Sermon. A few months later he fell ill and died in the room of Aishah in Madinah, aged about 63, where he is buried."),
], q=["33:40","21:107","96:1-5","17:1","53:1-18","9:40","48:1","5:3"], h=[("bukhari","3"),("bukhari","3887")])

# ---- Other Quran stories ----
add("maryam","quran","Maryam (AS) / Mary","مريم","The best of women, mother of Isa","About 2,000 years ago",[
 ("Q","Chosen","Her mother, the wife of Imran, promised her baby to Allah's service. Allah accepted her and Zakariya looked after her. The angels said: \"Allah has chosen you and purified you, and chosen you over the women of the worlds.\""),
 ("Q","The birth of Isa","Jibril came to her in the form of a man and gave her the news of a pure son. In the pains of birth she held a palm tree and wished she had died. She was told to shake the palm for fresh dates and drink from a stream. When her people accused her, she pointed to the baby, and he spoke."),
 ("H","Her rank","The Prophet ﷺ said Maryam daughter of Imran was the best woman of her time, and that among women only Asiyah (Pharaoh's wife) and Maryam reached perfection, with others of this ummah."),
 ("Q","A surah in her name","Surah 19 is named after her. She is the only woman named in the Quran."),
], q=["3:35-47","19:16-34","66:12"], h=[("bukhari","3432"),("bukhari","3411")])

add("khidr","quran","Al-Khidr","الخضر","The servant of Allah whom Musa travelled to learn from","Time of Musa",[
 ("Q","The story","See Musa (AS): Musa went to \"one of Our servants to whom We gave mercy and knowledge from Us\". The three strange actions, and their hidden reasons, are in Surah al-Kahf."),
 ("H","His name","The Prophet ﷺ named him al-Khadir in the hadith that tells this story in detail."),
 ("DIFF","Prophet or saint, alive or not","Scholars differ on whether he was a prophet or a righteous servant, and most say he has died. Popular stories that he is still alive are not proven."),
], q=["18:60-82"], h=[("bukhari","3401")])

add("dhulqarnayn","quran","Dhul-Qarnayn","ذو القرنين","A righteous ruler who built the barrier against Yajuj and Majuj","Ancient times",[
 ("Q","His journeys","Allah gave him power on earth. He travelled to where the sun set, to where it rose, and to a place between two mountains. Everywhere he ruled justly."),
 ("Q","The barrier","A people there complained that Yajuj and Majuj spread corruption. He built a barrier of iron blocks with molten copper poured over it, and said: \"This is a mercy from my Lord. When His promise comes, He will level it.\""),
 ("DIFF","Who he was","Scholars differ. Some said Alexander the Great, which many scholars including Ibn Kathir rejected, as Alexander was not a believer. Many modern writers suggest Cyrus the Great of Persia. The Quran does not say."),
], q=["18:83-98"])

add("kahf","quran","People of the Cave (Ashab al-Kahf)","أصحاب الكهف","Young believers who slept for 309 years","Date unknown",[
 ("Q","The story","Some young men believed in Allah while their people worshipped others. They hid in a cave, and Allah made them sleep for 300 years, plus nine. Their dog lay at the entrance. When they woke, they thought they had slept a day."),
 ("Q","How many?","People argued whether they were three, five or seven. Allah says: \"My Lord knows best their number.\""),
 ("DIFF","Where the cave is","Ephesus in Turkey and a cave near Amman in Jordan are both claimed. The Quran does not name the place."),
], q=["18:9-26"])

add("luqman","quran","Luqman","لقمان","A wise man and his advice to his son","Date unknown",[
 ("Q","His advice","Allah gave Luqman wisdom. He told his son: do not associate anything with Allah; Allah sees even a mustard seed hidden in a rock; pray, call to good, forbid wrong and be patient; do not turn your cheek away from people in pride, and do not walk arrogantly; walk moderately and lower your voice."),
 ("DIFF","Who he was","Most scholars say he was a wise righteous man, not a prophet."),
], q=["31:12-19"])
