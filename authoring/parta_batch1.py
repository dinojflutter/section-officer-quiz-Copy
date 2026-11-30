"""Part A, batch 1 – Level I and Level II items in the official PSC formats (bilingual).

Compile:  python authoring/parta_batch1.py   ->  content/authored/A-batch-001.json
Each item cites the kind of source it was checked against. Status 'reviewed' = checked by the author;
change to 'verified' after a second human check.
"""
import itertools
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from qlib import CONTENT, dump_json, make_q  # noqa: E402

ST_EN = ["Both 1 and 2 are correct", "Only 1 is correct", "Only 2 is correct", "Neither 1 nor 2 is correct"]
ST_NP = ["१ र २ दुवै सही", "१ मात्र सही", "२ मात्र सही", "१ र २ दुवै गलत"]
AR_EN = ["Both A and R are true, and R is the correct explanation of A", "Both A and R are true, but R is not the correct explanation of A",
         "A is true, but R is false", "A is false, but R is true"]
AR_NP = ["A र R दुवै सही छन् र R ले A को सही व्याख्या गर्छ", "A र R दुवै सही छन् तर R ले A को सही व्याख्या गर्दैन",
         "A सही छ तर R गलत छ", "A गलत छ तर R सही छ"]

CONST = "Constitution of Nepal (2072)"
# ---------------------------------------------------------------------------------------------
# st:    (unit, topic, s1_en, s1_np, t1, s2_en, s2_np, t2, explanation, source)
# ar:    (unit, topic, A_en, A_np, R_en, R_np, code 0-3, explanation, source)
# match: (unit, topic, title_en, title_np, [(left, right)...4], explanation, source)
# order: (unit, topic, ask_en, ask_np, [items in correct order], explanation, source)
# mcq:   (unit, topic, q_en, q_np, correct, [distractors], explanation, source, level)
# ---------------------------------------------------------------------------------------------
ST = [
    # A1.1 Geography
    ("A1.1", "Nepal geography", "The Mahabharat range is also known as the Lesser Himalaya.", "महाभारत शृङ्खलालाई लघु हिमालय पनि भनिन्छ।", True,
     "The Chure (Siwalik) range lies to the north of the Mahabharat range.", "चुरे (शिवालिक) शृङ्खला महाभारत शृङ्खलाको उत्तरमा पर्छ।", False,
     "Chure lies south of the Mahabharat range, between it and the Terai.", "Physical geography of Nepal"),
    ("A1.1", "Nepal geography", "Shey Phoksundo is the deepest lake of Nepal.", "शे-फोक्सुण्डो नेपालको सबैभन्दा गहिरो ताल हो।", True,
     "Rara Lake lies in Mugu district.", "रारा ताल मुगु जिल्लामा पर्छ।", True,
     "Shey Phoksundo (Dolpa) is the deepest; Rara (Mugu) is the largest lake.", "Physical geography of Nepal"),
    ("A1.1", "Nepal geography", "Tilicho Lake is located in Manang district.", "तिलिचो ताल मनाङ जिल्लामा पर्छ।", True,
     "Tilicho Lake is the largest lake of Nepal by area.", "क्षेत्रफलका आधारमा तिलिचो नेपालको सबैभन्दा ठूलो ताल हो।", False,
     "Tilicho is one of the highest lakes; the largest lake by area is Rara.", "Physical geography of Nepal"),
    ("A1.1", "Nepal geography", "The Karnali is the longest river of Nepal.", "कर्णाली नेपालको सबैभन्दा लामो नदी हो।", True,
     "After entering India, the Karnali is known as the Ghaghara.", "भारत प्रवेशपछि कर्णालीलाई घाघरा भनिन्छ।", True,
     "Both statements are correct.", "Physical geography of Nepal"),
    ("A1.1", "World geography", "The Tropic of Cancer passes through Nepal.", "कर्करेखा नेपाल भएर जान्छ।", False,
     "The Equator passes through Brazil.", "भूमध्यरेखा ब्राजिल भएर जान्छ।", True,
     "Nepal lies roughly between 26°22′N and 30°27′N, north of the Tropic of Cancer (about 23.4°N).", "World atlas"),
    ("A1.1", "Nepal geography", "Dolpa is the largest district of Nepal by area.", "क्षेत्रफलका आधारमा डोल्पा नेपालको सबैभन्दा ठूलो जिल्ला हो।", True,
     "Kathmandu is the smallest district of Nepal by area.", "क्षेत्रफलका आधारमा काठमाडौँ नेपालको सबैभन्दा सानो जिल्ला हो।", False,
     "The smallest district by area is Bhaktapur.", "Survey Department / district profiles"),
    # A1.2 History
    ("A1.2", "Nepal history", "Prithvi Narayan Shah conquered Kantipur during Indra Jatra.", "पृथ्वीनारायण शाहले इन्द्रजात्राका दिन कान्तिपुर विजय गरे।", True,
     "Prithvi Narayan Shah gave his 'Dibya Upadesh' in Kathmandu.", "पृथ्वीनारायण शाहले 'दिव्य उपदेश' काठमाडौँमा दिएका थिए।", False,
     "The Dibya Upadesh was given at Nuwakot towards the end of his life.", "History of modern Nepal"),
    ("A1.2", "Culture", "Araniko was a Nepali artist who worked at the court of Kublai Khan.", "अरनिको कुब्लाई खानको दरबारमा काम गर्ने नेपाली कलाकार थिए।", True,
     "Araniko built the White Stupa (Baita) in Beijing.", "अरनिकोले बेइजिङमा श्वेत चैत्य (बाइथा) निर्माण गरे।", True,
     "Both are correct: the White Dagoba of Miaoying Temple is credited to Araniko.", "History of Nepal–China relations"),
    ("A1.2", "Culture", "Lumbini is the birthplace of Gautam Buddha.", "लुम्बिनी गौतम बुद्धको जन्मस्थल हो।", True,
     "Lumbini was inscribed on the World Heritage List in 1979.", "लुम्बिनी सन् १९७९ मा विश्व सम्पदा सूचीमा सूचीकृत भयो।", False,
     "Lumbini was inscribed in 1997; Kathmandu Valley and Sagarmatha National Park were inscribed in 1979.", "UNESCO World Heritage List"),
    ("A1.2", "Nepal history", "The first People's Movement (Jana Andolan I) took place in 2046 BS.", "पहिलो जनआन्दोलन वि.सं. २०४६ मा भएको थियो।", True,
     "The monarchy in Nepal was formally abolished in 2063 BS.", "नेपालमा राजतन्त्र वि.सं. २०६३ मा औपचारिक रूपमा अन्त्य भयो।", False,
     "The first Constituent Assembly abolished the monarchy on 15 Jestha 2065 BS.", "History of modern Nepal"),
    ("A1.2", "World history", "The Magna Carta was sealed in 1215 AD.", "म्याग्नाकार्टा सन् १२१५ मा जारी भयो।", True,
     "The French Revolution began in 1776 AD.", "फ्रान्सेली क्रान्ति सन् १७७६ मा सुरु भयो।", False,
     "The French Revolution began in 1789; 1776 is the American Declaration of Independence.", "World history"),
    ("A1.2", "Nepal history", "The Kot Massacre took place in 1846 AD.", "कोतपर्व सन् १८४६ मा भएको थियो।", True,
     "Jung Bahadur Rana visited Britain in 1850 AD.", "जङ्गबहादुर राणाले सन् १८५० मा बेलायत भ्रमण गरे।", True,
     "Both are correct.", "History of modern Nepal"),
    ("A1.2", "Nepal history", "The first Muluki Ain was promulgated in 1910 BS.", "पहिलो मुलुकी ऐन वि.सं. १९१० मा जारी भयो।", True,
     "The sati system was abolished by Chandra Shumsher.", "सतीप्रथा चन्द्रशमशेरले उन्मूलन गरेका हुन्।", True,
     "Both are correct (Muluki Ain 1910 BS under Jung Bahadur; sati abolished 1977 BS / 1920 AD).", "History of modern Nepal"),
    # A1.3 Polity
    ("A1.3", "Constitution", "The Constitution of Nepal has 35 parts and 308 articles.", "नेपालको संविधानमा ३५ भाग र ३०८ धारा छन्।", True,
     "The Constitution of Nepal has 9 schedules.", "नेपालको संविधानमा ९ अनुसूची छन्।", True, "Both are correct.", CONST),
    ("A1.3", "Federal Parliament", "The House of Representatives has 275 members.", "प्रतिनिधि सभामा २७५ सदस्य हुन्छन्।", True,
     "165 members of the House of Representatives are elected through proportional representation.", "प्रतिनिधि सभाका १६५ सदस्य समानुपातिक निर्वाचन प्रणालीबाट निर्वाचित हुन्छन्।", False,
     "165 are elected by first-past-the-post; 110 by proportional representation.", CONST + ", Article 84"),
    ("A1.3", "Federal Parliament", "Members of the National Assembly serve a six-year term.", "राष्ट्रिय सभाका सदस्यको पदावधि छ वर्षको हुन्छ।", True,
     "The President nominates three members of the National Assembly.", "राष्ट्रपतिले राष्ट्रिय सभामा तीन जना सदस्य मनोनीत गर्छन्।", True,
     "Both are correct: 56 elected (8 per province) + 3 nominated = 59.", CONST + ", Article 86"),
    ("A1.3", "Federalism", "Nepal has 6 metropolitan cities.", "नेपालमा ६ वटा महानगरपालिका छन्।", True,
     "Nepal has 11 rural municipalities.", "नेपालमा ११ वटा गाउँपालिका छन्।", False,
     "There are 460 rural municipalities; 11 is the number of sub-metropolitan cities.", "Ministry of Federal Affairs and General Administration"),
    ("A1.3", "Federalism", "Pokhara is the capital of Gandaki Province.", "पोखरा गण्डकी प्रदेशको राजधानी हो।", True,
     "Kathmandu is the capital of Bagmati Province.", "काठमाडौँ बागमती प्रदेशको राजधानी हो।", False,
     "The capital of Bagmati Province is Hetauda.", "Provincial government records"),
    ("A1.3", "Executive", "The Prime Minister is appointed under Article 76 of the Constitution.", "प्रधानमन्त्रीको नियुक्ति संविधानको धारा ७६ अन्तर्गत हुन्छ।", True,
     "The Vice-President is elected by the members of the Federal Parliament only.", "उपराष्ट्रपति सङ्घीय संसदका सदस्यहरूबाट मात्र निर्वाचित हुन्छन्।", False,
     "The Vice-President, like the President, is elected by an electoral college of Federal Parliament and Provincial Assembly members.", CONST + ", Articles 62 and 67"),
    ("A1.3", "Judiciary", "The Chief Justice is appointed by the President on the recommendation of the Constitutional Council.", "प्रधानन्यायाधीशको नियुक्ति संवैधानिक परिषद्को सिफारिसमा राष्ट्रपतिले गर्छन्।", True,
     "The Supreme Court may have up to 20 judges in addition to the Chief Justice.", "सर्वोच्च अदालतमा प्रधानन्यायाधीशबाहेक बढीमा २० जना न्यायाधीश रहन सक्छन्।", True,
     "Both are correct.", CONST + ", Article 129"),
    # A1.4 Economy
    ("A1.4", "Public finance", "Value Added Tax (VAT) was introduced in Nepal in 2054 BS.", "नेपालमा मूल्य अभिवृद्धि कर वि.सं. २०५४ मा लागू भयो।", True,
     "Nepal's fiscal year begins on 1 Baishakh.", "नेपालको आर्थिक वर्ष बैशाख १ गतेबाट सुरु हुन्छ।", False,
     "Nepal's fiscal year begins on 1 Shrawan.", "Ministry of Finance"),
    ("A1.4", "Banking", "Nepal Bank Limited is the first commercial bank of Nepal.", "नेपाल बैंक लिमिटेड नेपालको पहिलो वाणिज्य बैंक हो।", True,
     "Nepal Rastra Bank was established in 2013 BS.", "नेपाल राष्ट्र बैंक वि.सं. २०१३ मा स्थापना भएको हो।", True,
     "Both are correct (Nepal Bank 1994 BS; NRB 2013 BS).", "Nepal Rastra Bank"),
    ("A1.4", "Energy", "The Upper Tamakoshi Hydropower Project is in Dolakha district.", "माथिल्लो तामाकोसी जलविद्युत आयोजना दोलखा जिल्लामा छ।", True,
     "Its installed capacity is 456 MW.", "यसको जडित क्षमता ४५६ मेगावाट हो।", True, "Both are correct.", "Nepal Electricity Authority"),
    ("A1.4", "Demography", "The National Census 2078 recorded Nepal's population as about 2.92 crore.", "राष्ट्रिय जनगणना २०७८ अनुसार नेपालको जनसङ्ख्या करिब २ करोड ९२ लाख छ।", True,
     "The National Census 2078 recorded an annual population growth rate of 1.35%.", "राष्ट्रिय जनगणना २०७८ अनुसार वार्षिक जनसङ्ख्या वृद्धिदर १.३५% छ।", False,
     "Census 2078 recorded 0.92%; 1.35% was the rate in Census 2068.", "National Statistics Office, Census 2078"),
    ("A1.4", "Infrastructure", "Gautam Buddha International Airport is in Rupandehi district.", "गौतम बुद्ध अन्तर्राष्ट्रिय विमानस्थल रुपन्देही जिल्लामा छ।", True,
     "Pokhara International Airport began operation in 2079 BS.", "पोखरा अन्तर्राष्ट्रिय विमानस्थल वि.सं. २०७९ मा सञ्चालनमा आयो।", True,
     "Both are correct.", "Civil Aviation Authority of Nepal"),
    ("A1.4", "Trade", "Nepal became a member of the WTO in 2004.", "नेपाल सन् २००४ मा विश्व व्यापार सङ्गठनको सदस्य बन्यो।", True,
     "The WTO headquarters is in New York.", "विश्व व्यापार सङ्गठनको मुख्यालय न्युयोर्कमा छ।", False,
     "The WTO is headquartered in Geneva.", "World Trade Organization"),
    # A1.5 Environment
    ("A1.5", "Protected areas", "Chitwan National Park is the first national park of Nepal.", "चितवन राष्ट्रिय निकुञ्ज नेपालको पहिलो राष्ट्रिय निकुञ्ज हो।", True,
     "Koshi Tappu was Nepal's first Ramsar site.", "कोशी टप्पु नेपालको पहिलो रामसार क्षेत्र हो।", True, "Both are correct.", "Department of National Parks and Wildlife Conservation"),
    ("A1.5", "Protected areas", "Nepal has 12 national parks.", "नेपालमा १२ वटा राष्ट्रिय निकुञ्ज छन्।", True,
     "Nepal has 3 wildlife reserves.", "नेपालमा ३ वटा वन्यजन्तु आरक्ष छन्।", False,
     "After Parsa and Shuklaphanta became national parks, Koshi Tappu is the only wildlife reserve.", "Department of National Parks and Wildlife Conservation"),
    ("A1.5", "Climate change", "The Montreal Protocol deals with ozone-depleting substances.", "मोन्ट्रियल प्रोटोकल ओजोन तह क्षय गर्ने पदार्थसँग सम्बन्धित छ।", True,
     "The Kyoto Protocol was adopted in 2015.", "क्योटो प्रोटोकल सन् २०१५ मा पारित भयो।", False,
     "The Kyoto Protocol was adopted in 1997; the Paris Agreement in 2015.", "UNFCCC"),
    ("A1.5", "Climate change", "The Paris Agreement was adopted at COP21.", "पेरिस सम्झौता COP21 मा पारित भयो।", True,
     "The Paris Agreement aims to limit global warming to well below 2°C.", "पेरिस सम्झौताले विश्वव्यापी तापक्रम वृद्धिलाई २°C भन्दा धेरै कम राख्ने लक्ष्य राखेको छ।", True,
     "Both are correct.", "UNFCCC"),
    ("A1.5", "National symbols", "The Danfe is the national bird of Nepal.", "डाँफे नेपालको राष्ट्रिय पक्षी हो।", True,
     "The one-horned rhinoceros is the national animal of Nepal.", "एकसिङ्गे गैँडा नेपालको राष्ट्रिय जनावर हो।", False,
     "The national animal is the cow.", CONST + ", Article 9"),
    ("A1.5", "Protected areas", "Annapurna Conservation Area is the largest conservation area of Nepal.", "अन्नपूर्ण संरक्षण क्षेत्र नेपालको सबैभन्दा ठूलो संरक्षण क्षेत्र हो।", True,
     "Annapurna Conservation Area is managed by the National Trust for Nature Conservation.", "अन्नपूर्ण संरक्षण क्षेत्रको व्यवस्थापन राष्ट्रिय प्रकृति संरक्षण कोषले गर्छ।", True,
     "Both are correct.", "NTNC"),
    # A1.6 Science
    ("A1.6", "Health", "Insulin is produced by the pancreas.", "इन्सुलिन प्याङ्क्रियाजले उत्पादन गर्छ।", True,
     "Deficiency of insulin causes diabetes mellitus.", "इन्सुलिनको कमीले मधुमेह (डायबिटिज मेलिटस) हुन्छ।", True, "Both are correct.", "Human biology"),
    ("A1.6", "Health", "Deficiency of vitamin C causes scurvy.", "भिटामिन सीको कमीले स्कर्भी रोग लाग्छ।", True,
     "Deficiency of vitamin D causes night blindness.", "भिटामिन डीको कमीले रतन्धो हुन्छ।", False,
     "Night blindness is due to vitamin A deficiency; vitamin D deficiency causes rickets.", "Human biology"),
    ("A1.6", "Discoveries", "Penicillin was discovered by Alexander Fleming.", "पेनिसिलिन अलेक्जेन्डर फ्लेमिङले पत्ता लगाएका हुन्।", True,
     "Louis Pasteur developed the first smallpox vaccine.", "लुई पाश्चरले बिफर (स्मलपक्स) को पहिलो खोप विकास गरे।", False,
     "The smallpox vaccine was developed by Edward Jenner.", "History of science"),
    ("A1.6", "Physics", "Sound travels faster in a vacuum than in air.", "ध्वनि हावामा भन्दा शून्यमा छिटो यात्रा गर्छ।", False,
     "Light travels faster than sound in air.", "हावामा प्रकाश ध्वनिभन्दा छिटो यात्रा गर्छ।", True,
     "Sound needs a medium and cannot travel in a vacuum.", "Basic physics"),
    ("A1.6", "Health", "Malaria is caused by a protozoan (Plasmodium).", "औलो प्लाज्मोडियम नामक प्रोटोजोआले गराउँछ।", True,
     "Malaria spreads through the bite of the female Anopheles mosquito.", "औलो पोथी एनोफिलिज लामखुट्टेको टोकाइबाट सर्छ।", True, "Both are correct.", "WHO fact sheet"),
    ("A1.6", "Health", "Dengue is spread by the Aedes mosquito.", "डेङ्गु एडिस लामखुट्टेबाट सर्छ।", True,
     "Dengue is caused by a bacterium.", "डेङ्गु ब्याक्टेरियाका कारण लाग्छ।", False, "Dengue is caused by a virus.", "WHO fact sheet"),
    ("A1.6", "Genetics", "DNA has a double-helix structure.", "डीएनएको संरचना दोहोरो कुण्डलीदार (डबल हेलिक्स) हुन्छ।", True,
     "The double-helix model was proposed by Watson and Crick in 1953.", "डबल हेलिक्स मोडेल वाट्सन र क्रिकले सन् १९५३ मा प्रस्तुत गरेका हुन्।", True,
     "Both are correct.", "History of science"),
    # A1.7 International
    ("A1.7", "SAARC", "SAARC was established in Dhaka in 1985.", "सार्क सन् १९८५ मा ढाकामा स्थापना भयो।", True,
     "Afghanistan was a founding member of SAARC.", "अफगानिस्तान सार्कको संस्थापक सदस्य हो।", False,
     "Afghanistan joined in 2007 as the eighth member.", "SAARC Secretariat"),
    ("A1.7", "Diplomatic relations", "Nepal established diplomatic relations with the USA in 1947.", "नेपालले अमेरिकासँग सन् १९४७ मा कूटनीतिक सम्बन्ध स्थापना गर्‍यो।", True,
     "Nepal established diplomatic relations with China in 1955.", "नेपालले चीनसँग सन् १९५५ मा कूटनीतिक सम्बन्ध स्थापना गर्‍यो।", True,
     "Both are correct.", "Ministry of Foreign Affairs, Nepal"),
    ("A1.7", "United Nations", "The UN Charter was signed in San Francisco.", "संयुक्त राष्ट्रसङ्घको बडापत्र सान फ्रान्सिस्कोमा हस्ताक्षर भएको हो।", True,
     "United Nations Day is observed on 24 October.", "संयुक्त राष्ट्रसङ्घ दिवस अक्टोबर २४ मा मनाइन्छ।", True, "Both are correct.", "United Nations"),
    ("A1.7", "BIMSTEC", "The BIMSTEC Secretariat is in Dhaka.", "बिमस्टेकको सचिवालय ढाकामा छ।", True,
     "Nepal is a founding member of BIMSTEC.", "नेपाल बिमस्टेकको संस्थापक सदस्य हो।", False,
     "BIMSTEC was founded in 1997; Nepal joined in 2004.", "BIMSTEC Secretariat"),
    ("A1.7", "International organisations", "The IMF headquarters is in Washington, D.C.", "अन्तर्राष्ट्रिय मुद्रा कोषको मुख्यालय वासिङ्टन डी.सी.मा छ।", True,
     "The UNESCO headquarters is in Geneva.", "युनेस्कोको मुख्यालय जेनेभामा छ।", False, "UNESCO is headquartered in Paris.", "IMF / UNESCO"),
    ("A1.7", "Foreign policy", "The Panchsheel principles were first stated in a 1954 agreement between China and India.", "पञ्चशीलका सिद्धान्त सन् १९५४ मा चीन र भारतबीचको सम्झौतामा पहिलो पटक उल्लेख भएका हुन्।", True,
     "Panchsheel consists of seven principles.", "पञ्चशीलमा सातवटा सिद्धान्त छन्।", False, "Panchsheel has five principles.", "History of international relations"),
    ("A1.7", "United Nations", "Nepal joined the United Nations in 1955.", "नेपाल सन् १९५५ मा संयुक्त राष्ट्रसङ्घको सदस्य बन्यो।", True,
     "Nepal has served twice as a non-permanent member of the UN Security Council.", "नेपालले दुई पटक सुरक्षा परिषद्को अस्थायी सदस्यका रूपमा काम गरेको छ।", True,
     "Both are correct (1969–70 and 1988–89).", "Ministry of Foreign Affairs, Nepal"),
]

AR = [
    ("A1.2", "Nepal history", "Prithvi Narayan Shah described Nepal as 'a yam between two boulders'.", "पृथ्वीनारायण शाहले नेपाललाई 'दुई ढुङ्गाबीचको तरुल' भनेका थिए।",
     "He advised a cautious foreign policy towards China and British India.", "उनले चीन र ब्रिटिस भारतप्रति सन्तुलित एवं सतर्क परराष्ट्र नीति अपनाउन सल्लाह दिए।", 0,
     "The 'yam between two boulders' image expresses the need for a balanced policy between the two neighbours.", "Dibya Upadesh"),
    ("A1.2", "Nepal history", "Nepal was never colonised.", "नेपाल कहिल्यै उपनिवेश बनेन।",
     "Nepal signed the Treaty of Sugauli in 1816.", "नेपालले सन् १८१६ मा सुगौली सन्धि गर्‍यो।", 1,
     "Both are true, but signing the Sugauli treaty does not explain why Nepal remained independent.", "History of modern Nepal"),
    ("A1.3", "Constitution", "Nepal is a secular state.", "नेपाल धर्मनिरपेक्ष राज्य हो।",
     "In the Constitution, 'secular' means protection of religion and culture practised since ancient times, together with religious and cultural freedom.",
     "संविधानमा 'धर्मनिरपेक्ष' भन्नाले सनातनदेखि चलिआएको धर्म संस्कृतिको संरक्षणलगायत धार्मिक, सांस्कृतिक स्वतन्त्रता सम्झनुपर्छ।", 0,
     "Article 4 declares Nepal secular and its explanation defines the term as in R.", CONST + ", Article 4"),
    ("A1.3", "Federal Parliament", "The National Assembly is a permanent house.", "राष्ट्रिय सभा स्थायी सदन हो।",
     "One-third of its members retire every two years.", "यसका एक तिहाइ सदस्यको पदावधि प्रत्येक दुई वर्षमा समाप्त हुन्छ।", 0,
     "Because members retire in rotation, the house is never dissolved as a whole.", CONST + ", Article 86"),
    ("A1.4", "Economy", "Remittance is a major source of foreign exchange for Nepal.", "विप्रेषण नेपालको विदेशी मुद्राको प्रमुख स्रोत हो।",
     "A large number of Nepali workers are employed abroad.", "ठूलो सङ्ख्यामा नेपाली कामदार विदेशमा कार्यरत छन्।", 0,
     "Money sent home by workers abroad is the remittance inflow.", "Nepal Rastra Bank"),
    ("A1.5", "Climate change", "Carbon dioxide is a greenhouse gas.", "कार्बन डाइअक्साइड हरितगृह ग्यास हो।",
     "Carbon dioxide is the most abundant gas in the atmosphere.", "कार्बन डाइअक्साइड वायुमण्डलमा सबैभन्दा बढी पाइने ग्यास हो।", 2,
     "Nitrogen (about 78%) is the most abundant gas; CO₂ is a small fraction.", "Atmospheric science"),
    ("A1.5", "Disaster", "The Terai is prone to floods during the monsoon.", "मनसुनमा तराई क्षेत्र बाढीको जोखिममा हुन्छ।",
     "Most of Nepal's annual rainfall occurs during the monsoon season.", "नेपालको वार्षिक वर्षाको अधिकांश भाग मनसुनमा पर्छ।", 0,
     "Concentrated monsoon rainfall swells the rivers that flow into the low-lying Terai.", "Department of Hydrology and Meteorology"),
    ("A1.5", "Environment", "The ozone layer protects life on Earth.", "ओजोन तहले पृथ्वीमा जीवनको रक्षा गर्छ।",
     "It absorbs most of the Sun's harmful ultraviolet radiation.", "यसले सूर्यको हानिकारक पराबैजनी विकिरणको अधिकांश भाग सोस्छ।", 0,
     "R explains A.", "Atmospheric science"),
    ("A1.6", "Physics", "We see lightning before we hear thunder.", "हामी गर्जन सुन्नुअघि चट्याङको प्रकाश देख्छौँ।",
     "Light travels much faster than sound.", "प्रकाश ध्वनिभन्दा धेरै छिटो यात्रा गर्छ।", 0, "R explains A.", "Basic physics"),
    ("A1.6", "Health", "Antibiotics are effective against viral infections.", "एन्टिबायोटिक भाइरल सङ्क्रमणविरुद्ध प्रभावकारी हुन्छ।",
     "Antibiotics kill or inhibit the growth of bacteria.", "एन्टिबायोटिकले ब्याक्टेरियालाई मार्छ वा तिनको वृद्धि रोक्छ।", 3,
     "Antibiotics act on bacteria, not viruses, so A is false while R is true.", "WHO fact sheet"),
    ("A1.6", "Health", "Blood group O is called the universal donor.", "रक्त समूह O लाई सर्वदाता भनिन्छ।",
     "Red blood cells of group O lack A and B antigens.", "O समूहका रातो रक्तकोषमा A र B एन्टिजेन हुँदैनन्।", 0, "R explains A.", "Human biology"),
    ("A1.6", "Chemistry", "Iron rusts faster in humid air.", "आर्द्र हावामा फलामलाई छिटो खिया लाग्छ।",
     "Rusting needs both oxygen and moisture.", "खिया लाग्न अक्सिजन र चिस्यान दुवै चाहिन्छ।", 0, "R explains A.", "Basic chemistry"),
    ("A1.7", "Foreign policy", "Nepal follows a non-aligned foreign policy.", "नेपाल असंलग्न परराष्ट्र नीति अवलम्बन गर्छ।",
     "The Constitution directs the State to conduct foreign policy based on non-alignment and Panchsheel.", "संविधानले असंलग्नता र पञ्चशीलका आधारमा परराष्ट्र नीति सञ्चालन गर्न राज्यलाई निर्देश गर्छ।", 0,
     "Article 51 (state policies on international relations) gives the basis stated in R.", CONST + ", Article 51"),
    ("A1.7", "Diplomatic relations", "The United Kingdom is the country with which Nepal has the oldest diplomatic relations.", "नेपालको सबैभन्दा पुरानो कूटनीतिक सम्बन्ध बेलायतसँग छ।",
     "Relations with Britain date from the Treaty of Sugauli in 1816.", "बेलायतसँगको सम्बन्ध सन् १८१६ को सुगौली सन्धिदेखि सुरु भएको हो।", 0, "R explains A.", "Ministry of Foreign Affairs, Nepal"),
]

MATCH = [
    ("A1.1", "Nepal geography", "Match the lake with its district.", "ताललाई जिल्लासँग जोडा मिलाउनुहोस्।",
     [("Rara", "Mugu"), ("Phoksundo", "Dolpa"), ("Tilicho", "Manang"), ("Phewa", "Kaski")], "Rara–Mugu, Phoksundo–Dolpa, Tilicho–Manang, Phewa–Kaski.", "Physical geography of Nepal"),
    ("A1.1", "Nepal geography", "Match the mountain with its district.", "हिमाललाई जिल्लासँग जोडा मिलाउनुहोस्।",
     [("Sagarmatha (Everest)", "Solukhumbu"), ("Kanchenjunga", "Taplejung"), ("Makalu", "Sankhuwasabha"), ("Manaslu", "Gorkha")], "As listed.", "Physical geography of Nepal"),
    ("A1.1", "World geography", "Match the country with its capital.", "देशलाई राजधानीसँग जोडा मिलाउनुहोस्।",
     [("Australia", "Canberra"), ("Canada", "Ottawa"), ("Brazil", "Brasília"), ("Turkey", "Ankara")], "As listed.", "World atlas"),
    ("A1.2", "Culture", "Match the temple with its location.", "मन्दिरलाई स्थानसँग जोडा मिलाउनुहोस्।",
     [("Pashupatinath", "Kathmandu"), ("Changu Narayan", "Bhaktapur"), ("Muktinath", "Mustang"), ("Janaki Mandir", "Janakpur")], "As listed.", "Department of Archaeology"),
    ("A1.2", "Literature", "Match the literary work with its author.", "कृतिलाई लेखकसँग जोडा मिलाउनुहोस्।",
     [("Muna Madan", "Laxmi Prasad Devkota"), ("Bhanubhakta Ramayan", "Bhanubhakta Acharya"), ("Seto Bagh", "Diamond Shumsher Rana"), ("Shirishko Phool", "Parijat")], "As listed.", "Nepali literature"),
    ("A1.3", "Fundamental rights", "Match the fundamental right with its article.", "मौलिक हकलाई धारासँग जोडा मिलाउनुहोस्।",
     [("Right to equality", "Article 18"), ("Right to information", "Article 27"), ("Right to education", "Article 31"), ("Right to health", "Article 35")], "As listed.", CONST),
    ("A1.3", "Constitutional bodies", "Match the constitutional body with its article.", "संवैधानिक निकायलाई धारासँग जोडा मिलाउनुहोस्।",
     [("CIAA", "Article 238"), ("Auditor General", "Article 240"), ("Public Service Commission", "Article 242"), ("Election Commission", "Article 245")], "As listed.", CONST),
    ("A1.3", "Federalism", "Match the province with its capital.", "प्रदेशलाई राजधानीसँग जोडा मिलाउनुहोस्।",
     [("Koshi", "Biratnagar"), ("Madhesh", "Janakpur"), ("Gandaki", "Pokhara"), ("Karnali", "Birendranagar")], "As listed.", "Provincial government records"),
    ("A1.4", "Energy", "Match the hydropower project with its district.", "जलविद्युत आयोजनालाई जिल्लासँग जोडा मिलाउनुहोस्।",
     [("Upper Tamakoshi", "Dolakha"), ("Kulekhani", "Makwanpur"), ("Kaligandaki A", "Syangja"), ("Middle Marsyangdi", "Lamjung")], "As listed.", "Nepal Electricity Authority"),
    ("A1.4", "Banking", "Match the institution with its year of establishment (BS).", "संस्थालाई स्थापना वर्ष (वि.सं.) सँग जोडा मिलाउनुहोस्।",
     [("Nepal Bank Limited", "1994"), ("Nepal Rastra Bank", "2013"), ("Rastriya Banijya Bank", "2022"), ("Securities Exchange Centre", "2033")], "As listed.", "Nepal Rastra Bank"),
    ("A1.5", "Environment conventions", "Match the environmental agreement with its year of adoption.", "वातावरणीय सम्झौतालाई पारित वर्षसँग जोडा मिलाउनुहोस्।",
     [("Ramsar Convention", "1971"), ("Montreal Protocol", "1987"), ("Kyoto Protocol", "1997"), ("Paris Agreement", "2015")], "As listed.", "UNEP / UNFCCC"),
    ("A1.5", "Protected areas", "Match the national park with its main district.", "राष्ट्रिय निकुञ्जलाई मुख्य जिल्लासँग जोडा मिलाउनुहोस्।",
     [("Sagarmatha", "Solukhumbu"), ("Shuklaphanta", "Kanchanpur"), ("Makalu Barun", "Sankhuwasabha"), ("Bardiya", "Bardiya")], "As listed.", "DNPWC"),
    ("A1.6", "Discoveries", "Match the scientist with the contribution.", "वैज्ञानिकलाई योगदानसँग जोडा मिलाउनुहोस्।",
     [("Isaac Newton", "Laws of motion"), ("Charles Darwin", "Natural selection"), ("Gregor Mendel", "Laws of inheritance"), ("Albert Einstein", "Theory of relativity")], "As listed.", "History of science"),
    ("A1.6", "Health", "Match the disease with the type of organism that causes it.", "रोगलाई त्यसका कारक जीवसँग जोडा मिलाउनुहोस्।",
     [("Tuberculosis", "Bacterium"), ("Influenza", "Virus"), ("Malaria", "Protozoan"), ("Ringworm", "Fungus")], "As listed.", "WHO"),
    ("A1.6", "Physics", "Match the SI unit with the quantity.", "SI एकाइलाई परिमाणसँग जोडा मिलाउनुहोस्।",
     [("Newton", "Force"), ("Joule", "Energy"), ("Watt", "Power"), ("Pascal", "Pressure")], "As listed.", "SI units"),
    ("A1.7", "International organisations", "Match the organisation with its headquarters.", "सङ्गठनलाई मुख्यालयसँग जोडा मिलाउनुहोस्।",
     [("UNESCO", "Paris"), ("FAO", "Rome"), ("UNEP", "Nairobi"), ("IAEA", "Vienna")], "As listed.", "UN system"),
    ("A1.7", "Diplomatic relations", "Match the country with the year Nepal established diplomatic relations with it.", "देशलाई नेपालसँग कूटनीतिक सम्बन्ध स्थापना भएको वर्षसँग जोडा मिलाउनुहोस्।",
     [("United Kingdom", "1816"), ("United States", "1947"), ("China", "1955"), ("Japan", "1956")], "As listed.", "Ministry of Foreign Affairs, Nepal"),
]

ORDER = [
    ("A1.1", "Nepal geography", "Arrange the provinces in descending order of area (largest first).", "प्रदेशहरूलाई क्षेत्रफलको घट्दो क्रममा (ठूलोदेखि) मिलाउनुहोस्।",
     ["Karnali", "Koshi", "Bagmati", "Madhesh"], "Karnali is the largest province and Madhesh the smallest.", "Provincial profiles"),
    ("A1.1", "Nepal geography", "Arrange the peaks in descending order of height.", "हिमालहरूलाई उचाइको घट्दो क्रममा मिलाउनुहोस्।",
     ["Sagarmatha", "Kanchenjunga", "Lhotse", "Makalu"], "8848.86 m > 8586 m > 8516 m > 8485 m.", "Survey Department"),
    ("A1.2", "Nepal history", "Arrange the events in chronological order (earliest first).", "घटनाहरूलाई कालक्रम अनुसार (पहिलेदेखि) मिलाउनुहोस्।",
     ["Kot Massacre", "First Muluki Ain", "Abolition of sati", "End of Rana rule"], "1846 → 1854 → 1920 → 1951 AD.", "History of modern Nepal"),
    ("A1.2", "Nepal history", "Arrange the political events in chronological order (earliest first).", "राजनीतिक घटनाहरूलाई कालक्रम अनुसार मिलाउनुहोस्।",
     ["End of Rana rule", "Royal takeover and start of Panchayat", "National referendum", "First People's Movement"], "2007 → 2017 → 2037 → 2046 BS.", "History of modern Nepal"),
    ("A1.2", "World history", "Arrange the events in chronological order (earliest first).", "घटनाहरूलाई कालक्रम अनुसार मिलाउनुहोस्।",
     ["Magna Carta", "American Declaration of Independence", "French Revolution", "Russian Revolution"], "1215 → 1776 → 1789 → 1917.", "World history"),
    ("A1.3", "Constitutional history", "Arrange Nepal's constitutional documents in chronological order (earliest first).", "नेपालका संवैधानिक दस्तावेजलाई कालक्रम अनुसार मिलाउनुहोस्।",
     ["Government of Nepal Act 2004", "Constitution of the Kingdom of Nepal 2015", "Constitution of the Kingdom of Nepal 2047", "Interim Constitution of Nepal 2063"], "2004 → 2015 → 2047 → 2063 BS.", "Constitutional history of Nepal"),
    ("A1.5", "Environment conventions", "Arrange the global environmental meetings in chronological order.", "विश्वव्यापी वातावरणीय सम्मेलनहरूलाई कालक्रम अनुसार मिलाउनुहोस्।",
     ["Stockholm Conference", "Earth Summit (Rio)", "Kyoto Protocol adopted", "Paris Agreement adopted"], "1972 → 1992 → 1997 → 2015.", "UNEP / UNFCCC"),
    ("A1.6", "Inventions", "Arrange the inventions in chronological order (earliest first).", "आविष्कारहरूलाई कालक्रम अनुसार मिलाउनुहोस्।",
     ["Printing press (Gutenberg)", "Improved steam engine (Watt)", "Telephone (Bell)", "Aeroplane (Wright brothers)"], "c.1440 → 1769 → 1876 → 1903.", "History of science"),
    ("A1.7", "Nepal and the world", "Arrange in chronological order Nepal's membership of these bodies (earliest first).", "नेपालले सदस्यता लिएका सङ्गठनलाई कालक्रम अनुसार मिलाउनुहोस्।",
     ["United Nations", "Non-Aligned Movement", "SAARC", "World Trade Organization"], "1955 → 1961 → 1985 → 2004.", "Ministry of Foreign Affairs, Nepal"),
    ("A1.7", "International organisations", "Arrange the organisations by year of founding (earliest first).", "सङ्गठनहरूलाई स्थापना वर्षको क्रममा मिलाउनुहोस्।",
     ["United Nations", "Non-Aligned Movement", "ASEAN", "SAARC"], "1945 → 1961 → 1967 → 1985.", "UN / NAM / ASEAN / SAARC"),
]

MCQ = [
    ("A1.1", "Nepal geography", "What is the officially recognised height of Sagarmatha (Mount Everest) announced jointly by Nepal and China in 2020?",
     "सन् २०२० मा नेपाल र चीनले संयुक्त रूपमा घोषणा गरेको सगरमाथाको उचाइ कति हो?", "8848.86 m", ["8848 m", "8850.12 m", "8844.43 m"],
     "The joint survey announced 8848.86 m on 8 December 2020.", "Survey Department of Nepal", 1),
    ("A1.1", "Nepal geography", "Which is the smallest district of Nepal by area?", "क्षेत्रफलका आधारमा नेपालको सबैभन्दा सानो जिल्ला कुन हो?",
     "Bhaktapur", ["Lalitpur", "Kathmandu", "Dhanusha"], "Bhaktapur (about 119 km²) is the smallest district.", "District profiles", 1),
    ("A1.1", "Nepal geography", "Which river is known as the 'Sorrow of Bihar'?", "कुन नदीलाई 'बिहारको शोक' भनिन्छ?",
     "Koshi", ["Gandaki", "Karnali", "Bagmati"], "Frequent floods and course changes of the Koshi in Bihar gave it this name.", "Physical geography of Nepal", 1),
    ("A1.1", "Nepal geography", "What is the area of Nepal as stated after the 2077 BS map update?", "वि.सं. २०७७ को नक्सा अद्यावधिकपछि नेपालको क्षेत्रफल कति हो?",
     "147,516 km²", ["147,181 km²", "145,391 km²", "149,516 km²"], "The updated official area including Limpiyadhura–Lipulek–Kalapani is 147,516 km².", "Survey Department of Nepal", 1),
    ("A1.2", "Nepal history", "Who is regarded as the first martyr of Nepal?", "नेपालका प्रथम सहिद कसलाई मानिन्छ?",
     "Lakhan Thapa Magar", ["Shukra Raj Shastri", "Dharma Bhakta Mathema", "Gangalal Shrestha"], "Lakhan Thapa Magar was executed in 1933 BS for revolting against Jung Bahadur's rule.", "History of modern Nepal", 1),
    ("A1.2", "Literature", "Who is known as the 'Adikavi' (first poet) of Nepali literature?", "नेपाली साहित्यका आदिकवि को हुन्?",
     "Bhanubhakta Acharya", ["Laxmi Prasad Devkota", "Lekhnath Paudyal", "Motiram Bhatta"], "Bhanubhakta's Nepali Ramayan earned him the title Adikavi.", "Nepali literature", 1),
    ("A1.2", "Nepal history", "In which year BS were the four great martyrs of Nepal executed?", "नेपालका चार सहिदलाई कुन वर्ष मृत्युदण्ड दिइएको थियो?",
     "1997 BS", ["1990 BS", "2004 BS", "2007 BS"], "Shukra Raj Shastri, Dharma Bhakta Mathema, Gangalal Shrestha and Dashrath Chand were executed in 1997 BS.", "History of modern Nepal", 1),
    ("A1.3", "Constitution", "Which article of the Constitution of Nepal deals with its amendment?", "नेपालको संविधानको कुन धारामा संविधान संशोधनसम्बन्धी व्यवस्था छ?",
     "Article 274", ["Article 268", "Article 296", "Article 308"], "Article 274 deals with amendment of the Constitution.", CONST, 1),
    ("A1.3", "Constitution", "How many constitutions (including interim ones) has Nepal had up to the Constitution of Nepal 2072?", "नेपालको संविधान २०७२ सम्म नेपालमा कति वटा संविधान जारी भए (अन्तरिमसहित)?",
     "Seven", ["Five", "Six", "Eight"], "2004, 2007, 2015, 2019, 2047, 2063 and 2072 BS.", "Constitutional history of Nepal", 1),
    ("A1.3", "Constitutional bodies", "How many constitutional bodies (commissions plus the Auditor General) are provided for in Parts 21–27 of the Constitution of Nepal?",
     "नेपालको संविधानको भाग २१ देखि २७ सम्म कति वटा संवैधानिक निकाय (आयोग र महालेखा परीक्षकसमेत) को व्यवस्था छ?",
     "13", ["7", "10", "15"], "Parts 21–26 provide CIAA, Auditor General, PSC, Election Commission, NHRC and NNRFC (6); Part 27 adds 7 commissions: 13 in all (12 commissions + Auditor General).", CONST, 2),
    ("A1.3", "Fundamental rights", "How many fundamental rights are listed in Part 3 of the Constitution of Nepal?", "नेपालको संविधानको भाग ३ मा कति वटा मौलिक हक छन्?",
     "31", ["27", "30", "35"], "Articles 16 to 46 list 31 fundamental rights.", CONST, 1),
    ("A1.4", "Public finance", "On which date does Nepal's fiscal year begin?", "नेपालको आर्थिक वर्ष कुन दिनबाट सुरु हुन्छ?",
     "1 Shrawan", ["1 Baishakh", "1 Ashadh", "1 Magh"], "Nepal's fiscal year runs from 1 Shrawan to the end of Ashadh.", "Ministry of Finance", 1),
    ("A1.4", "Planning", "Which periodic plan covers fiscal years 2081/82 to 2085/86?", "आर्थिक वर्ष २०८१/८२ देखि २०८५/८६ सम्मको आवधिक योजना कुन हो?",
     "Sixteenth Plan", ["Fifteenth Plan", "Fourteenth Plan", "Seventeenth Plan"], "The Sixteenth Plan runs from 2081/82 to 2085/86.", "National Planning Commission", 1),
    ("A1.4", "Demography", "What literacy rate (age 5+) did the National Census 2078 report?", "राष्ट्रिय जनगणना २०७८ अनुसार ५ वर्षमाथिको साक्षरता दर कति छ?",
     "76.2%", ["65.9%", "71.4%", "82.5%"], "Census 2078 reported 76.2% literacy (65.9% was Census 2068).", "National Statistics Office", 1),
    ("A1.5", "Protected areas", "How many Ramsar sites (wetlands of international importance) does Nepal have?", "नेपालमा कति वटा रामसार क्षेत्र छन्?",
     "10", ["6", "9", "12"], "Nepal has 10 Ramsar sites; Koshi Tappu (1987) was the first.", "Ramsar Convention", 1),
    ("A1.5", "Climate change", "By which year has Nepal committed to achieving net-zero greenhouse gas emissions?", "नेपालले कुन वर्षसम्म खुद शून्य हरितगृह ग्यास उत्सर्जन गर्ने प्रतिबद्धता जनाएको छ?",
     "2045", ["2030", "2050", "2070"], "Nepal's Long-term Strategy for Net-zero Emissions targets 2045.", "Ministry of Forests and Environment", 1),
    ("A1.5", "Protected areas", "Which is the only hunting reserve of Nepal?", "नेपालको एक मात्र शिकार आरक्ष कुन हो?",
     "Dhorpatan Hunting Reserve", ["Koshi Tappu", "Khaptad", "Blackbuck Conservation Area"], "Dhorpatan (Baglung, Rukum East, Myagdi) is the only hunting reserve.", "DNPWC", 1),
    ("A1.6", "Science and technology", "What is the name of Nepal's first satellite, launched in 2019?", "सन् २०१९ मा प्रक्षेपित नेपालको पहिलो भू-उपग्रहको नाम के हो?",
     "NepaliSat-1", ["SagarmathaSat-1", "Danfe-1", "NepSat-A"], "NepaliSat-1 was built under the BIRDS-3 project and launched in 2019.", "NAST", 1),
    ("A1.7", "United Nations", "How many member states does the United Nations have?", "संयुक्त राष्ट्रसङ्घमा कति वटा सदस्य राष्ट्र छन्?",
     "193", ["191", "195", "197"], "South Sudan (2011) became the 193rd member.", "United Nations", 1),
    ("A1.7", "BIMSTEC", "How many member countries does BIMSTEC have?", "बिमस्टेकमा कति वटा सदस्य राष्ट्र छन्?",
     "Seven", ["Five", "Eight", "Nine"], "Bangladesh, Bhutan, India, Myanmar, Nepal, Sri Lanka and Thailand.", "BIMSTEC Secretariat", 1),
    ("A1.7", "UN peacekeeping", "In which year did Nepal first take part in a UN peacekeeping mission?", "नेपालले पहिलो पटक कुन वर्ष संयुक्त राष्ट्रसङ्घीय शान्ति मिसनमा सहभागिता जनायो?",
     "1958", ["1955", "1974", "1988"], "Nepal's first deployment was to UNOGIL in Lebanon in 1958.", "Nepali Army", 1),
]

AR_FMT_NOTE = "Assertion (A) and Reason (R)"


def compile_items():
    rng = random.Random("parta-batch1")
    out, n = [], 0

    def nid():
        nonlocal n
        n += 1
        return f"A-B1-{n:03d}"

    for unit, topic, s1, s1n, t1, s2, s2n, t2, expl, src in ST:
        idx = {(True, True): 0, (True, False): 1, (False, True): 2, (False, False): 3}[(t1, t2)]
        others = [i for i in range(4) if i != idx]
        out.append(make_q(nid(), unit,
                          f"Consider the following statements:\n1. {s1}\n2. {s2}\nWhich of the statements given above is/are correct?",
                          ST_EN[idx], [ST_EN[i] for i in others], expl, rng=rng,
                          question_np=f"तलका कथनहरू विचार गर्नुहोस्:\n१. {s1n}\n२. {s2n}\nमाथिका मध्ये कुन कथन सही छ/छन्?",
                          correct_np=ST_NP[idx], distractors_np=[ST_NP[i] for i in others],
                          level=2, fmt="statements", topic=topic, source=src, status="reviewed"))
    for unit, topic, a, an, r, rn, code, expl, src in AR:
        others = [i for i in range(4) if i != code]
        out.append(make_q(nid(), unit, f"Assertion (A): {a}\nReason (R): {r}\nChoose the correct option.",
                          AR_EN[code], [AR_EN[i] for i in others], expl, rng=rng,
                          question_np=f"भनाइ (A): {an}\nकारण (R): {rn}\nसही विकल्प छान्नुहोस्।",
                          correct_np=AR_NP[code], distractors_np=[AR_NP[i] for i in others],
                          level=2, fmt="assertion", topic=topic, source=src, status="reviewed"))
    for unit, topic, title, title_np, pairs, expl, src in MATCH:
        right = [p[1] for p in pairs]
        perm = list(range(4))
        while perm == list(range(4)):
            rng.shuffle(perm)
        shown_right = [right[i] for i in perm]  # position k shows right[perm[k]]
        correct = [perm.index(i) + 1 for i in range(4)]  # left i matches shown number
        code = lambda c: ", ".join(f"{'abcd'[i]}-{c[i]}" for i in range(4))
        wrong = set()
        for p in itertools.permutations(range(1, 5)):
            if list(p) != correct:
                wrong.add(code(list(p)))
        wrong = rng.sample(sorted(wrong), 3)
        table = {"kind": "match", "head": ["Group I", "Group II"],
                 "rows": [[f"{'abcd'[i]}) {pairs[i][0]}", f"{i + 1}. {shown_right[i]}"] for i in range(4)]}
        out.append(make_q(nid(), unit, f"{title} Choose the correct code.", code(correct), wrong, f"{expl} Correct code: {code(correct)}.", rng=rng,
                          question_np=f"{title_np} सही सङ्केत छान्नुहोस्।", level=2, fmt="match", topic=topic, source=src, status="reviewed", table=table))
    for unit, topic, ask, ask_np, items, expl, src in ORDER:
        shuffled = items[:]
        while shuffled == items:
            rng.shuffle(shuffled)
        correct = [shuffled.index(x) + 1 for x in items]
        seq = lambda s: " → ".join(map(str, s))
        wrong = set()
        while len(wrong) < 3:
            p = correct[:]
            rng.shuffle(p)
            if p != correct:
                wrong.add(seq(p))
        body = "\n".join(f"{i + 1}. {x}" for i, x in enumerate(shuffled))
        out.append(make_q(nid(), unit, f"{ask}\n{body}", seq(correct), sorted(wrong), f"{expl}", rng=rng,
                          question_np=f"{ask_np}\n{body}", level=2, fmt="order", topic=topic, source=src, status="reviewed"))
    for unit, topic, q, qn, c, d, expl, src, level in MCQ:
        out.append(make_q(nid(), unit, q, c, d, expl, rng=rng, question_np=qn, level=level, fmt="mcq", topic=topic, source=src, status="reviewed"))
    return out


if __name__ == "__main__":
    items = compile_items()
    dump_json(CONTENT / "authored" / "A-batch-001.json", {"batch": "Part A batch 1", "questions": items})
    print(len(items), "items")
