"""Part A, batch 2 – English only. Level I MCQs plus Level II (statements, assertion-reason, match, order).

Compile:  python authoring/parta_batch2.py   ->  content/authored/A-batch-002.json
"""
import itertools
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from qlib import CONTENT, dump_json, make_q  # noqa: E402

ST_EN = ["Both 1 and 2 are correct", "Only 1 is correct", "Only 2 is correct", "Neither 1 nor 2 is correct"]
AR_EN = ["Both A and R are true, and R is the correct explanation of A", "Both A and R are true, but R is not the correct explanation of A",
         "A is true, but R is false", "A is false, but R is true"]
C = "Constitution of Nepal (2072)"
CEN = "National Census 2078 (National Statistics Office)"

# (unit, topic, question, correct, [distractors], explanation, source)
MCQ = [
    # ---------------- A1.1 Geography
    ("A1.1", "Nepal geography", "Which is the lowest point of Nepal?", "Kechana Kalan, Jhapa", ["Kanchanpur plains", "Birgunj, Parsa", "Bhairahawa, Rupandehi"], "Kechana Kalan in Jhapa (about 59 m) is the lowest point.", "Survey Department"),
    ("A1.1", "Nepal geography", "How many districts are there in Nepal?", "77", ["75", "76", "78"], "Nepal has 77 districts under the federal structure.", C),
    ("A1.1", "Nepal geography", "Which river forms the western border of Nepal with India?", "Mahakali", ["Mechi", "Karnali", "Rapti"], "The Mahakali forms the western border; the Mechi forms the eastern border.", "Physical geography of Nepal"),
    ("A1.1", "Nepal geography", "Which river forms the eastern border of Nepal with India?", "Mechi", ["Mahakali", "Kankai", "Tamor"], "The Mechi forms the eastern border.", "Physical geography of Nepal"),
    ("A1.1", "Nepal geography", "Rasuwagadhi is a border point between Nepal and which country?", "China", ["India", "Bhutan", "Bangladesh"], "Rasuwagadhi (Rasuwa) connects Nepal with the Tibet Autonomous Region of China.", "Department of Customs"),
    ("A1.1", "Nepal geography", "Kodari (Tatopani) border point lies in which district?", "Sindhupalchok", ["Rasuwa", "Dolakha", "Mustang"], "Kodari–Tatopani is in Sindhupalchok.", "Department of Customs"),
    ("A1.1", "Social geography", "According to Census 2078, which is the most populous district of Nepal?", "Kathmandu", ["Morang", "Jhapa", "Rupandehi"], "Kathmandu district had the largest population (about 20.4 lakh).", CEN),
    ("A1.1", "Social geography", "According to Census 2078, which is the least populous district of Nepal?", "Manang", ["Mustang", "Dolpa", "Humla"], "Manang had the smallest population (about 5,600).", CEN),
    ("A1.1", "Nepal geography", "Which lake in Manang is regarded as one of the highest lakes in the world?", "Tilicho", ["Gosaikunda", "Rara", "Begnas"], "Tilicho lies at about 4,919 m.", "Physical geography of Nepal"),
    ("A1.1", "Nepal geography", "Gosaikunda lake is located in which district?", "Rasuwa", ["Nuwakot", "Sindhupalchok", "Dhading"], "Gosaikunda lies in Langtang National Park, Rasuwa.", "Physical geography of Nepal"),
    ("A1.1", "Nepal geography", "Which highway is the longest in Nepal?", "Mahendra (East–West) Highway", ["Prithvi Highway", "Tribhuvan Rajpath", "Araniko Highway"], "The East–West Highway runs about 1,000 km from Mechi to Mahakali.", "Department of Roads"),
    ("A1.1", "Nepal geography", "The Araniko Highway connects Kathmandu with which border point?", "Kodari", ["Birgunj", "Rasuwagadhi", "Bhairahawa"], "The Araniko Highway runs from Kathmandu to Kodari on the China border.", "Department of Roads"),
    ("A1.1", "Nepal geography", "The Prithvi Highway connects Kathmandu with which city?", "Pokhara", ["Hetauda", "Butwal", "Birgunj"], "The Prithvi Highway links Kathmandu and Pokhara.", "Department of Roads"),
    ("A1.1", "World geography", "Which is the longest river in the world?", "Nile", ["Amazon", "Yangtze", "Mississippi"], "The Nile is conventionally regarded as the longest river.", "World atlas"),
    ("A1.1", "World geography", "Which river carries the largest volume of water in the world?", "Amazon", ["Nile", "Ganga", "Congo"], "The Amazon has by far the largest discharge.", "World atlas"),
    ("A1.1", "World geography", "Which is the deepest lake in the world?", "Lake Baikal", ["Lake Superior", "Lake Victoria", "Caspian Sea"], "Lake Baikal in Russia is over 1,600 m deep.", "World atlas"),
    ("A1.1", "World geography", "Which is the largest freshwater lake in the world by surface area?", "Lake Superior", ["Lake Baikal", "Lake Victoria", "Lake Tanganyika"], "Lake Superior has the largest surface area among freshwater lakes.", "World atlas"),
    ("A1.1", "World geography", "Angel Falls, the highest waterfall in the world, is located in:", "Venezuela", ["Brazil", "Canada", "Zimbabwe"], "Angel Falls is in Venezuela.", "World atlas"),
    ("A1.1", "World geography", "Which is the driest non-polar desert in the world?", "Atacama", ["Sahara", "Thar", "Gobi"], "The Atacama in Chile is the driest non-polar desert.", "World atlas"),
    ("A1.1", "World geography", "Which strait separates Asia from North America?", "Bering Strait", ["Strait of Gibraltar", "Strait of Malacca", "Palk Strait"], "The Bering Strait lies between Russia and Alaska (USA).", "World atlas"),
    ("A1.1", "World geography", "The Strait of Gibraltar connects the Atlantic Ocean with:", "the Mediterranean Sea", ["the Red Sea", "the Black Sea", "the Arabian Sea"], "Gibraltar links the Atlantic and the Mediterranean.", "World atlas"),
    ("A1.1", "World geography", "The Suez Canal connects the Mediterranean Sea with:", "the Red Sea", ["the Black Sea", "the Caspian Sea", "the Arabian Sea"], "The Suez Canal in Egypt links the Mediterranean and the Red Sea.", "World atlas"),
    ("A1.1", "World geography", "The 'Ring of Fire' is associated with which ocean?", "Pacific Ocean", ["Atlantic Ocean", "Indian Ocean", "Arctic Ocean"], "Most of the world's volcanoes and earthquakes occur around the Pacific.", "Physical geography"),
    ("A1.1", "World geography", "The International Date Line roughly follows which longitude?", "180°", ["0°", "90° E", "90° W"], "It roughly follows the 180° meridian.", "Physical geography"),
    ("A1.1", "World geography", "Which is the highest mountain in Africa?", "Kilimanjaro", ["Mount Kenya", "Atlas", "Ruwenzori"], "Kilimanjaro (Tanzania) is Africa's highest peak.", "World atlas"),
    ("A1.1", "Physical geography", "Which is the outermost solid layer of the Earth?", "Crust", ["Mantle", "Outer core", "Inner core"], "The crust is the thin outer layer.", "Physical geography"),
    ("A1.1", "Physical geography", "Nepal's frequent earthquakes are mainly due to the collision of which plates?", "Indian and Eurasian plates", ["Pacific and Eurasian plates", "African and Indian plates", "Arabian and Eurasian plates"], "The Indian plate pushes under the Eurasian plate along the Himalaya.", "Physical geography"),
    # ---------------- A1.2 History, culture
    ("A1.2", "Culture", "The Nyatapola temple is located in:", "Bhaktapur", ["Patan", "Kathmandu", "Kirtipur"], "Nyatapola stands in Taumadhi Square, Bhaktapur.", "Department of Archaeology"),
    ("A1.2", "Culture", "Who built the Nyatapola temple?", "Bhupatindra Malla", ["Pratap Malla", "Siddhi Narasimha Malla", "Jayasthiti Malla"], "It was built by Bhupatindra Malla in 1702 AD.", "Department of Archaeology"),
    ("A1.2", "Culture", "Who built the Krishna Mandir of Patan?", "Siddhi Narasimha Malla", ["Bhupatindra Malla", "Pratap Malla", "Yaksha Malla"], "It was built in 1637 AD by Siddhi Narasimha Malla.", "Department of Archaeology"),
    ("A1.2", "Culture", "Who built the Rani Pokhari in Kathmandu?", "Pratap Malla", ["Bhupatindra Malla", "Jayasthiti Malla", "Ranajit Malla"], "Pratap Malla built it in memory of his son.", "Department of Archaeology"),
    ("A1.2", "Nepal history", "Which Lichhavi ruler built the Kailashkut Bhawan?", "Amshuverma", ["Manadeva", "Shivadeva", "Narendradeva"], "Amshuverma's palace Kailashkut Bhawan is described in Chinese accounts.", "History of ancient Nepal"),
    ("A1.2", "Nepal history", "Which Malla king is known for dividing society on the basis of occupation (caste-based reforms)?", "Jayasthiti Malla", ["Yaksha Malla", "Pratap Malla", "Ari Malla"], "Jayasthiti Malla is credited with social codification.", "History of medieval Nepal"),
    ("A1.2", "Nepal history", "After which Malla king's death was the Kathmandu Valley divided among his sons?", "Yaksha Malla", ["Jayasthiti Malla", "Pratap Malla", "Bhupatindra Malla"], "Yaksha Malla's kingdom was divided among his heirs.", "History of medieval Nepal"),
    ("A1.2", "Nepal history", "Who led Nepal's defence at the Battle of Nalapani?", "Balbhadra Kunwar", ["Amar Singh Thapa", "Bhimsen Thapa", "Bhakti Thapa"], "Balbhadra Kunwar defended Nalapani fort in 1814.", "History of modern Nepal"),
    ("A1.2", "Nepal history", "Who was the last Rana Prime Minister of Nepal?", "Mohan Shumsher", ["Padma Shumsher", "Juddha Shumsher", "Chandra Shumsher"], "Mohan Shumsher was PM when Rana rule ended in 2007 BS.", "History of modern Nepal"),
    ("A1.2", "Nepal history", "On which day is Democracy Day (Prajatantra Diwas) observed?", "7 Falgun", ["3 Asoj", "15 Jestha", "1 Baishakh"], "7 Falgun 2007 BS marks the end of Rana rule.", "History of modern Nepal"),
    ("A1.2", "Nepal history", "In which year BS was the first general election held in Nepal?", "2015 BS", ["2007 BS", "2017 BS", "2048 BS"], "The first general election was held in 2015 BS.", "History of modern Nepal"),
    ("A1.2", "Nepal history", "Who was the first elected Prime Minister of Nepal?", "B.P. Koirala", ["Matrika Prasad Koirala", "Tanka Prasad Acharya", "Krishna Prasad Bhattarai"], "B.P. Koirala became PM after the 2015 BS election.", "History of modern Nepal"),
    ("A1.2", "Nepal history", "On which date was Nepal declared a federal democratic republic?", "15 Jestha 2065 BS", ["7 Falgun 2007 BS", "3 Asoj 2072 BS", "11 Baishakh 2063 BS"], "The first Constituent Assembly declared the republic on 15 Jestha 2065.", "History of modern Nepal"),
    ("A1.2", "Nepal history", "Who was the first President of Nepal?", "Dr. Ram Baran Yadav", ["Bidya Devi Bhandari", "Ram Chandra Poudel", "Parmananda Jha"], "Ram Baran Yadav was elected first President in 2065 BS.", "History of modern Nepal"),
    ("A1.2", "Nepal history", "Who was the first Vice-President of Nepal?", "Parmananda Jha", ["Nanda Bahadur Pun", "Ram Sahaya Yadav", "Ram Baran Yadav"], "Parmananda Jha was the first Vice-President.", "History of modern Nepal"),
    ("A1.2", "Nepal history", "In which year BS was the Comprehensive Peace Accord signed?", "2063 BS", ["2062 BS", "2065 BS", "2072 BS"], "It was signed on 5 Mangsir 2063 BS.", "History of modern Nepal"),
    ("A1.2", "Nepal history", "How many members were there in the first Constituent Assembly?", "601", ["275", "334", "575"], "The Constituent Assembly had 601 members.", "History of modern Nepal"),
    ("A1.2", "Nepal history", "On which date is Constitution Day of Nepal observed?", "3 Asoj", ["15 Jestha", "7 Falgun", "1 Magh"], "The Constitution was promulgated on 3 Asoj 2072 BS.", C),
    ("A1.2", "Literature", "Who is known as 'Mahakavi' in Nepali literature?", "Laxmi Prasad Devkota", ["Bhanubhakta Acharya", "Lekhnath Paudyal", "Siddhicharan Shrestha"], "Devkota is honoured as Mahakavi.", "Nepali literature"),
    ("A1.2", "Literature", "Who is known as 'Kavi Shiromani'?", "Lekhnath Paudyal", ["Laxmi Prasad Devkota", "Bhanubhakta Acharya", "Balkrishna Sama"], "Lekhnath Paudyal received the title Kavi Shiromani.", "Nepali literature"),
    ("A1.2", "Culture", "Who wrote the lyrics of Nepal's national anthem 'Sayaun Thunga Phulka'?", "Byakul Maila", ["Ambar Gurung", "Madhav Prasad Ghimire", "Bhupi Sherchan"], "Byakul Maila (Pradeep Kumar Rai) wrote it; Ambar Gurung composed the music.", "National anthem of Nepal"),
    ("A1.2", "Culture", "Who composed the music of Nepal's national anthem?", "Ambar Gurung", ["Byakul Maila", "Narayan Gopal", "Nati Kaji"], "Ambar Gurung composed the music.", "National anthem of Nepal"),
    ("A1.2", "Culture", "Chhath is a festival dedicated mainly to:", "the Sun god", ["Lord Shiva", "Goddess Laxmi", "Lord Krishna"], "Devotees worship the Sun (Surya) and Chhathi Maiya.", "Culture of Nepal"),
    ("A1.2", "Culture", "Maghi is the main festival of which community?", "Tharu", ["Sherpa", "Newar", "Limbu"], "Maghi (Magh 1) is the main Tharu festival.", "Culture of Nepal"),
    ("A1.2", "Culture", "Udhauli and Ubhauli are festivals of which community?", "Kirat", ["Tharu", "Newar", "Magar"], "They are major Kirat festivals.", "Culture of Nepal"),
    ("A1.2", "Culture", "Bisket Jatra is celebrated in:", "Bhaktapur", ["Lalitpur", "Kirtipur", "Kathmandu"], "Bisket Jatra marks the New Year in Bhaktapur.", "Culture of Nepal"),
    ("A1.2", "Social system", "According to Census 2078, how many caste/ethnic groups are there in Nepal?", "142", ["125", "123", "152"], "Census 2078 recorded 142 caste/ethnic groups.", CEN),
    ("A1.2", "Social system", "According to Census 2078, how many languages are spoken as mother tongues in Nepal?", "124", ["123", "142", "131"], "Census 2078 recorded 124 languages.", CEN),
    ("A1.2", "Social system", "According to Census 2078, which is the second most spoken mother tongue in Nepal?", "Maithili", ["Bhojpuri", "Tharu", "Tamang"], "Nepali is first and Maithili second.", CEN),
    ("A1.2", "Social system", "According to Census 2078, which is the largest caste/ethnic group in Nepal?", "Chhetri", ["Brahmin (Hill)", "Magar", "Tharu"], "Chhetri make up about 16.5% of the population.", CEN),
    ("A1.2", "Social system", "According to Census 2078, which is the second largest religion in Nepal by followers?", "Buddhism", ["Islam", "Kirat", "Christianity"], "Hinduism is followed by about 81%, Buddhism by about 8%.", CEN),
    ("A1.2", "World history", "In which year did the Second World War begin?", "1939", ["1914", "1941", "1945"], "It began with Germany's invasion of Poland in 1939.", "World history"),
    ("A1.2", "World history", "In which year was the League of Nations established?", "1920", ["1919", "1945", "1914"], "It was set up in 1920 after the First World War.", "World history"),
    ("A1.2", "World history", "The American Civil War was fought between:", "1861 and 1865", ["1775 and 1783", "1914 and 1918", "1812 and 1815"], "The Civil War lasted from 1861 to 1865.", "World history"),
    ("A1.2", "World history", "In which country did the Renaissance begin?", "Italy", ["France", "England", "Germany"], "The Renaissance began in Italy in the 14th century.", "World history"),
    ("A1.2", "World history", "Who founded the Mauryan Empire?", "Chandragupta Maurya", ["Ashoka", "Bindusara", "Samudragupta"], "Chandragupta Maurya founded it around 321 BC.", "World history"),
    ("A1.2", "World history", "Which emperor erected a pillar at Lumbini marking the Buddha's birthplace?", "Ashoka", ["Chandragupta Maurya", "Kanishka", "Harsha"], "The Ashoka pillar at Lumbini dates to about 249 BC.", "UNESCO World Heritage List"),
    ("A1.2", "World history", "On which city was the first atomic bomb used in war?", "Hiroshima", ["Nagasaki", "Tokyo", "Osaka"], "Hiroshima was bombed on 6 August 1945.", "World history"),
    ("A1.2", "World history", "In which year did the People's Republic of China come into being?", "1949", ["1947", "1911", "1955"], "It was proclaimed on 1 October 1949.", "World history"),
    # ---------------- A1.3 Polity and governance
    ("A1.3", "Constitution", "Which article of the Constitution of Nepal deals with the official language?", "Article 7", ["Article 6", "Article 9", "Article 32"], "Article 7 makes Nepali in Devanagari the official language.", C),
    ("A1.3", "Constitution", "Which article of the Constitution of Nepal deals with national symbols?", "Article 9", ["Article 8", "Article 7", "Article 10"], "Article 9 lists the national anthem, coat of arms, flower, colour, bird and animal.", C),
    ("A1.3", "Constitution", "Which part of the Constitution of Nepal deals with citizenship?", "Part 2", ["Part 1", "Part 3", "Part 4"], "Part 2 (Articles 10–15) deals with citizenship.", C),
    ("A1.3", "Fundamental rights", "Which article guarantees the right to live with dignity?", "Article 16", ["Article 17", "Article 18", "Article 24"], "Article 16 also prohibits the death penalty.", C),
    ("A1.3", "Fundamental rights", "Which article guarantees the right against untouchability and discrimination?", "Article 24", ["Article 18", "Article 29", "Article 40"], "Article 24 deals with untouchability and discrimination.", C),
    ("A1.3", "Fundamental rights", "Which article guarantees the right to property?", "Article 25", ["Article 26", "Article 33", "Article 37"], "Article 25 deals with property.", C),
    ("A1.3", "Fundamental rights", "Which article guarantees the right to freedom of religion?", "Article 26", ["Article 25", "Article 32", "Article 4"], "Article 26 deals with religious freedom.", C),
    ("A1.3", "Fundamental rights", "Which article guarantees the right to a clean environment?", "Article 30", ["Article 35", "Article 36", "Article 51"], "Article 30 deals with a clean and healthy environment.", C),
    ("A1.3", "Fundamental rights", "Which article guarantees the right to food?", "Article 36", ["Article 35", "Article 37", "Article 43"], "Article 36 deals with food and food sovereignty.", C),
    ("A1.3", "Fundamental rights", "Which article guarantees the rights of women?", "Article 38", ["Article 39", "Article 40", "Article 42"], "Article 38 deals with the rights of women.", C),
    ("A1.3", "Fundamental rights", "Which article guarantees the rights of the child?", "Article 39", ["Article 38", "Article 41", "Article 31"], "Article 39 deals with the rights of children.", C),
    ("A1.3", "Fundamental rights", "Which article guarantees the rights of Dalits?", "Article 40", ["Article 24", "Article 42", "Article 18"], "Article 40 deals with the rights of Dalits.", C),
    ("A1.3", "Fundamental rights", "Which article guarantees the right to social security?", "Article 43", ["Article 41", "Article 33", "Article 36"], "Article 43 deals with social security.", C),
    ("A1.3", "Fundamental rights", "Which article guarantees the rights of consumers?", "Article 44", ["Article 45", "Article 36", "Article 27"], "Article 44 deals with consumer rights.", C),
    ("A1.3", "Fundamental rights", "Which article provides the right against exile?", "Article 45", ["Article 44", "Article 23", "Article 46"], "Article 45 prohibits exiling citizens.", C),
    ("A1.3", "Constitution", "Which article lists the duties of citizens?", "Article 48", ["Article 47", "Article 50", "Article 46"], "Article 48 lists citizens' duties.", C),
    ("A1.3", "Constitution", "Which article deals with the directive principles of the State?", "Article 50", ["Article 51", "Article 52", "Article 48"], "Article 50 sets out the directive principles; Article 51 the policies.", C),
    ("A1.3", "Executive", "What is the minimum age to be eligible for election as President of Nepal?", "45 years", ["35 years", "40 years", "50 years"], "Article 64 requires at least 45 years of age.", C),
    ("A1.3", "Executive", "How many terms can a person serve as President of Nepal?", "Two", ["One", "Three", "No limit"], "A person may be elected President for at most two terms.", C),
    ("A1.3", "Executive", "What is the maximum number of ministers, including the Prime Minister, in the federal Council of Ministers?", "25", ["21", "30", "35"], "Article 76(9) limits the Council of Ministers to 25 including the PM.", C),
    ("A1.3", "Federal Parliament", "How many members are there in the Federal Parliament of Nepal in total?", "334", ["275", "301", "601"], "275 in the House of Representatives + 59 in the National Assembly.", C),
    ("A1.3", "Federal Parliament", "What is the minimum age for membership of the National Assembly?", "35 years", ["25 years", "30 years", "45 years"], "National Assembly members must be at least 35.", C),
    ("A1.3", "Federal Parliament", "How many members of the National Assembly are elected from each province?", "8", ["7", "9", "3"], "8 per province × 7 = 56, plus 3 nominated.", C),
    ("A1.3", "Federal Parliament", "On which date is the annual budget presented in the Federal Parliament?", "15 Jestha", ["1 Shrawan", "1 Baishakh", "3 Asoj"], "The Constitution requires the budget to be presented on 15 Jestha.", C),
    ("A1.3", "Province", "Who appoints the Chief (Head) of a Province?", "The President", ["The Prime Minister", "The Chief Minister", "The Provincial Assembly"], "The Province Chief is appointed by the President.", C),
    ("A1.3", "Province", "Who appoints the Chief Minister of a Province?", "The Province Chief", ["The President", "The Prime Minister", "The Speaker"], "The Province Chief appoints the Chief Minister.", C),
    ("A1.3", "Judiciary", "How many High Courts are there in Nepal?", "7", ["5", "14", "77"], "There is one High Court in each province.", C),
    ("A1.3", "Judiciary", "Who chairs the Judicial Council?", "The Chief Justice", ["The Minister for Law", "The President", "The Prime Minister"], "The Judicial Council is chaired by the Chief Justice.", C),
    ("A1.3", "Judiciary", "What is the retirement age of Supreme Court judges?", "65 years", ["60 years", "63 years", "70 years"], "Supreme Court judges retire at 65.", C),
    ("A1.3", "Constitutional bodies", "Who chairs the Constitutional Council?", "The Prime Minister", ["The President", "The Chief Justice", "The Speaker"], "The PM chairs the Constitutional Council.", C),
    ("A1.3", "Constitutional bodies", "Who chairs the National Security Council?", "The Prime Minister", ["The President", "The Defence Minister", "The Chief of Army Staff"], "The National Security Council is chaired by the PM.", C),
    ("A1.3", "Constitutional bodies", "On whose recommendation does the President appoint the Attorney General?", "The Prime Minister", ["The Chief Justice", "The Constitutional Council", "The Speaker"], "The Attorney General is appointed on the PM's recommendation.", C),
    ("A1.3", "Constitutional bodies", "What is the term of office of the Auditor General?", "6 years", ["4 years", "5 years", "7 years"], "The Auditor General serves six years.", C),
    ("A1.3", "Constitutional bodies", "What is the term of office of the Chief Commissioner of the CIAA?", "6 years", ["4 years", "5 years", "Until 65 years of age only"], "CIAA officials serve six years.", C),
    ("A1.3", "Constitution", "Which article provides for a state of emergency?", "Article 273", ["Article 274", "Article 266", "Article 284"], "Article 273 deals with emergency power.", C),
    ("A1.3", "Federalism", "How many wards are there in Nepal's local levels?", "6,743", ["753", "3,915", "7,743"], "The 753 local levels have 6,743 wards.", "Ministry of Federal Affairs and General Administration"),
    ("A1.3", "Federalism", "How many members does a ward committee have?", "5", ["3", "7", "9"], "Ward chair plus four ward members.", "Local Government Operation Act 2074"),
    ("A1.3", "Federalism", "How many sub-metropolitan cities are there in Nepal?", "11", ["6", "13", "276"], "6 metropolitan, 11 sub-metropolitan, 276 municipalities and 460 rural municipalities.", "Ministry of Federal Affairs and General Administration"),
    ("A1.3", "Federalism", "How many municipalities (excluding metropolitan and sub-metropolitan cities) are there in Nepal?", "276", ["293", "460", "246"], "There are 276 municipalities.", "Ministry of Federal Affairs and General Administration"),
    ("A1.3", "Public administration", "Who is regarded as the father of scientific management?", "F.W. Taylor", ["Henri Fayol", "Max Weber", "Elton Mayo"], "Taylor introduced scientific management.", "Public administration theory"),
    ("A1.3", "Public administration", "Who gave the 14 principles of management?", "Henri Fayol", ["F.W. Taylor", "Luther Gulick", "Peter Drucker"], "Fayol gave 14 principles of management.", "Public administration theory"),
    ("A1.3", "Public administration", "The acronym POSDCORB was coined by:", "Luther Gulick", ["Henri Fayol", "Woodrow Wilson", "Herbert Simon"], "Gulick (with Urwick) coined POSDCORB.", "Public administration theory"),
    ("A1.3", "Public administration", "The 'hierarchy of needs' theory was given by:", "Abraham Maslow", ["Douglas McGregor", "Frederick Herzberg", "Elton Mayo"], "Maslow proposed the hierarchy of needs.", "Public administration theory"),
    ("A1.3", "Public administration", "'Theory X and Theory Y' was proposed by:", "Douglas McGregor", ["Abraham Maslow", "Frederick Herzberg", "Chester Barnard"], "McGregor proposed Theory X and Y.", "Public administration theory"),
    ("A1.3", "Public administration", "The two-factor (motivation–hygiene) theory was given by:", "Frederick Herzberg", ["Abraham Maslow", "Victor Vroom", "Douglas McGregor"], "Herzberg proposed the two-factor theory.", "Public administration theory"),
    ("A1.3", "Political theory", "Who is known as the father of political science?", "Aristotle", ["Plato", "Machiavelli", "Socrates"], "Aristotle is called the father of political science.", "Political theory"),
    ("A1.3", "Political theory", "Who wrote 'The Social Contract'?", "Jean-Jacques Rousseau", ["John Locke", "Thomas Hobbes", "Montesquieu"], "Rousseau wrote The Social Contract (1762).", "Political theory"),
    ("A1.3", "Political theory", "Who wrote 'Leviathan'?", "Thomas Hobbes", ["John Locke", "Rousseau", "Machiavelli"], "Hobbes wrote Leviathan (1651).", "Political theory"),
    ("A1.3", "Political theory", "Who wrote the 'Arthashastra'?", "Kautilya", ["Manu", "Valmiki", "Kalidas"], "Kautilya (Chanakya) wrote the Arthashastra.", "Political theory"),
    ("A1.3", "Governance", "In which year BS was the Right to Information Act of Nepal enacted?", "2064 BS", ["2054 BS", "2072 BS", "2049 BS"], "The Right to Information Act was enacted in 2064 BS.", "Nepal Law Commission"),
    ("A1.3", "Governance", "Which act governs the civil service of Nepal?", "Civil Service Act 2049", ["Good Governance Act 2064", "Local Government Operation Act 2074", "Public Procurement Act 2063"], "The Civil Service Act 2049 governs the civil service.", "Nepal Law Commission"),
    # ---------------- A1.4 Economy
    ("A1.4", "Statistics", "What is the new name of the Central Bureau of Statistics of Nepal?", "National Statistics Office", ["National Data Centre", "Statistics Authority of Nepal", "National Planning Office"], "It was renamed the National Statistics Office under the Statistics Act 2079.", "National Statistics Office"),
    ("A1.4", "Public finance", "Which department collects income tax and VAT in Nepal?", "Inland Revenue Department", ["Department of Customs", "Nepal Rastra Bank", "Financial Comptroller General Office"], "The Inland Revenue Department administers income tax and VAT.", "Ministry of Finance"),
    ("A1.4", "Public finance", "In what ratio is VAT revenue shared among the federal, provincial and local governments?", "70 : 15 : 15", ["60 : 20 : 20", "50 : 25 : 25", "80 : 10 : 10"], "The Intergovernmental Fiscal Arrangement Act 2074 sets 70:15:15.", "Intergovernmental Fiscal Arrangement Act 2074"),
    ("A1.4", "Public finance", "Which body recommends the distribution of revenue among the three levels of government?", "National Natural Resources and Fiscal Commission", ["National Planning Commission", "Ministry of Finance", "Nepal Rastra Bank"], "The NNRFC makes these recommendations.", C),
    ("A1.4", "Planning", "Who chairs the National Planning Commission?", "The Prime Minister", ["The Finance Minister", "The Governor of NRB", "The Chief Secretary"], "The PM is ex-officio chair of the NPC.", "National Planning Commission"),
    ("A1.4", "Planning", "Which periodic plan had poverty reduction as its sole objective?", "Tenth Plan", ["Ninth Plan", "Eighth Plan", "Twelfth Plan"], "The Tenth Plan (2059–2064) served as Nepal's PRSP.", "National Planning Commission"),
    ("A1.4", "Infrastructure", "Which was the first hydropower plant of Nepal?", "Pharping", ["Sundarijal", "Trishuli", "Panauti"], "Pharping (500 kW) began in 1968 BS (1911 AD).", "Nepal Electricity Authority"),
    ("A1.4", "Industry", "Which was the first large industry established in Nepal?", "Biratnagar Jute Mill", ["Janakpur Cigarette Factory", "Hetauda Cement", "Bansbari Leather"], "Biratnagar Jute Mill was established in 1993 BS.", "History of industry in Nepal"),
    ("A1.4", "Infrastructure", "Which was the first highway of Nepal?", "Tribhuvan Rajpath", ["Mahendra Highway", "Prithvi Highway", "Araniko Highway"], "Tribhuvan Rajpath was completed in 2013 BS.", "Department of Roads"),
    ("A1.4", "Infrastructure", "Nepal's first railway ran between Jaynagar and:", "Janakpur", ["Birgunj", "Biratnagar", "Bhairahawa"], "The Janakpur–Jaynagar railway opened in the 1930s.", "Department of Railways"),
    ("A1.4", "Infrastructure", "The Melamchi Water Supply Project brings water to which city?", "Kathmandu", ["Pokhara", "Biratnagar", "Hetauda"], "Water is diverted from Melamchi (Sindhupalchok) to the Kathmandu Valley.", "Melamchi Water Supply Development Board"),
    ("A1.4", "Trade", "Which is Nepal's largest trading partner?", "India", ["China", "USA", "Bangladesh"], "India accounts for the largest share of Nepal's trade.", "Department of Customs"),
    ("A1.4", "Financial sector", "Which body regulates the securities market of Nepal?", "Securities Board of Nepal (SEBON)", ["Nepal Rastra Bank", "Nepal Stock Exchange", "Ministry of Finance"], "SEBON regulates the securities market.", "SEBON"),
    ("A1.4", "Financial sector", "Which body regulates the insurance sector of Nepal?", "Nepal Insurance Authority", ["Nepal Rastra Bank", "SEBON", "Deposit and Credit Guarantee Fund"], "The former Insurance Board is now the Nepal Insurance Authority.", "Nepal Insurance Authority"),
    ("A1.4", "Economic concepts", "The Gini coefficient measures:", "income inequality", ["inflation", "unemployment", "economic growth"], "It measures how unequally income is distributed.", "Economics"),
    ("A1.4", "Economic concepts", "A situation of high inflation together with economic stagnation is called:", "stagflation", ["deflation", "recession", "hyperinflation"], "Stagflation combines inflation and stagnation.", "Economics"),
    ("A1.4", "Economic concepts", "The repo rate is the rate at which:", "the central bank lends short-term funds to commercial banks", ["banks pay interest on savings", "the government borrows from the public", "exporters convert foreign currency"], "Repo is a short-term lending instrument of the central bank.", "Economics"),
    ("A1.4", "Economic concepts", "A deliberate reduction in the official value of a country's currency is called:", "devaluation", ["inflation", "appreciation", "deflation"], "Devaluation lowers the currency's official value.", "Economics"),
    ("A1.4", "Economic concepts", "Which of the following is an indirect tax?", "Value Added Tax", ["Income tax", "Property tax on own house", "Corporate income tax"], "VAT is collected through prices of goods and services.", "Economics"),
    # ---------------- A1.5 Environment
    ("A1.5", "Protected areas", "Which is the smallest national park of Nepal?", "Rara National Park", ["Shivapuri Nagarjun National Park", "Khaptad National Park", "Banke National Park"], "Rara National Park covers about 106 km².", "DNPWC"),
    ("A1.5", "Protected areas", "Which is the largest national park of Nepal?", "Shey Phoksundo National Park", ["Chitwan National Park", "Sagarmatha National Park", "Makalu Barun National Park"], "Shey Phoksundo covers about 3,555 km².", "DNPWC"),
    ("A1.5", "Protected areas", "Which was the first conservation area of Nepal?", "Annapurna Conservation Area", ["Manaslu Conservation Area", "Kanchenjunga Conservation Area", "Api Nampa Conservation Area"], "Annapurna Conservation Area was established in 1986.", "NTNC"),
    ("A1.5", "Protected areas", "The Blackbuck Conservation Area is in which district?", "Bardiya", ["Banke", "Kailali", "Chitwan"], "It is at Khairapur, Bardiya.", "DNPWC"),
    ("A1.5", "Biodiversity", "The wild water buffalo (Arna) is protected mainly in:", "Koshi Tappu Wildlife Reserve", ["Chitwan National Park", "Bardiya National Park", "Parsa National Park"], "Koshi Tappu was established to protect the Arna.", "DNPWC"),
    ("A1.5", "Biodiversity", "According to the 2022 national tiger survey, how many tigers were there in Nepal?", "355", ["235", "198", "455"], "The 2022 survey counted 355 tigers.", "DNPWC"),
    ("A1.5", "Biodiversity", "According to the 2021 rhino count, how many one-horned rhinos were there in Nepal?", "752", ["645", "534", "852"], "The 2021 count recorded 752 rhinos.", "DNPWC"),
    ("A1.5", "Environment days", "World Environment Day is observed on:", "5 June", ["22 April", "22 May", "16 September"], "It has been observed on 5 June since 1974.", "UNEP"),
    ("A1.5", "Environment days", "Earth Day is observed on:", "22 April", ["5 June", "22 March", "11 December"], "Earth Day is 22 April.", "UN observances"),
    ("A1.5", "Environment days", "The International Day for Biological Diversity is observed on:", "22 May", ["5 June", "2 February", "21 March"], "It is observed on 22 May.", "UN observances"),
    ("A1.5", "Environment days", "World Wetlands Day is observed on:", "2 February", ["22 March", "22 May", "5 June"], "It marks the adoption of the Ramsar Convention on 2 February 1971.", "Ramsar Convention"),
    ("A1.5", "Environment days", "The International Day for the Preservation of the Ozone Layer is observed on:", "16 September", ["5 June", "22 April", "10 December"], "It marks the Montreal Protocol (16 September 1987).", "UN observances"),
    ("A1.5", "Environment days", "World Water Day is observed on:", "22 March", ["21 March", "5 June", "2 February"], "World Water Day is 22 March.", "UN observances"),
    ("A1.5", "Environment days", "International Mountain Day is observed on:", "11 December", ["29 May", "5 June", "21 March"], "It is observed on 11 December.", "UN observances"),
    ("A1.5", "Climate change", "The IPCC was established in 1988 by:", "WMO and UNEP", ["UNDP and World Bank", "UNESCO and WHO", "FAO and UNEP"], "The WMO and UNEP set up the IPCC.", "IPCC"),
    ("A1.5", "Climate change", "Where was COP29 of the UNFCCC held in 2024?", "Baku", ["Dubai", "Glasgow", "Sharm el-Sheikh"], "COP29 was held in Baku, Azerbaijan.", "UNFCCC"),
    ("A1.5", "Climate change", "Where was COP28 held in 2023?", "Dubai", ["Baku", "Glasgow", "Paris"], "COP28 was held in Dubai, UAE.", "UNFCCC"),
    ("A1.5", "Pollution", "Acid rain is caused mainly by:", "sulphur dioxide and nitrogen oxides", ["oxygen and nitrogen", "carbon monoxide and methane", "ozone and argon"], "SO₂ and NOₓ form acids in the atmosphere.", "Environmental science"),
    ("A1.5", "Pollution", "Depletion of the ozone layer is caused mainly by:", "chlorofluorocarbons (CFCs)", ["carbon dioxide", "methane", "water vapour"], "CFCs release chlorine that destroys ozone.", "Environmental science"),
    ("A1.5", "Demography", "In which year was the first census of Nepal conducted?", "1968 BS (1911 AD)", ["2009 BS", "1990 BS", "2018 BS"], "Nepal's first census was in 1968 BS.", "National Statistics Office"),
    ("A1.5", "Demography", "What sex ratio (males per 100 females) did Census 2078 record?", "95.59", ["94.16", "100.2", "97.8"], "Census 2078 recorded 95.59.", CEN),
    ("A1.5", "Demography", "At what interval is the national census conducted in Nepal?", "Every 10 years", ["Every 5 years", "Every 12 years", "Every 15 years"], "Nepal conducts a census every ten years.", "National Statistics Office"),
    ("A1.5", "Disaster", "In which year BS was the Disaster Risk Reduction and Management Act enacted?", "2074 BS", ["2039 BS", "2064 BS", "2072 BS"], "The DRRM Act 2074 replaced the Natural Calamity Relief Act 2039.", "Nepal Law Commission"),
    ("A1.5", "Heritage", "How many UNESCO World Heritage Sites are there in Nepal?", "4", ["2", "3", "7"], "Kathmandu Valley, Lumbini, Sagarmatha NP and Chitwan NP.", "UNESCO World Heritage List"),
    ("A1.5", "Heritage", "How many monument zones are included in the Kathmandu Valley World Heritage Site?", "7", ["3", "5", "9"], "Three Durbar Squares, Swayambhu, Boudha, Pashupati and Changu Narayan.", "UNESCO World Heritage List"),
    # ---------------- A1.6 Science
    ("A1.6", "Human body", "Which blood group is known as the universal recipient?", "AB", ["O", "A", "B"], "AB can receive red cells from all ABO groups.", "Human biology"),
    ("A1.6", "Human body", "What is the normal human body temperature?", "37 °C", ["35 °C", "39 °C", "40 °C"], "Normal body temperature is about 37 °C (98.6 °F).", "Human biology"),
    ("A1.6", "Human body", "Which is the largest gland in the human body?", "Liver", ["Pancreas", "Thyroid", "Pituitary"], "The liver is the largest gland.", "Human biology"),
    ("A1.6", "Human body", "Which is the largest organ of the human body?", "Skin", ["Liver", "Brain", "Lungs"], "The skin is the largest organ.", "Human biology"),
    ("A1.6", "Human body", "Which is the smallest bone in the human body?", "Stapes", ["Femur", "Radius", "Incus"], "The stapes in the middle ear is the smallest bone.", "Human biology"),
    ("A1.6", "Human body", "Which is the longest bone in the human body?", "Femur", ["Tibia", "Humerus", "Fibula"], "The femur (thigh bone) is the longest.", "Human biology"),
    ("A1.6", "Human body", "How many bones are there in an adult human body?", "206", ["306", "200", "212"], "An adult skeleton has 206 bones.", "Human biology"),
    ("A1.6", "Genetics", "How many pairs of chromosomes do humans normally have?", "23", ["22", "24", "46"], "Humans have 23 pairs (46 chromosomes).", "Human biology"),
    ("A1.6", "Health", "Deficiency of which vitamin causes rickets?", "Vitamin D", ["Vitamin A", "Vitamin C", "Vitamin B1"], "Vitamin D deficiency causes rickets.", "Human biology"),
    ("A1.6", "Health", "Deficiency of which vitamin causes beriberi?", "Vitamin B1", ["Vitamin B12", "Vitamin C", "Vitamin K"], "Thiamine (B1) deficiency causes beriberi.", "Human biology"),
    ("A1.6", "Health", "Which vitamin helps blood to clot?", "Vitamin K", ["Vitamin A", "Vitamin D", "Vitamin E"], "Vitamin K is needed for clotting factors.", "Human biology"),
    ("A1.6", "Health", "Deficiency of iodine causes:", "goitre", ["anaemia", "scurvy", "rickets"], "Iodine deficiency enlarges the thyroid (goitre).", "Human biology"),
    ("A1.6", "Health", "BCG vaccine is given to protect against:", "tuberculosis", ["polio", "measles", "tetanus"], "BCG protects against TB.", "WHO"),
    ("A1.6", "Health", "Hepatitis mainly affects which organ?", "Liver", ["Kidney", "Lungs", "Heart"], "Hepatitis is inflammation of the liver.", "WHO"),
    ("A1.6", "Discoveries", "Who discovered insulin?", "Banting and Best", ["Alexander Fleming", "Louis Pasteur", "Edward Jenner"], "Frederick Banting and Charles Best discovered insulin in 1921.", "History of science"),
    ("A1.6", "Discoveries", "Who developed the first polio vaccine?", "Jonas Salk", ["Albert Sabin", "Edward Jenner", "Robert Koch"], "Jonas Salk developed the inactivated polio vaccine in 1955.", "History of science"),
    ("A1.6", "Discoveries", "Who discovered the electron?", "J.J. Thomson", ["Ernest Rutherford", "James Chadwick", "Niels Bohr"], "Thomson discovered the electron in 1897.", "History of science"),
    ("A1.6", "Discoveries", "Who discovered the neutron?", "James Chadwick", ["J.J. Thomson", "Ernest Rutherford", "Enrico Fermi"], "Chadwick discovered the neutron in 1932.", "History of science"),
    ("A1.6", "Discoveries", "Who discovered radioactivity?", "Henri Becquerel", ["Marie Curie", "Wilhelm Röntgen", "Ernest Rutherford"], "Becquerel discovered radioactivity in 1896.", "History of science"),
    ("A1.6", "Discoveries", "Who arranged elements in the first widely recognised periodic table?", "Dmitri Mendeleev", ["John Dalton", "Antoine Lavoisier", "Henry Moseley"], "Mendeleev published his periodic table in 1869.", "History of science"),
    ("A1.6", "Chemistry", "What is the pH of pure water at 25 °C?", "7", ["0", "5", "14"], "Pure water is neutral (pH 7).", "Basic chemistry"),
    ("A1.6", "Chemistry", "Which is the hardest natural substance?", "Diamond", ["Graphite", "Quartz", "Iron"], "Diamond is the hardest natural material.", "Basic chemistry"),
    ("A1.6", "Chemistry", "Nitrous oxide is commonly known as:", "laughing gas", ["tear gas", "marsh gas", "dry ice"], "N₂O is called laughing gas.", "Basic chemistry"),
    ("A1.6", "Chemistry", "Which gas is the most abundant in the Earth's atmosphere?", "Nitrogen", ["Oxygen", "Carbon dioxide", "Argon"], "Nitrogen makes up about 78% of the air.", "Basic chemistry"),
    ("A1.6", "Physics", "What is the SI unit of electric current?", "Ampere", ["Volt", "Ohm", "Watt"], "Current is measured in amperes.", "SI units"),
    ("A1.6", "Physics", "What is the SI unit of electrical resistance?", "Ohm", ["Ampere", "Volt", "Coulomb"], "Resistance is measured in ohms.", "SI units"),
    ("A1.6", "Physics", "Newton's first law of motion is also called the law of:", "inertia", ["acceleration", "action and reaction", "gravitation"], "An object stays at rest or in uniform motion unless acted on by a force.", "Basic physics"),
    ("A1.6", "Physics", "The principle of buoyancy was discovered by:", "Archimedes", ["Newton", "Galileo", "Pascal"], "Archimedes' principle explains buoyancy.", "Basic physics"),
    ("A1.6", "Physics", "A light-year is a unit of:", "distance", ["time", "speed", "brightness"], "It is the distance light travels in one year.", "Basic physics"),
    ("A1.6", "Astronomy", "Which is the largest planet in the solar system?", "Jupiter", ["Saturn", "Neptune", "Earth"], "Jupiter is the largest planet.", "Astronomy"),
    ("A1.6", "Technology", "Who invented the World Wide Web?", "Tim Berners-Lee", ["Bill Gates", "Vint Cerf", "Steve Jobs"], "Tim Berners-Lee proposed the Web in 1989.", "History of computing"),
    ("A1.6", "Technology", "Who is known as the father of the computer?", "Charles Babbage", ["Alan Turing", "John von Neumann", "Blaise Pascal"], "Babbage designed the Analytical Engine.", "History of computing"),
    ("A1.6", "Technology", "How many bits make one byte?", "8", ["4", "16", "10"], "One byte is eight bits.", "Computing basics"),
    ("A1.6", "Technology", "Which type of memory loses its contents when power is switched off?", "RAM", ["ROM", "Hard disk", "Flash drive"], "RAM is volatile memory.", "Computing basics"),
    # ---------------- A1.7 International
    ("A1.7", "United Nations", "Who was the first Secretary-General of the United Nations?", "Trygve Lie", ["Dag Hammarskjöld", "U Thant", "Kofi Annan"], "Trygve Lie of Norway served 1946–1952.", "United Nations"),
    ("A1.7", "United Nations", "How many official languages does the United Nations have?", "Six", ["Four", "Five", "Seven"], "Arabic, Chinese, English, French, Russian and Spanish.", "United Nations"),
    ("A1.7", "United Nations", "How many non-permanent members does the UN Security Council have?", "10", ["5", "15", "6"], "10 non-permanent members serve two-year terms.", "United Nations"),
    ("A1.7", "United Nations", "How many judges are there in the International Court of Justice?", "15", ["9", "11", "21"], "The ICJ has 15 judges.", "International Court of Justice"),
    ("A1.7", "United Nations", "World Health Day (7 April) marks the founding of the WHO in:", "1948", ["1945", "1946", "1950"], "The WHO constitution came into force on 7 April 1948.", "WHO"),
    ("A1.7", "International organisations", "The IMF and the World Bank were created at the conference held at:", "Bretton Woods", ["San Francisco", "Yalta", "Geneva"], "The Bretton Woods conference was held in 1944.", "IMF / World Bank"),
    ("A1.7", "International organisations", "In which year was the World Trade Organization established?", "1995", ["1947", "1985", "2001"], "The WTO replaced GATT on 1 January 1995.", "WTO"),
    ("A1.7", "International organisations", "Where is the headquarters of ASEAN?", "Jakarta", ["Bangkok", "Singapore", "Kuala Lumpur"], "The ASEAN Secretariat is in Jakarta.", "ASEAN"),
    ("A1.7", "International organisations", "Where is the headquarters of the African Union?", "Addis Ababa", ["Nairobi", "Cairo", "Johannesburg"], "The AU is headquartered in Addis Ababa.", "African Union"),
    ("A1.7", "International organisations", "Where is the headquarters of OPEC?", "Vienna", ["Riyadh", "Geneva", "Kuwait City"], "OPEC is headquartered in Vienna.", "OPEC"),
    ("A1.7", "International organisations", "Where is the headquarters of NATO?", "Brussels", ["Washington, D.C.", "London", "Paris"], "NATO is headquartered in Brussels.", "NATO"),
    ("A1.7", "International organisations", "Where is the headquarters of Interpol?", "Lyon", ["Paris", "The Hague", "Geneva"], "Interpol's General Secretariat is in Lyon, France.", "Interpol"),
    ("A1.7", "International organisations", "Where is the headquarters of the Asian Development Bank?", "Manila", ["Tokyo", "Bangkok", "New Delhi"], "The ADB is headquartered in Manila.", "ADB"),
    ("A1.7", "International organisations", "Where is the headquarters of the International Committee of the Red Cross?", "Geneva", ["New York", "Vienna", "Brussels"], "The ICRC is based in Geneva.", "ICRC"),
    ("A1.7", "International organisations", "Where is the headquarters of the Universal Postal Union?", "Bern", ["Geneva", "Paris", "Vienna"], "The UPU is headquartered in Bern.", "UPU"),
    ("A1.7", "SAARC", "Where was the 18th SAARC Summit held?", "Kathmandu", ["Islamabad", "Malé", "Thimphu"], "The 18th summit was held in Kathmandu in 2014.", "SAARC Secretariat"),
    ("A1.7", "Diplomatic relations", "In which year was the Nepal–India Treaty of Peace and Friendship signed?", "1950", ["1947", "1955", "1960"], "It was signed in July 1950.", "Ministry of Foreign Affairs, Nepal"),
    ("A1.7", "Diplomatic relations", "In which year was the Nepal–China Boundary Treaty signed?", "1961", ["1955", "1960", "1965"], "The boundary treaty was signed in October 1961.", "Ministry of Foreign Affairs, Nepal"),
    ("A1.7", "Global groupings", "Which of the following is NOT a member of the G7?", "China", ["Japan", "Italy", "Canada"], "G7: USA, UK, France, Germany, Italy, Japan and Canada.", "G7"),
    ("A1.7", "Global groupings", "Which country joined BRIC in 2010 to make it BRICS?", "South Africa", ["Saudi Arabia", "Indonesia", "Egypt"], "South Africa joined in 2010.", "BRICS"),
    ("A1.7", "United Nations", "UN Human Rights Day is observed on:", "10 December", ["24 October", "8 March", "1 May"], "It marks the adoption of the UDHR in 1948.", "United Nations"),
]

# (unit, topic, s1, t1, s2, t2, explanation, source)
ST = [
    ("A1.1", "Nepal geography", "Kechana Kalan in Jhapa is the lowest point of Nepal.", True, "The Mechi River forms Nepal's western border.", False, "The Mechi forms the eastern border; the Mahakali forms the western border.", "Physical geography of Nepal"),
    ("A1.1", "Nepal geography", "Kodari (Tatopani) is a border point between Nepal and China.", True, "Rasuwagadhi lies in Rasuwa district.", True, "Both are correct.", "Department of Customs"),
    ("A1.1", "World geography", "Lake Baikal is the deepest lake in the world.", True, "Angel Falls is located in Brazil.", False, "Angel Falls is in Venezuela.", "World atlas"),
    ("A1.1", "World geography", "The Suez Canal links the Mediterranean Sea and the Red Sea.", True, "The Panama Canal links the Atlantic and Indian Oceans.", False, "The Panama Canal links the Atlantic and Pacific Oceans.", "World atlas"),
    ("A1.1", "Social geography", "Kathmandu was the most populous district in Census 2078.", True, "Manang was the least populous district in Census 2078.", True, "Both are correct.", CEN),
    ("A1.1", "World geography", "The International Date Line roughly follows the 180° meridian.", True, "The Prime Meridian passes through Paris.", False, "The Prime Meridian passes through Greenwich, London.", "Physical geography"),
    ("A1.2", "Culture", "The Nyatapola temple is in Bhaktapur.", True, "The Nyatapola temple was built by Bhupatindra Malla.", True, "Both are correct.", "Department of Archaeology"),
    ("A1.2", "Culture", "The Krishna Mandir of Patan was built by Siddhi Narasimha Malla.", True, "The Krishna Mandir of Patan is built in the pagoda style.", False, "It is a stone temple in the shikhara style.", "Department of Archaeology"),
    ("A1.2", "Nepal history", "Balbhadra Kunwar led the defence of Nalapani.", True, "The Battle of Nalapani was fought against Tibet.", False, "It was fought against the British East India Company in 1814.", "History of modern Nepal"),
    ("A1.2", "Nepal history", "B.P. Koirala was the first elected Prime Minister of Nepal.", True, "Nepal's first general election was held in 2015 BS.", True, "Both are correct.", "History of modern Nepal"),
    ("A1.2", "Nepal history", "The Comprehensive Peace Accord was signed in 2063 BS.", True, "The second Constituent Assembly election was held in 2068 BS.", False, "The second CA election was held on 4 Mangsir 2070 BS.", "History of modern Nepal"),
    ("A1.2", "Social system", "Census 2078 recorded 142 caste/ethnic groups.", True, "Census 2078 recorded 124 languages.", True, "Both are correct.", CEN),
    ("A1.2", "Culture", "Chhath is dedicated to the Sun god.", True, "Lhosar is mainly a festival of the Tharu community.", False, "Lhosar is celebrated by Tamang, Gurung, Sherpa and others; Maghi is the Tharu festival.", "Culture of Nepal"),
    ("A1.2", "World history", "The Second World War began in 1939.", True, "The League of Nations was established after the Second World War.", False, "The League was established in 1920, after the First World War.", "World history"),
    ("A1.3", "Executive", "The minimum age to become President of Nepal is 45 years.", True, "A person can be elected President any number of times.", False, "A person may serve at most two terms.", C),
    ("A1.3", "Executive", "The federal Council of Ministers can have at most 25 ministers including the Prime Minister.", True, "The Prime Minister chairs the Constitutional Council.", True, "Both are correct.", C),
    ("A1.3", "Judiciary", "There are seven High Courts in Nepal.", True, "The Judicial Council is chaired by the Minister for Law and Justice.", False, "The Chief Justice chairs the Judicial Council.", C),
    ("A1.3", "Fundamental rights", "Article 24 provides the right against untouchability and discrimination.", True, "Article 30 provides the right to a clean environment.", True, "Both are correct.", C),
    ("A1.3", "Fundamental rights", "The Constitution of Nepal prohibits the death penalty.", True, "Article 16 guarantees the right to property.", False, "Article 16 is the right to live with dignity; property is Article 25.", C),
    ("A1.3", "Federalism", "Nepal's local levels have 6,743 wards.", True, "A ward committee has seven members.", False, "A ward committee has five members.", "Local Government Operation Act 2074"),
    ("A1.3", "Constitutional bodies", "The Attorney General is appointed by the President on the recommendation of the Prime Minister.", True, "The National Security Council is chaired by the President.", False, "The Prime Minister chairs the National Security Council.", C),
    ("A1.3", "Federal Parliament", "The first Constituent Assembly had 601 members.", True, "The Federal Parliament has 334 members in total.", True, "Both are correct.", C),
    ("A1.3", "Public administration", "Henri Fayol gave 14 principles of management.", True, "POSDCORB was coined by F.W. Taylor.", False, "POSDCORB was coined by Luther Gulick.", "Public administration theory"),
    ("A1.3", "Political theory", "Montesquieu advocated the separation of powers.", True, "'Leviathan' was written by Rousseau.", False, "'Leviathan' was written by Thomas Hobbes.", "Political theory"),
    ("A1.4", "Public finance", "VAT revenue is shared 70:15:15 among federal, provincial and local governments.", True, "The NNRFC recommends revenue distribution among governments.", True, "Both are correct.", "Intergovernmental Fiscal Arrangement Act 2074"),
    ("A1.4", "Infrastructure", "Pharping was Nepal's first hydropower plant.", True, "Biratnagar Jute Mill was Nepal's first large industry.", True, "Both are correct.", "History of industry in Nepal"),
    ("A1.4", "Financial sector", "SEBON regulates Nepal's securities market.", True, "Nepal Rastra Bank regulates the insurance sector.", False, "Insurance is regulated by the Nepal Insurance Authority.", "SEBON / NIA"),
    ("A1.4", "Planning", "The Tenth Plan had poverty reduction as its sole objective.", True, "The National Planning Commission is chaired by the Finance Minister.", False, "The Prime Minister chairs the NPC.", "National Planning Commission"),
    ("A1.4", "Statistics", "The Central Bureau of Statistics has been renamed the National Statistics Office.", True, "India is Nepal's largest trading partner.", True, "Both are correct.", "National Statistics Office"),
    ("A1.5", "Protected areas", "Rara is the smallest national park of Nepal.", True, "Shey Phoksundo is the largest national park of Nepal.", True, "Both are correct.", "DNPWC"),
    ("A1.5", "Protected areas", "The wild water buffalo is protected in Koshi Tappu.", True, "The Blackbuck Conservation Area is in Chitwan.", False, "It is in Bardiya.", "DNPWC"),
    ("A1.5", "Environment days", "World Environment Day is observed on 5 June.", True, "Earth Day is observed on 22 March.", False, "Earth Day is 22 April; 22 March is World Water Day.", "UN observances"),
    ("A1.5", "Climate change", "The IPCC was set up by WMO and UNEP.", True, "The UNFCCC was adopted at the Rio Earth Summit in 1992.", True, "Both are correct.", "IPCC / UNFCCC"),
    ("A1.5", "Pollution", "CFCs are the main cause of ozone depletion.", True, "Acid rain is caused mainly by oxygen and nitrogen.", False, "Acid rain is caused by SO₂ and NOₓ.", "Environmental science"),
    ("A1.5", "Biodiversity", "Nepal's 2022 tiger survey counted 355 tigers.", True, "Nepal's 2021 rhino count recorded 752 rhinos.", True, "Both are correct.", "DNPWC"),
    ("A1.6", "Human body", "The liver is the largest gland in the human body.", True, "The femur is the smallest bone in the human body.", False, "The femur is the longest bone; the stapes is the smallest.", "Human biology"),
    ("A1.6", "Human body", "Humans normally have 23 pairs of chromosomes.", True, "An adult human has 306 bones.", False, "An adult has 206 bones.", "Human biology"),
    ("A1.6", "Health", "BCG vaccine protects against tuberculosis.", True, "The first polio vaccine was developed by Jonas Salk.", True, "Both are correct.", "WHO"),
    ("A1.6", "Technology", "One byte equals eight bits.", True, "RAM keeps its data after the power is switched off.", False, "RAM is volatile.", "Computing basics"),
    ("A1.6", "Discoveries", "The electron was discovered by J.J. Thomson.", True, "The neutron was discovered by Ernest Rutherford.", False, "The neutron was discovered by James Chadwick.", "History of science"),
    ("A1.6", "Astronomy", "Jupiter is the largest planet in the solar system.", True, "A light-year is a unit of time.", False, "A light-year is a unit of distance.", "Astronomy"),
    ("A1.7", "United Nations", "The UN has six official languages.", True, "The UN Security Council has 15 members.", True, "Both are correct.", "United Nations"),
    ("A1.7", "International organisations", "The IMF and World Bank were created at Bretton Woods in 1944.", True, "The WTO was established in 1948.", False, "The WTO was established in 1995; GATT dates from 1947.", "IMF / WTO"),
    ("A1.7", "SAARC", "The 18th SAARC Summit was held in Kathmandu.", True, "The SAARC Secretariat is in New Delhi.", False, "The Secretariat is in Kathmandu.", "SAARC Secretariat"),
    ("A1.7", "International organisations", "Interpol's headquarters is in Lyon.", True, "OPEC's headquarters is in Riyadh.", False, "OPEC is headquartered in Vienna.", "Interpol / OPEC"),
    ("A1.7", "Diplomatic relations", "The Nepal–India Treaty of Peace and Friendship was signed in 1950.", True, "The Nepal–China Boundary Treaty was signed in 1961.", True, "Both are correct.", "Ministry of Foreign Affairs, Nepal"),
    ("A1.7", "United Nations", "The International Court of Justice has 15 judges.", True, "The International Court of Justice is in Geneva.", False, "The ICJ sits in The Hague.", "International Court of Justice"),
]

# (unit, topic, A, R, code 0-3, explanation, source)
AR = [
    ("A1.1", "Physical geography", "Nepal experiences frequent earthquakes.", "Nepal lies along the collision zone of the Indian and Eurasian plates.", 0, "Plate collision causes the earthquakes.", "Physical geography"),
    ("A1.1", "Physical geography", "Day and night are nearly equal everywhere on the equinoxes.", "The Earth's axis is not tilted.", 2, "The axis is tilted about 23.5°; on the equinoxes the Sun is overhead at the equator.", "Physical geography"),
    ("A1.3", "Federal Parliament", "Nepal follows a mixed electoral system.", "The House of Representatives is elected partly by first-past-the-post and partly by proportional representation.", 0, "R explains A.", C),
    ("A1.4", "Economic concepts", "Inflation reduces the purchasing power of money.", "Inflation is a sustained rise in the general price level.", 0, "R explains A.", "Economics"),
    ("A1.6", "Physics", "Ice floats on water.", "Ice is denser than water.", 2, "Ice is less dense than liquid water, which is why it floats.", "Basic physics"),
    ("A1.6", "Health", "Vaccination prevents certain diseases.", "Vaccines stimulate the body to develop immunity.", 0, "R explains A.", "WHO"),
    ("A1.6", "Physics", "The sky appears blue on a clear day.", "Air molecules scatter blue light more than red light.", 0, "Rayleigh scattering explains the blue sky.", "Basic physics"),
    ("A1.7", "United Nations", "A single permanent member can block a UN Security Council decision on substantive matters.", "Each permanent member has veto power.", 0, "R explains A.", "UN Charter"),
    ("A1.5", "Climate change", "Forests help mitigate climate change.", "Trees absorb carbon dioxide during photosynthesis.", 0, "R explains A.", "Environmental science"),
    ("A1.2", "Literature", "Bhanubhakta Acharya is called the Adikavi of Nepali.", "He rendered the Ramayana into Nepali.", 0, "His Nepali Ramayan earned him the title.", "Nepali literature"),
    ("A1.5", "Pollution", "Kathmandu Valley suffers from severe winter air pollution.", "Kathmandu Valley lies on the Terai plains.", 2, "The valley is a bowl in the hills; temperature inversions trap pollutants.", "Environmental science"),
]

# (unit, topic, title, [(left, right) x4], source)
MATCH = [
    ("A1.1", "World geography", "Match the waterway with its location.", [("Suez Canal", "Egypt"), ("Panama Canal", "Panama"), ("Bering Strait", "Between Russia and the USA"), ("Strait of Gibraltar", "Between Spain and Morocco")], "World atlas"),
    ("A1.1", "World geography", "Match the natural feature with its country.", [("Angel Falls", "Venezuela"), ("Lake Baikal", "Russia"), ("Atacama Desert", "Chile"), ("Kilimanjaro", "Tanzania")], "World atlas"),
    ("A1.2", "Culture", "Match the festival with the community most associated with it.", [("Chhath", "Maithil/Madheshi"), ("Maghi", "Tharu"), ("Udhauli", "Kirat"), ("Gai Jatra", "Newar")], "Culture of Nepal"),
    ("A1.2", "Culture", "Match the monument with its builder.", [("Nyatapola", "Bhupatindra Malla"), ("Krishna Mandir, Patan", "Siddhi Narasimha Malla"), ("Kailashkut Bhawan", "Amshuverma"), ("Rani Pokhari", "Pratap Malla")], "Department of Archaeology"),
    ("A1.2", "Nepal history", "Match the event with its year (BS).", [("Comprehensive Peace Accord", "2063"), ("Declaration of republic", "2065"), ("Second Constituent Assembly election", "2070"), ("Promulgation of the Constitution", "2072")], "History of modern Nepal"),
    ("A1.3", "Constitution", "Match the article with its subject.", [("Article 7", "Official language"), ("Article 9", "National symbols"), ("Article 48", "Duties of citizens"), ("Article 273", "Emergency power")], C),
    ("A1.3", "Political theory", "Match the thinker with the work or idea.", [("Montesquieu", "Separation of powers"), ("Rousseau", "The Social Contract"), ("Hobbes", "Leviathan"), ("Kautilya", "Arthashastra")], "Political theory"),
    ("A1.3", "Public administration", "Match the thinker with the contribution.", [("F.W. Taylor", "Scientific management"), ("Henri Fayol", "14 principles of management"), ("Luther Gulick", "POSDCORB"), ("Abraham Maslow", "Hierarchy of needs")], "Public administration theory"),
    ("A1.4", "Financial sector", "Match the regulator with the sector.", [("Nepal Rastra Bank", "Banks and financial institutions"), ("SEBON", "Securities market"), ("Nepal Insurance Authority", "Insurance"), ("Nepal Telecommunications Authority", "Telecommunications")], "Regulatory bodies of Nepal"),
    ("A1.5", "Environment days", "Match the day with its date.", [("World Environment Day", "5 June"), ("Earth Day", "22 April"), ("World Wetlands Day", "2 February"), ("International Mountain Day", "11 December")], "UN observances"),
    ("A1.6", "Health", "Match the deficiency with the disease.", [("Vitamin A", "Night blindness"), ("Vitamin D", "Rickets"), ("Vitamin B1", "Beriberi"), ("Iodine", "Goitre")], "Human biology"),
    ("A1.6", "Discoveries", "Match the discovery with the scientist.", [("Electron", "J.J. Thomson"), ("Neutron", "James Chadwick"), ("Radioactivity", "Henri Becquerel"), ("Periodic table", "Dmitri Mendeleev")], "History of science"),
    ("A1.7", "International organisations", "Match the organisation with its headquarters.", [("ASEAN", "Jakarta"), ("African Union", "Addis Ababa"), ("OPEC", "Vienna"), ("Interpol", "Lyon")], "International organisations"),
    ("A1.7", "International organisations", "Match the organisation with its year of founding.", [("UNICEF", "1946"), ("WHO", "1948"), ("WTO", "1995"), ("League of Nations", "1920")], "International organisations"),
]

# (unit, topic, ask, [items in correct order], explanation, source)
ORDER = [
    ("A1.1", "World geography", "Arrange the oceans in descending order of area (largest first).", ["Pacific", "Atlantic", "Indian", "Arctic"], "Pacific > Atlantic > Indian > Arctic.", "World atlas"),
    ("A1.2", "Nepal history", "Arrange the events in chronological order (earliest first).", ["First general election", "Comprehensive Peace Accord", "Declaration of republic", "Promulgation of the Constitution"], "2015 → 2063 → 2065 → 2072 BS.", "History of modern Nepal"),
    ("A1.2", "World history", "Arrange the events in chronological order (earliest first).", ["League of Nations founded", "Second World War began", "United Nations founded", "Fall of the Berlin Wall"], "1920 → 1939 → 1945 → 1989.", "World history"),
    ("A1.6", "Astronomy", "Arrange the planets in descending order of size (largest first).", ["Jupiter", "Saturn", "Earth", "Mars"], "Jupiter > Saturn > Earth > Mars.", "Astronomy"),
    ("A1.5", "Climate change", "Arrange the UN climate conferences in chronological order (earliest first).", ["COP21 Paris", "COP26 Glasgow", "COP28 Dubai", "COP29 Baku"], "2015 → 2021 → 2023 → 2024.", "UNFCCC"),
    ("A1.7", "International organisations", "Arrange the organisations by year of founding (earliest first).", ["League of Nations", "IMF", "WHO", "WTO"], "1920 → 1944/45 → 1948 → 1995.", "International organisations"),
    ("A1.6", "Discoveries", "Arrange the discoveries in chronological order (earliest first).", ["Periodic table (Mendeleev)", "Radioactivity (Becquerel)", "Electron (Thomson)", "Neutron (Chadwick)"], "1869 → 1896 → 1897 → 1932.", "History of science"),
    ("A1.3", "Federalism", "Arrange the types of local level in Nepal in ascending order of their number (fewest first).", ["Metropolitan cities", "Sub-metropolitan cities", "Municipalities", "Rural municipalities"], "6 → 11 → 276 → 460.", "Ministry of Federal Affairs and General Administration"),
]


def compile_items():
    rng = random.Random("parta-batch2")
    out, n = [], 0

    def nid():
        nonlocal n
        n += 1
        return f"A-B2-{n:03d}"

    kw = dict(rng=rng, status="reviewed")
    for unit, topic, q, c, d, e, src in MCQ:
        out.append(make_q(nid(), unit, q, c, d, e, level=1, fmt="mcq", topic=topic, source=src, **kw))
    for unit, topic, s1, t1, s2, t2, e, src in ST:
        idx = {(True, True): 0, (True, False): 1, (False, True): 2, (False, False): 3}[(t1, t2)]
        out.append(make_q(nid(), unit, f"Consider the following statements:\n1. {s1}\n2. {s2}\nWhich of the statements given above is/are correct?",
                          ST_EN[idx], [x for i, x in enumerate(ST_EN) if i != idx], e, level=2, fmt="statements", topic=topic, source=src, **kw))
    for unit, topic, a, r, code, e, src in AR:
        out.append(make_q(nid(), unit, f"Assertion (A): {a}\nReason (R): {r}\nChoose the correct option.",
                          AR_EN[code], [x for i, x in enumerate(AR_EN) if i != code], e, level=2, fmt="assertion", topic=topic, source=src, **kw))
    for unit, topic, title, pairs, src in MATCH:
        perm = list(range(4))
        while perm == list(range(4)):
            rng.shuffle(perm)
        shown = [pairs[i][1] for i in perm]
        correct = [perm.index(i) + 1 for i in range(4)]
        code = lambda c: ", ".join(f"{'abcd'[i]}-{c[i]}" for i in range(4))
        wrong = rng.sample(sorted(code(list(p)) for p in itertools.permutations(range(1, 5)) if list(p) != correct), 3)
        table = {"kind": "match", "head": ["Group I", "Group II"], "rows": [[f"{'abcd'[i]}) {pairs[i][0]}", f"{i + 1}. {shown[i]}"] for i in range(4)]}
        expl = "; ".join(f"{a} – {b}" for a, b in pairs) + f". Correct code: {code(correct)}."
        out.append(make_q(nid(), unit, f"{title} Choose the correct code.", code(correct), wrong, expl, level=2, fmt="match", topic=topic, source=src, table=table, **kw))
    for unit, topic, ask, items, e, src in ORDER:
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
        out.append(make_q(nid(), unit, f"{ask}\n{body}", seq(correct), sorted(wrong), e, level=2, fmt="order", topic=topic, source=src, **kw))
    return out


if __name__ == "__main__":
    items = compile_items()
    dump_json(CONTENT / "authored" / "A-batch-002.json", {"batch": "Part A batch 2 (English only)", "questions": items})
    import collections
    print(len(items), "items", dict(collections.Counter(q["unit"] for q in items)), "level2:", sum(q["level"] == 2 for q in items))
