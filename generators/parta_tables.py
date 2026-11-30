"""Part A questions generated from curated fact tables (English only).

Every fact lives in one table below; questions are produced in both directions plus Level II
formats (match the following, odd one out, chronological order). Fix a fact once and every
question built from it is fixed.

Usage: python generators/parta_tables.py   ->  content/generated/A-tables.json
"""
import itertools
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from qlib import CONTENT, dump_json, make_q, norm  # noqa: E402

C = "Constitution of Nepal (2072)"

PROVINCES = {
    "Koshi": ["Taplejung", "Panchthar", "Ilam", "Jhapa", "Morang", "Sunsari", "Dhankuta", "Terhathum", "Sankhuwasabha", "Bhojpur",
              "Solukhumbu", "Okhaldhunga", "Khotang", "Udayapur"],
    "Madhesh": ["Saptari", "Siraha", "Dhanusha", "Mahottari", "Sarlahi", "Rautahat", "Bara", "Parsa"],
    "Bagmati": ["Dolakha", "Sindhupalchok", "Rasuwa", "Dhading", "Nuwakot", "Kathmandu", "Bhaktapur", "Lalitpur", "Kavrepalanchok",
                "Ramechhap", "Sindhuli", "Makwanpur", "Chitwan"],
    "Gandaki": ["Gorkha", "Manang", "Mustang", "Myagdi", "Kaski", "Lamjung", "Tanahun", "Nawalpur (Nawalparasi East)", "Syangja", "Parbat", "Baglung"],
    "Lumbini": ["Rukum East", "Rolpa", "Pyuthan", "Gulmi", "Arghakhanchi", "Palpa", "Parasi (Nawalparasi West)", "Rupandehi", "Kapilvastu",
                "Dang", "Banke", "Bardiya"],
    "Karnali": ["Dolpa", "Mugu", "Humla", "Jumla", "Kalikot", "Dailekh", "Jajarkot", "Rukum West", "Salyan", "Surkhet"],
    "Sudurpashchim": ["Bajura", "Bajhang", "Achham", "Doti", "Kailali", "Kanchanpur", "Dadeldhura", "Baitadi", "Darchula"],
}
assert sum(len(v) for v in PROVINCES.values()) == 77
NEIGHBOURS = {"Koshi": ["Madhesh", "Bagmati"], "Madhesh": ["Koshi", "Bagmati"], "Bagmati": ["Koshi", "Madhesh", "Gandaki"],
              "Gandaki": ["Bagmati", "Lumbini", "Karnali"], "Lumbini": ["Gandaki", "Karnali", "Sudurpashchim"],
              "Karnali": ["Gandaki", "Lumbini", "Sudurpashchim"], "Sudurpashchim": ["Karnali", "Lumbini"]}
CAPITALS_NP = {"Koshi": "Biratnagar", "Madhesh": "Janakpur", "Bagmati": "Hetauda", "Gandaki": "Pokhara", "Lumbini": "Deukhuri (Rapti Valley)",
               "Karnali": "Birendranagar", "Sudurpashchim": "Godawari (Kailali)"}

WORLD_CAPITALS = [
    ("Afghanistan", "Kabul"), ("Bangladesh", "Dhaka"), ("Bhutan", "Thimphu"), ("India", "New Delhi"), ("Maldives", "Malé"), ("Pakistan", "Islamabad"),
    ("China", "Beijing"), ("Japan", "Tokyo"), ("South Korea", "Seoul"), ("North Korea", "Pyongyang"), ("Mongolia", "Ulaanbaatar"), ("Myanmar", "Naypyidaw"),
    ("Thailand", "Bangkok"), ("Vietnam", "Hanoi"), ("Laos", "Vientiane"), ("Cambodia", "Phnom Penh"), ("Malaysia", "Kuala Lumpur"), ("Singapore", "Singapore"),
    ("Philippines", "Manila"), ("Brunei", "Bandar Seri Begawan"), ("Timor-Leste", "Dili"), ("Iran", "Tehran"), ("Iraq", "Baghdad"), ("Saudi Arabia", "Riyadh"),
    ("United Arab Emirates", "Abu Dhabi"), ("Qatar", "Doha"), ("Kuwait", "Kuwait City"), ("Oman", "Muscat"), ("Bahrain", "Manama"), ("Jordan", "Amman"),
    ("Syria", "Damascus"), ("Lebanon", "Beirut"), ("Turkey", "Ankara"), ("Kazakhstan", "Astana"), ("Uzbekistan", "Tashkent"), ("Kyrgyzstan", "Bishkek"),
    ("Tajikistan", "Dushanbe"), ("Turkmenistan", "Ashgabat"), ("Azerbaijan", "Baku"), ("Armenia", "Yerevan"), ("Georgia", "Tbilisi"),
    ("United Kingdom", "London"), ("France", "Paris"), ("Germany", "Berlin"), ("Italy", "Rome"), ("Spain", "Madrid"), ("Portugal", "Lisbon"),
    ("Switzerland", "Bern"), ("Austria", "Vienna"), ("Belgium", "Brussels"), ("Ireland", "Dublin"), ("Denmark", "Copenhagen"), ("Norway", "Oslo"),
    ("Sweden", "Stockholm"), ("Finland", "Helsinki"), ("Iceland", "Reykjavík"), ("Poland", "Warsaw"), ("Czech Republic", "Prague"), ("Hungary", "Budapest"),
    ("Greece", "Athens"), ("Russia", "Moscow"), ("Ukraine", "Kyiv"), ("Romania", "Bucharest"), ("Bulgaria", "Sofia"), ("Serbia", "Belgrade"),
    ("Croatia", "Zagreb"), ("Egypt", "Cairo"), ("Libya", "Tripoli"), ("Tunisia", "Tunis"), ("Algeria", "Algiers"), ("Morocco", "Rabat"),
    ("Nigeria", "Abuja"), ("Ghana", "Accra"), ("Kenya", "Nairobi"), ("Ethiopia", "Addis Ababa"), ("Tanzania", "Dodoma"), ("Uganda", "Kampala"),
    ("Rwanda", "Kigali"), ("Sudan", "Khartoum"), ("Zimbabwe", "Harare"), ("Zambia", "Lusaka"), ("Senegal", "Dakar"), ("Angola", "Luanda"),
    ("United States", "Washington, D.C."), ("Canada", "Ottawa"), ("Mexico", "Mexico City"), ("Cuba", "Havana"), ("Brazil", "Brasília"),
    ("Argentina", "Buenos Aires"), ("Chile", "Santiago"), ("Peru", "Lima"), ("Colombia", "Bogotá"), ("Venezuela", "Caracas"), ("Ecuador", "Quito"),
    ("Uruguay", "Montevideo"), ("Paraguay", "Asunción"), ("Australia", "Canberra"), ("New Zealand", "Wellington"), ("Fiji", "Suva"),
]

# famous non-capital cities that candidates confuse with capitals
CAPITAL_TRAPS = {
    "Australia": ["Sydney", "Melbourne"], "Canada": ["Toronto", "Vancouver"], "Turkey": ["Istanbul", "Izmir"], "Brazil": ["Rio de Janeiro", "São Paulo"],
    "Nigeria": ["Lagos", "Kano"], "Pakistan": ["Karachi", "Lahore"], "Myanmar": ["Yangon", "Mandalay"], "Tanzania": ["Dar es Salaam", "Arusha"],
    "Kazakhstan": ["Almaty", "Shymkent"], "Switzerland": ["Zurich", "Geneva"], "Morocco": ["Casablanca", "Marrakesh"], "New Zealand": ["Auckland", "Christchurch"],
    "United Arab Emirates": ["Dubai", "Sharjah"], "Vietnam": ["Ho Chi Minh City", "Da Nang"], "China": ["Shanghai", "Hong Kong"], "United States": ["New York", "Chicago"],
    "India": ["Mumbai", "Kolkata"], "Saudi Arabia": ["Jeddah", "Mecca"], "Italy": ["Milan", "Naples"], "Germany": ["Munich", "Frankfurt"],
    "Spain": ["Barcelona", "Seville"], "Bangladesh": ["Chittagong", "Sylhet"], "Japan": ["Osaka", "Kyoto"], "South Korea": ["Busan", "Incheon"],
    "Russia": ["Saint Petersburg", "Novosibirsk"], "Egypt": ["Alexandria", "Giza"], "Kenya": ["Mombasa", "Kisumu"], "Ethiopia": ["Dire Dawa", "Gondar"],
    "Ecuador": ["Guayaquil", "Cuenca"], "Colombia": ["Medellín", "Cartagena"], "Chile": ["Valparaíso", "Concepción"], "Philippines": ["Cebu City", "Davao"],
    "Kyrgyzstan": ["Osh", "Karakol"], "Uzbekistan": ["Samarkand", "Bukhara"], "Libya": ["Benghazi", "Misrata"],
    "Iraq": ["Basra", "Mosul"], "Syria": ["Aleppo", "Homs"], "Poland": ["Kraków", "Gdańsk"], "Ukraine": ["Kharkiv", "Odesa"],
}
REGION_BREAKS = ["Afghanistan", "China", "Myanmar", "Iran", "Kazakhstan", "United Kingdom", "Egypt", "United States", "Australia"]

CURRENCIES = [
    ("Japan", "Yen"), ("China", "Renminbi (Yuan)"), ("India", "Indian Rupee"), ("Bangladesh", "Taka"), ("Bhutan", "Ngultrum"), ("Maldives", "Rufiyaa"),
    ("Afghanistan", "Afghani"), ("Myanmar", "Kyat"), ("Thailand", "Baht"), ("Malaysia", "Ringgit"), ("Indonesia", "Rupiah"), ("Vietnam", "Dong"),
    ("South Korea", "Won"), ("Russia", "Ruble"), ("United Kingdom", "Pound sterling"), ("United States", "US Dollar"), ("Germany", "Euro"),
    ("Switzerland", "Swiss Franc"), ("Saudi Arabia", "Riyal"), ("United Arab Emirates", "Dirham"), ("Kuwait", "Dinar"), ("Israel", "Shekel"),
    ("Turkey", "Lira"), ("South Africa", "Rand"), ("Nigeria", "Naira"), ("Kenya", "Shilling"), ("Brazil", "Real"), ("Mexico", "Peso"),
    ("Sweden", "Krona"), ("Poland", "Złoty"), ("Hungary", "Forint"), ("Ukraine", "Hryvnia"), ("Cambodia", "Riel"), ("Laos", "Kip"),
    ("Ghana", "Cedi"), ("Ethiopia", "Birr"), ("Mongolia", "Tögrög"), ("Nepal", "Nepalese Rupee"),
]

ELEMENTS = [  # (symbol, name)
    ("H", "Hydrogen"), ("He", "Helium"), ("Li", "Lithium"), ("Be", "Beryllium"), ("B", "Boron"), ("C", "Carbon"), ("N", "Nitrogen"), ("O", "Oxygen"),
    ("F", "Fluorine"), ("Ne", "Neon"), ("Na", "Sodium"), ("Mg", "Magnesium"), ("Al", "Aluminium"), ("Si", "Silicon"), ("P", "Phosphorus"),
    ("S", "Sulphur"), ("Cl", "Chlorine"), ("Ar", "Argon"), ("K", "Potassium"), ("Ca", "Calcium"), ("Fe", "Iron"), ("Cu", "Copper"), ("Ag", "Silver"),
    ("Au", "Gold"), ("Pb", "Lead"), ("Hg", "Mercury"), ("Sn", "Tin"), ("Sb", "Antimony"), ("W", "Tungsten"), ("Zn", "Zinc"), ("Br", "Bromine"),
    ("I", "Iodine"), ("U", "Uranium"), ("Ni", "Nickel"), ("Co", "Cobalt"), ("Mn", "Manganese"), ("Cr", "Chromium"), ("Pt", "Platinum"),
    ("Ra", "Radium"), ("Ba", "Barium"),
]
ATOMIC_FIRST20 = [e[1] for e in ELEMENTS[:20]]

SI_UNITS = [
    ("Force", "Newton"), ("Energy", "Joule"), ("Power", "Watt"), ("Pressure", "Pascal"), ("Frequency", "Hertz"), ("Electric charge", "Coulomb"),
    ("Electric potential difference", "Volt"), ("Electrical resistance", "Ohm"), ("Electric current", "Ampere"), ("Thermodynamic temperature", "Kelvin"),
    ("Luminous intensity", "Candela"), ("Amount of substance", "Mole"), ("Mass", "Kilogram"), ("Length", "Metre"), ("Time", "Second"),
    ("Magnetic flux", "Weber"), ("Capacitance", "Farad"), ("Inductance", "Henry"), ("Radioactivity (activity)", "Becquerel"),
]

INVENTIONS = [  # (invention, inventor)
    ("Telephone", "Alexander Graham Bell"), ("Electric light bulb (practical)", "Thomas Edison"), ("Radio (wireless telegraphy)", "Guglielmo Marconi"),
    ("Television (first working system)", "John Logie Baird"), ("Improved steam engine", "James Watt"), ("Aeroplane", "Wright brothers"),
    ("Printing press (movable type in Europe)", "Johannes Gutenberg"), ("Phonograph", "Thomas Edison"), ("Dynamite", "Alfred Nobel"),
    ("X-rays", "Wilhelm Röntgen"), ("Diesel engine", "Rudolf Diesel"), ("Miner's safety lamp", "Humphry Davy"), ("Morse code telegraph", "Samuel Morse"),
    ("Sewing machine", "Elias Howe"), ("Jet engine", "Frank Whittle"), ("Helicopter (practical)", "Igor Sikorsky"), ("Mercury thermometer", "Daniel Fahrenheit"),
    ("Barometer", "Evangelista Torricelli"), ("Electric battery", "Alessandro Volta"), ("Electric dynamo", "Michael Faraday"), ("Rabies vaccine", "Louis Pasteur"),
    ("Typewriter (commercially successful)", "Christopher Sholes"), ("Ball-point pen", "László Bíró"), ("Petrol-powered motor car", "Karl Benz"),
    ("Laser", "Theodore Maiman"), ("Hand-held mobile phone", "Martin Cooper"), ("Smallpox vaccine", "Edward Jenner"), ("Revolver", "Samuel Colt"),
]

INSTRUMENTS = [  # (instrument, what it measures/does)
    ("Barometer", "Atmospheric pressure"), ("Thermometer", "Temperature"), ("Hygrometer", "Humidity"), ("Anemometer", "Wind speed"),
    ("Seismograph", "Earthquake waves"), ("Ammeter", "Electric current"), ("Voltmeter", "Potential difference"), ("Odometer", "Distance travelled by a vehicle"),
    ("Speedometer", "Speed of a vehicle"), ("Altimeter", "Altitude"), ("Lactometer", "Purity (density) of milk"), ("Hydrometer", "Density of liquids"),
    ("Sphygmomanometer", "Blood pressure"), ("Rain gauge", "Rainfall"), ("Galvanometer", "Small electric currents"), ("Tachometer", "Rotational speed"),
]

DAYS = [  # (observance, date)
    ("International Women's Day", "8 March"), ("International Labour Day", "1 May"), ("World Health Day", "7 April"), ("World Population Day", "11 July"),
    ("International Literacy Day", "8 September"), ("World Teachers' Day", "5 October"), ("World Food Day", "16 October"), ("United Nations Day", "24 October"),
    ("Human Rights Day", "10 December"), ("World AIDS Day", "1 December"), ("International Day of Persons with Disabilities", "3 December"),
    ("International Anti-Corruption Day", "9 December"), ("World Tourism Day", "27 September"), ("World Press Freedom Day", "3 May"),
    ("World Book and Copyright Day", "23 April"), ("International Day of Yoga", "21 June"), ("World Refugee Day", "20 June"),
    ("International Day of Peace", "21 September"), ("World Mental Health Day", "10 October"), ("World Diabetes Day", "14 November"),
    ("World Tuberculosis Day", "24 March"), ("World Malaria Day", "25 April"), ("World Children's Day", "20 November"), ("World Cancer Day", "4 February"),
    ("International Mother Language Day", "21 February"), ("World Radio Day", "13 February"), ("World Wildlife Day", "3 March"),
    ("World Consumer Rights Day", "15 March"), ("World Meteorological Day", "23 March"), ("International Day of Forests", "21 March"),
    ("World Telecommunication and Information Society Day", "17 May"), ("World No Tobacco Day", "31 May"), ("World Oceans Day", "8 June"),
    ("International Youth Day", "12 August"), ("World Environment Day", "5 June"), ("Earth Day", "22 April"), ("World Water Day", "22 March"),
    ("World Wetlands Day", "2 February"), ("International Mountain Day", "11 December"), ("International Day for Biological Diversity", "22 May"),
]
NEPAL_DAYS = [
    ("Democracy Day (Prajatantra Diwas)", "7 Falgun"), ("Constitution Day", "3 Asoj"), ("Republic Day (Ganatantra Diwas)", "15 Jestha"),
    ("National Unity Day (Prithvi Jayanti)", "27 Poush"), ("Martyrs' Day", "16 Magh"), ("Civil Service Day", "7 Bhadra"), ("Loktantra Diwas", "11 Baishakh"),
]

ORGS = [  # (abbreviation, full name, headquarters)
    ("UNESCO", "United Nations Educational, Scientific and Cultural Organization", "Paris"), ("FAO", "Food and Agriculture Organization", "Rome"),
    ("WHO", "World Health Organization", "Geneva"), ("ILO", "International Labour Organization", "Geneva"), ("UNEP", "United Nations Environment Programme", "Nairobi"),
    ("IAEA", "International Atomic Energy Agency", "Vienna"), ("UNICEF", "United Nations Children's Fund", "New York"), ("UNDP", "United Nations Development Programme", "New York"),
    ("UNHCR", "United Nations High Commissioner for Refugees", "Geneva"), ("WFP", "World Food Programme", "Rome"), ("IFAD", "International Fund for Agricultural Development", "Rome"),
    ("UNIDO", "United Nations Industrial Development Organization", "Vienna"), ("WMO", "World Meteorological Organization", "Geneva"),
    ("ITU", "International Telecommunication Union", "Geneva"), ("UPU", "Universal Postal Union", "Bern"), ("ICAO", "International Civil Aviation Organization", "Montreal"),
    ("IMO", "International Maritime Organization", "London"), ("WIPO", "World Intellectual Property Organization", "Geneva"), ("WTO", "World Trade Organization", "Geneva"),
    ("IMF", "International Monetary Fund", "Washington, D.C."), ("ADB", "Asian Development Bank", "Manila"), ("ASEAN", "Association of Southeast Asian Nations", "Jakarta"),
    ("OPEC", "Organization of the Petroleum Exporting Countries", "Vienna"), ("NATO", "North Atlantic Treaty Organization", "Brussels"),
    ("SAARC", "South Asian Association for Regional Cooperation", "Kathmandu"), ("BIMSTEC", "Bay of Bengal Initiative for Multi-Sectoral Technical and Economic Cooperation", "Dhaka"),
    ("ICIMOD", "International Centre for Integrated Mountain Development", "Kathmandu"), ("ICJ", "International Court of Justice", "The Hague"),
    ("ICC", "International Criminal Court", "The Hague"), ("UNFPA", "United Nations Population Fund", "New York"),
]
NEPAL_ABBR = [
    ("CIAA", "Commission for the Investigation of Abuse of Authority"), ("NRB", "Nepal Rastra Bank"), ("NPC", "National Planning Commission"),
    ("SEBON", "Securities Board of Nepal"), ("NEPSE", "Nepal Stock Exchange"), ("NEA", "Nepal Electricity Authority"), ("NAST", "Nepal Academy of Science and Technology"),
    ("NARC", "Nepal Agricultural Research Council"), ("DNPWC", "Department of National Parks and Wildlife Conservation"), ("NTNC", "National Trust for Nature Conservation"),
    ("NHRC", "National Human Rights Commission"), ("NNRFC", "National Natural Resources and Fiscal Commission"), ("PSC", "Public Service Commission"),
    ("NSO", "National Statistics Office"), ("CAAN", "Civil Aviation Authority of Nepal"), ("NDRRMA", "National Disaster Risk Reduction and Management Authority"),
]

ARTICLES = [  # (article number, subject) – Constitution of Nepal 2072
    (1, "Constitution as the fundamental law"), (2, "Sovereignty and state authority"), (3, "Nation"), (4, "Nepal as a State"), (6, "Languages of the nation"),
    (7, "Official language"), (8, "National flag"), (9, "National symbols"), (16, "Right to live with dignity"), (17, "Right to freedom"),
    (18, "Right to equality"), (19, "Right to communication"), (20, "Rights relating to justice"), (21, "Rights of victims of crime"),
    (22, "Right against torture"), (23, "Right against preventive detention"), (24, "Right against untouchability and discrimination"),
    (25, "Right relating to property"), (26, "Right to freedom of religion"), (27, "Right to information"), (28, "Right to privacy"),
    (29, "Right against exploitation"), (30, "Right to clean environment"), (31, "Right relating to education"), (32, "Right to language and culture"),
    (33, "Right to employment"), (34, "Right to labour"), (35, "Right relating to health"), (36, "Right relating to food"), (37, "Right to housing"),
    (38, "Rights of women"), (39, "Rights of the child"), (40, "Rights of Dalits"), (41, "Rights of senior citizens"), (42, "Right to social justice"),
    (43, "Right to social security"), (44, "Rights of consumers"), (45, "Right against exile"), (46, "Right to constitutional remedies"),
    (47, "Implementation of fundamental rights"), (48, "Duties of citizens"), (50, "Directive principles"), (51, "Policies of the State"),
    (61, "President"), (66, "Functions, duties and powers of the President"), (75, "Executive power"), (76, "Constitution of the Council of Ministers"),
    (83, "Federal Parliament"), (84, "House of Representatives"), (86, "National Assembly"), (128, "Supreme Court"), (153, "Judicial Council"),
    (157, "Attorney General"), (238, "Commission for the Investigation of Abuse of Authority"), (240, "Auditor General"), (242, "Public Service Commission"),
    (245, "Election Commission"), (248, "National Human Rights Commission"), (250, "National Natural Resources and Fiscal Commission"),
    (252, "National Women Commission"), (255, "National Dalit Commission"), (258, "National Inclusion Commission"),
    (261, "Indigenous Nationalities Commission"), (262, "Madhesi Commission"), (263, "Tharu Commission"), (264, "Muslim Commission"),
    (266, "National Security Council"), (267, "Nepal Army"), (273, "State of emergency"), (274, "Amendment of the Constitution"),
    (284, "Constitutional Council"), (287, "Language Commission"),
]

NATIONAL_PARKS = [  # (park, main district, year established as national park)
    ("Chitwan National Park", "Chitwan", 1973), ("Langtang National Park", "Rasuwa", 1976), ("Rara National Park", "Mugu", 1976),
    ("Sagarmatha National Park", "Solukhumbu", 1976), ("Shey Phoksundo National Park", "Dolpa", 1984), ("Bardiya National Park", "Bardiya", 1988),
    ("Makalu Barun National Park", "Sankhuwasabha", 1991), ("Shivapuri Nagarjun National Park", "Kathmandu", 2002), ("Banke National Park", "Banke", 2010),
    ("Shuklaphanta National Park", "Kanchanpur", 2017), ("Parsa National Park", "Parsa", 2017),
]

ECON_TERMS = [  # (term, definition)
    ("Inflation", "A sustained rise in the general price level"), ("Deflation", "A sustained fall in the general price level"),
    ("Stagflation", "High inflation combined with stagnant growth and unemployment"), ("Recession", "A significant decline in economic activity lasting months"),
    ("Fiscal policy", "Government decisions on taxation and public spending"), ("Monetary policy", "Central bank management of money supply and interest rates"),
    ("Trade deficit", "Imports of goods exceeding exports"), ("Remittance", "Money sent home by people working abroad"),
    ("Direct tax", "A tax paid directly by the person on whom it is levied, such as income tax"), ("Indirect tax", "A tax collected through the price of goods and services, such as VAT"),
    ("Gross Domestic Product", "Market value of all final goods and services produced within a country in a year"),
    ("Per capita income", "National income divided by the population"), ("Devaluation", "An official reduction in the value of a country's currency"),
    ("Foreign direct investment", "Investment by a foreign entity to own or control a business in another country"),
    ("Subsidy", "Financial support given by the government to lower the cost of a good or service"), ("Budget deficit", "Government expenditure exceeding revenue"),
    ("Progressive tax", "A tax whose rate rises as income rises"), ("Microfinance", "Small loans and financial services for low-income people"),
    ("Gini coefficient", "A measure of income inequality"), ("Human Development Index", "A composite index of life expectancy, education and income"),
    ("Balance of payments", "Record of all economic transactions between a country and the rest of the world"), ("Public debt", "Money owed by the government"),
    ("Liquidity", "The ease with which an asset can be converted into cash"), ("Opportunity cost", "The value of the next best alternative given up"),
]

LITERATURE = [  # (work, author)
    ("Muna Madan", "Laxmi Prasad Devkota"), ("Shakuntala", "Laxmi Prasad Devkota"), ("Sulochana", "Laxmi Prasad Devkota"), ("Bhanubhakta Ramayan", "Bhanubhakta Acharya"),
    ("Ritu Bichar", "Lekhnath Paudyal"), ("Tarun Tapasi", "Lekhnath Paudyal"), ("Seto Bagh", "Diamond Shumsher Rana"), ("Shirishko Phool", "Parijat"),
    ("Basain", "Lil Bahadur Chhetri"), ("Ghumne Mechmathi Andho Manchhe", "Bhupi Sherchan"), ("Palpasa Café", "Narayan Wagle"), ("Karnali Blues", "Buddhisagar"),
    ("Seto Dharti", "Amar Neupane"), ("Radha", "Krishna Dharabasi"), ("Prem Pinda", "Balkrishna Sama"), ("Mukunda Indira", "Balkrishna Sama"),
    ("Sumnima", "B.P. Koirala"), ("Narendra Dai", "B.P. Koirala"), ("Teen Ghumti", "B.P. Koirala"), ("Rupmati", "Rudraraj Pandey"),
    ("Jhola", "Krishna Dharabasi"), ("Aaja Ramita Chha", "Indra Bahadur Rai"), ("Chhapamarko Chhoro", "Mahesh Bikram Shah"),
]

WORLD_EVENTS = [  # (event, year AD)
    ("Magna Carta sealed", 1215), ("Columbus reached the Americas", 1492), ("Glorious Revolution in England", 1688), ("Battle of Plassey", 1757),
    ("American Declaration of Independence", 1776), ("French Revolution began", 1789), ("Indian Rebellion (Sepoy Mutiny)", 1857),
    ("Kingdom of Italy proclaimed", 1861), ("Meiji Restoration in Japan", 1868), ("Unification of Germany", 1871), ("Xinhai Revolution in China", 1911),
    ("First World War began", 1914), ("Russian Revolution", 1917), ("Treaty of Versailles signed", 1919), ("League of Nations founded", 1920),
    ("Gandhi's Salt (Dandi) March", 1930), ("Second World War began", 1939), ("United Nations founded", 1945), ("Independence of India", 1947),
    ("People's Republic of China proclaimed", 1949), ("Korean War began", 1950), ("Cuban Revolution", 1959), ("First human landing on the Moon", 1969),
    ("Independence of Bangladesh", 1971), ("End of the Vietnam War", 1975), ("Fall of the Berlin Wall", 1989), ("Dissolution of the Soviet Union", 1991),
    ("September 11 attacks in the USA", 2001),
]
NEPAL_EVENTS = [  # (event, year BS)
    ("Kot Massacre", 1903), ("First Muluki Ain promulgated", 1910), ("End of Rana rule", 2007), ("First general election", 2015),
    ("Royal takeover by King Mahendra", 2017), ("National referendum", 2037), ("First People's Movement", 2046), ("Constitution of the Kingdom of Nepal promulgated", 2047),
    ("Start of the Maoist armed conflict", 2052), ("Royal palace massacre", 2058), ("Comprehensive Peace Accord", 2063), ("Declaration of the republic", 2065),
    ("Second Constituent Assembly election", 2070), ("Promulgation of the Constitution of Nepal", 2072),
]


class Gen:
    def __init__(self):
        self.rng = random.Random("parta-tables")
        self.out, self.seen = [], set()

    def add(self, unit, topic, q, c, d, e, src, level=1, fmt="mcq", table=None, difficulty=None):
        key = norm(q) + "|" + "|".join(sorted(norm(x) for x in [c, *d])) + norm(str(table or ""))
        if key in self.seen or len({c, *d}) < 4:
            return
        self.seen.add(key)
        diff = difficulty or ("hard" if level == 2 else "medium")
        self.out.append(make_q(f"A-T-{len(self.out) + 1:05d}", unit, q, c, list(d), e, rng=self.rng, level=level, fmt=fmt,
                               topic=topic, source=src, status="generated", table=table, difficulty=diff))

    def pick(self, pool, k, exclude):
        pool = [x for x in dict.fromkeys(pool) if x not in exclude]
        return self.rng.sample(pool, k)

    def match(self, unit, topic, title, pairs, src):
        rng = self.rng
        perm = list(range(4))
        while perm == list(range(4)):
            rng.shuffle(perm)
        shown = [pairs[i][1] for i in perm]
        correct = [perm.index(i) + 1 for i in range(4)]
        code = lambda c: ", ".join(f"{'abcd'[i]}-{c[i]}" for i in range(4))
        wrong = rng.sample(sorted(code(list(p)) for p in itertools.permutations(range(1, 5)) if list(p) != correct), 3)
        table = {"kind": "match", "head": ["Group I", "Group II"], "rows": [[f"{'abcd'[i]}) {pairs[i][0]}", f"{i + 1}. {shown[i]}"] for i in range(4)]}
        expl = "; ".join(f"{a} – {b}" for a, b in pairs) + f". Correct code: {code(correct)}."
        self.add(unit, topic, f"{title} Choose the correct code.", code(correct), wrong, expl, src, level=2, fmt="match", table=table)

    def order(self, unit, topic, ask, items, expl, src):
        rng = self.rng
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
        self.add(unit, topic, f"{ask}\n{body}", seq(correct), sorted(wrong), expl, src, level=2, fmt="order")


def build():
    g = Gen()
    rng = g.rng
    # ---- districts and provinces (A1.1)
    d2p = {d: p for p, ds in PROVINCES.items() for d in ds}
    provs = list(PROVINCES)
    src = "Ministry of Federal Affairs and General Administration"
    for d, p in d2p.items():
        near = NEIGHBOURS[p] + [x for x in provs if x != p and x not in NEIGHBOURS[p]]
        g.add("A1.1", "Districts and provinces", f"{d} district lies in which province?", f"{p} Province",
              [f"{x} Province" for x in near[:3]], f"{d} is one of the {len(PROVINCES[p])} districts of {p} Province.", src)
    for p, ds in PROVINCES.items():
        g.add("A1.1", "Districts and provinces", f"How many districts are there in {p} Province?", str(len(ds)),
              [str(x) for x in g.pick(range(7, 16), 3, {len(ds)})], f"{p} Province has {len(ds)} districts.", src)
        g.add("A1.1", "Districts and provinces", f"What is the capital of {p} Province?", CAPITALS_NP[p],
              g.pick(CAPITALS_NP.values(), 3, {CAPITALS_NP[p]}), f"The capital of {p} Province is {CAPITALS_NP[p]}.", "Provincial governments")
        for _ in range(18):  # odd one out (Level II)
            inside = rng.sample(ds, 3)
            other_p = rng.choice(NEIGHBOURS[p])  # odd district comes from a bordering province
            odd = rng.choice(PROVINCES[other_p])
            g.add("A1.1", "Districts and provinces", f"Which of the following districts does NOT lie in {p} Province?", odd, inside,
                  f"{odd} lies in {other_p} Province; the others are in {p} Province.", src, level=2, fmt="odd")
    for _ in range(45):
        ps = rng.sample(provs, 4)
        g.match("A1.1", "Districts and provinces", "Match the district with its province.", [(rng.choice(PROVINCES[p]), f"{p} Province") for p in ps], src)
    # ---- world capitals (A1.1)
    caps = dict(WORLD_CAPITALS)
    region, r = {}, -1
    for c, _ in WORLD_CAPITALS:
        if c in REGION_BREAKS:
            r += 1
        region[c] = r
    for c, cap in WORLD_CAPITALS:
        same = [caps[x] for x in caps if region[x] == region[c] and x != c]
        traps = CAPITAL_TRAPS.get(c, [])
        d = (traps + rng.sample(same, min(len(same), 3)))[:3]
        if len(d) < 3:
            d += g.pick(caps.values(), 3 - len(d), {cap, *d})
        g.add("A1.1", "World capitals", f"What is the capital of {c}?", cap, d,
              f"{cap} is the capital of {c}." + (f" {traps[0]} is larger or better known but is not the capital." if traps else ""),
              "World atlas", difficulty="hard" if traps else "medium")
        neigh = [x for x in caps if region[x] == region[c] and x != c]
        g.add("A1.1", "World capitals", f"{cap} is the capital of which country?", c,
              rng.sample(neigh, 3) if len(neigh) >= 3 else g.pick(caps.keys(), 3, {c}), f"{cap} is the capital of {c}.", "World atlas")
    for _ in range(40):
        g.match("A1.1", "World capitals", "Match the country with its capital.", rng.sample(WORLD_CAPITALS, 4), "World atlas")
    # ---- currencies (A1.4)
    cur = dict(CURRENCIES)
    for c, m in CURRENCIES:
        g.add("A1.4", "Currencies", f"What is the currency of {c}?", m, g.pick(cur.values(), 3, {m}), f"The currency of {c} is the {m}.", "Central bank websites")
    for _ in range(20):
        g.match("A1.4", "Currencies", "Match the country with its currency.", rng.sample(CURRENCIES, 4), "Central bank websites")
    # ---- economic terms (A1.4)
    for t, dfn in ECON_TERMS:
        g.add("A1.4", "Economic concepts", f"Which term best describes: '{dfn}'?", t, g.pick([x[0] for x in ECON_TERMS], 3, {t}), f"{t}: {dfn.lower()}.", "Economics")
    # ---- elements (A1.6)
    for sym, name in ELEMENTS:
        alike = [e[0] for e in ELEMENTS if e[0] != sym and (e[0][0] in (sym[0], name[0]) or e[1][0] == name[0])]
        d = rng.sample(alike, min(3, len(alike)))
        d += g.pick([e[0] for e in ELEMENTS], 3 - len(d), {sym, *d})
        g.add("A1.6", "Chemical elements", f"What is the chemical symbol of {name}?", sym, d,
              f"The symbol of {name} is {sym}" + (" (from its Latin name)." if sym[0] != name[0] else "."), "Periodic table",
              difficulty="hard" if sym[0] != name[0] else "medium")
        g.add("A1.6", "Chemical elements", f"Which element has the chemical symbol '{sym}'?", name, g.pick([e[1] for e in ELEMENTS], 3, {name}), f"{sym} is the symbol of {name}.", "Periodic table")
    for i, name in enumerate(ATOMIC_FIRST20, 1):
        g.add("A1.6", "Chemical elements", f"What is the atomic number of {name}?", str(i), [str(x) for x in g.pick(range(1, 27), 3, {i})], f"{name} has atomic number {i}.", "Periodic table")
    for _ in range(20):
        g.match("A1.6", "Chemical elements", "Match the element with its symbol.", [(n, s) for s, n in rng.sample(ELEMENTS, 4)], "Periodic table")
    # ---- SI units, inventions, instruments (A1.6)
    for qty, unit in SI_UNITS:
        g.add("A1.6", "SI units", f"What is the SI unit of {qty.lower()}?", unit, g.pick([u for _, u in SI_UNITS], 3, {unit}), f"The SI unit of {qty.lower()} is the {unit.lower()}.", "SI units")
        g.add("A1.6", "SI units", f"The {unit.lower()} is the SI unit of:", qty.lower(), g.pick([q.lower() for q, _ in SI_UNITS], 3, {qty.lower()}), f"The {unit.lower()} measures {qty.lower()}.", "SI units")
    inv = dict(INVENTIONS)
    for thing, who in INVENTIONS:
        g.add("A1.6", "Inventions", f"Who is credited with the invention/discovery of the {thing.lower()}?", who, g.pick(inv.values(), 3, {who}),
              f"The {thing.lower()} is credited to {who}.", "History of science")
    for _ in range(20):
        g.match("A1.6", "Inventions", "Match the invention with its inventor.", rng.sample(INVENTIONS, 4), "History of science")
    for ins, what in INSTRUMENTS:
        g.add("A1.6", "Instruments", f"A {ins.lower()} is used to measure:", what.lower(), g.pick([w.lower() for _, w in INSTRUMENTS], 3, {what.lower()}), f"A {ins.lower()} measures {what.lower()}.", "Basic science")
        g.add("A1.6", "Instruments", f"Which instrument is used to measure {what.lower()}?", ins, g.pick([i for i, _ in INSTRUMENTS], 3, {ins}), f"{what} is measured with a {ins.lower()}.", "Basic science")
    for _ in range(15):
        g.match("A1.6", "Instruments", "Match the instrument with what it measures.", rng.sample(INSTRUMENTS, 4), "Basic science")
    # ---- observance days (A1.5 environment days already exist; others -> A1.7 / Nepal days -> A1.2)
    env = {"World Environment Day", "Earth Day", "World Water Day", "World Wetlands Day", "International Mountain Day",
           "International Day for Biological Diversity", "International Day of Forests", "World Wildlife Day", "World Oceans Day", "World Meteorological Day"}
    dd = dict(DAYS)
    for day, date in DAYS:
        unit = "A1.5" if day in env else "A1.7"
        g.add(unit, "Observance days", f"On which date is {day} observed?", date, g.pick(dd.values(), 3, {date}), f"{day} is observed on {date}.", "UN observances")
        g.add(unit, "Observance days", f"Which day is observed internationally on {date}?", day, g.pick(dd.keys(), 3, {day}), f"{date} is {day}.", "UN observances")
    for _ in range(30):
        g.match("A1.7", "Observance days", "Match the observance with its date.", rng.sample(DAYS, 4), "UN observances")
    nd = dict(NEPAL_DAYS)
    for day, date in NEPAL_DAYS:
        g.add("A1.2", "National days", f"On which date (BS) is {day} observed in Nepal?", date, g.pick(nd.values(), 3, {date}), f"{day} is observed on {date}.", "Government of Nepal calendar")
    # ---- organisations (A1.7)
    for ab, full, hq in ORGS:
        g.add("A1.7", "International organisations", f"Which abbreviation stands for '{full}'?", ab, g.pick([o[0] for o in ORGS], 3, {ab}), f"{ab} = {full}.", "Official websites")
        g.add("A1.7", "International organisations", f"Where is the headquarters of {full} ({ab})?", hq, g.pick({o[2] for o in ORGS}, 3, {hq}), f"{ab} is headquartered in {hq}.", "Official websites")
    for _ in range(30):
        sample = []
        hqs = set()
        for o in rng.sample(ORGS, len(ORGS)):
            if o[2] not in hqs:
                sample.append(o)
                hqs.add(o[2])
            if len(sample) == 4:
                break
        g.match("A1.7", "International organisations", "Match the organisation with its headquarters.", [(o[0], o[2]) for o in sample], "Official websites")
    for ab, full in NEPAL_ABBR:
        g.add("A1.3", "Institutions of Nepal", f"Which abbreviation stands for '{full}'?", ab, g.pick([o[0] for o in NEPAL_ABBR], 3, {ab}), f"{ab} = {full}.", "Official websites")
    # ---- constitution articles (A1.3)
    arts = dict(ARTICLES)
    for n, subj in ARTICLES:
        g.add("A1.3", "Constitution articles", f"Article {n} of the Constitution of Nepal deals with:", subj, g.pick(arts.values(), 3, {subj}), f"Article {n}: {subj}.", C)
        near = [x for x in arts if x != n and abs(x - n) <= 12] or [x for x in arts if x != n]
        dist = rng.sample(near, min(3, len(near)))
        while len(dist) < 3:
            dist.append(rng.choice([x for x in arts if x not in dist and x != n]))
        g.add("A1.3", "Constitution articles", f"Which article of the Constitution of Nepal deals with: {subj}?", f"Article {n}",
              [f"Article {x}" for x in dist], f"Article {n}: {subj}.", C)
    for _ in range(60):
        g.match("A1.3", "Constitution articles", "Match the article of the Constitution of Nepal with its subject.", [(f"Article {n}", s) for n, s in rng.sample(ARTICLES, 4)], C)
    # ---- national parks (A1.5)
    npd = {p: d for p, d, _ in NATIONAL_PARKS}
    for park, dist_, year in NATIONAL_PARKS:
        g.add("A1.5", "Protected areas", f"{park} lies mainly in which district?", dist_, g.pick(npd.values(), 3, {dist_}), f"{park} lies mainly in {dist_}.", "DNPWC")
        g.add("A1.5", "Protected areas", f"In which year was {park} established (as a national park)?", str(year),
              [str(y) for y in g.pick([1973, 1976, 1984, 1988, 1991, 2002, 2010, 2017, 1980, 1995, 2005], 3, {year})], f"{park}: {year}.", "DNPWC")
    for _ in range(15):
        g.match("A1.5", "Protected areas", "Match the national park with its main district.", [(p, d) for p, d, _ in rng.sample(NATIONAL_PARKS, 4)], "DNPWC")
    for _ in range(8):
        ps = rng.sample(NATIONAL_PARKS, 4)
        if len({y for *_, y in ps}) == 4:
            g.order("A1.5", "Protected areas", "Arrange the national parks by year of establishment (earliest first).",
                    [p for p, *_ in sorted(ps, key=lambda x: x[2])], " → ".join(f"{p} ({y})" for p, _, y in sorted(ps, key=lambda x: x[2])) + ".", "DNPWC")
    # ---- literature (A1.2)
    lit = dict(LITERATURE)
    for work, author in LITERATURE:
        g.add("A1.2", "Nepali literature", f"Who wrote '{work}'?", author, g.pick(set(lit.values()), 3, {author}), f"'{work}' was written by {author}.", "Nepali literature")
    for _ in range(25):
        sample, authors = [], set()
        for w, a in rng.sample(LITERATURE, len(LITERATURE)):
            if a not in authors:
                sample.append((w, a))
                authors.add(a)
            if len(sample) == 4:
                break
        g.match("A1.2", "Nepali literature", "Match the literary work with its author.", sample, "Nepali literature")
    # ---- events and chronology (A1.2)
    wy = dict(WORLD_EVENTS)
    for ev, y in WORLD_EVENTS:
        g.add("A1.2", "World history", f"In which year did this happen: {ev}?", str(y), [str(y + k) for k in rng.sample([-12, -9, -6, -4, -2, 2, 3, 5, 8, 11], 3)],
              f"{ev}: {y}.", "World history", difficulty="hard")
    for _ in range(90):
        evs = rng.sample(WORLD_EVENTS, 4)
        if len({y for _, y in evs}) == 4:
            s = sorted(evs, key=lambda x: x[1])
            g.order("A1.2", "World history", "Arrange the events in chronological order (earliest first).", [e for e, _ in s], " → ".join(f"{e} ({y})" for e, y in s) + ".", "World history")
    ny = dict(NEPAL_EVENTS)
    for ev, y in NEPAL_EVENTS:
        g.add("A1.2", "Nepal history", f"In which year (BS) did this happen: {ev}?", f"{y} BS", [f"{y + k} BS" for k in rng.sample([-5, -3, -2, -1, 1, 2, 3, 4], 3)],
              f"{ev}: {y} BS.", "History of Nepal", difficulty="hard")
    for _ in range(70):
        evs = rng.sample(NEPAL_EVENTS, 4)
        s = sorted(evs, key=lambda x: x[1])
        g.order("A1.2", "Nepal history", "Arrange the events of Nepal's history in chronological order (earliest first).", [e for e, _ in s],
                " → ".join(f"{e} ({y} BS)" for e, y in s) + ".", "History of Nepal")

    # ---- Level II statement pairs built from every table (truth decided per statement)
    ST_EN = ["Both 1 and 2 are correct", "Only 1 is correct", "Only 2 is correct", "Neither 1 nor 2 is correct"]
    d2p_near = lambda p: NEIGHBOURS[p]
    fact_sets = [
        ("A1.1", "Districts and provinces", src, [(d, p) for d, p in d2p.items()],
         lambda a, b: f"{a} district lies in {b} Province.", lambda a, b: rng.choice(d2p_near(b))),
        ("A1.1", "World capitals", "World atlas", WORLD_CAPITALS,
         lambda a, b: f"The capital of {a} is {b}.", lambda a, b: (CAPITAL_TRAPS.get(a) or [rng.choice([x for x in caps.values() if x != b])])[0]),
        ("A1.3", "Constitution articles", C, ARTICLES,
         lambda a, b: f"Article {a} of the Constitution deals with: {b.lower()}.",
         lambda a, b: arts[min((x for x in arts if x != a), key=lambda x: (abs(x - a), rng.random()))]),
        ("A1.7", "International organisations", "Official websites", [(o[0], o[2]) for o in ORGS],
         lambda a, b: f"The headquarters of {a} is in {b}.", lambda a, b: rng.choice([o[2] for o in ORGS if o[2] != b])),
        ("A1.6", "Inventions", "History of science", INVENTIONS,
         lambda a, b: f"The {a.lower()} is credited to {b}.", lambda a, b: rng.choice([w for _, w in INVENTIONS if w != b])),
        ("A1.6", "Chemical elements", "Periodic table", [(n, sym) for sym, n in ELEMENTS],
         lambda a, b: f"The chemical symbol of {a} is {b}.", lambda a, b: rng.choice([e[0] for e in ELEMENTS if e[0] != b and (e[0][0] == b[0] or e[1][0] == a[0])] or [e[0] for e in ELEMENTS if e[0] != b])),
        ("A1.7", "Observance days", "UN observances", DAYS,
         lambda a, b: f"{a} is observed on {b}.", lambda a, b: rng.choice([d for _, d in DAYS if d != b])),
        ("A1.2", "Nepali literature", "Nepali literature", LITERATURE,
         lambda a, b: f"'{a}' was written by {b}.", lambda a, b: rng.choice([x for x in set(lit.values()) if x != b])),
        ("A1.2", "World history", "World history", WORLD_EVENTS,
         lambda a, b: f"The year of this event — {a} — was {b}.", lambda a, b: b + rng.choice([-7, -4, -3, -2, 2, 3, 5, 9])),
        ("A1.2", "Nepal history", "History of Nepal", NEPAL_EVENTS,
         lambda a, b: f"The year of this event — {a} — was {b} BS.", lambda a, b: b + rng.choice([-3, -2, -1, 1, 2, 4])),
        ("A1.5", "Protected areas", "DNPWC", [(pk, d) for pk, d, _ in NATIONAL_PARKS],
         lambda a, b: f"{a} lies mainly in {b} district.", lambda a, b: rng.choice([d for _, d, _ in NATIONAL_PARKS if d != b])),
        ("A1.6", "Instruments", "Basic science", INSTRUMENTS,
         lambda a, b: f"A {a.lower()} measures {b.lower()}.", lambda a, b: rng.choice([w for _, w in INSTRUMENTS if w != b])),
        ("A1.4", "Currencies", "Central bank websites", CURRENCIES,
         lambda a, b: f"The currency of {a} is the {b}.", lambda a, b: rng.choice([m for _, m in CURRENCIES if m != b])),
    ]
    quota = {"Districts and provinces": 150, "World capitals": 130, "Constitution articles": 170, "International organisations": 80, "Inventions": 70,
             "Chemical elements": 60, "Observance days": 90, "Nepali literature": 60, "World history": 110, "Nepal history": 70,
             "Protected areas": 30, "Instruments": 40, "Currencies": 50}
    for unit, topic, srcx, facts, say, wrong in fact_sets:
        made = 0
        for _ in range(quota[topic] * 4):
            if made >= quota[topic]:
                break
            (a1, b1), (a2, b2) = rng.sample(facts, 2)
            t1, t2 = rng.random() < 0.5, rng.random() < 0.5
            s1 = say(a1, b1) if t1 else say(a1, wrong(a1, b1))
            s2 = say(a2, b2) if t2 else say(a2, wrong(a2, b2))
            if (not t1 and s1 == say(a1, b1)) or (not t2 and s2 == say(a2, b2)):
                continue
            idx = {(True, True): 0, (True, False): 1, (False, True): 2, (False, False): 3}[(t1, t2)]
            expl = f"Statement 1 is {'correct' if t1 else 'incorrect'}: {say(a1, b1)} Statement 2 is {'correct' if t2 else 'incorrect'}: {say(a2, b2)}"
            before = len(g.out)
            g.add(unit, topic, f"Consider the following statements:\n1. {s1}\n2. {s2}\nWhich of the statements given above is/are correct?",
                  ST_EN[idx], [x for i, x in enumerate(ST_EN) if i != idx], expl, srcx, level=2, fmt="statements", difficulty="hard")
            made += len(g.out) > before
    return g.out


if __name__ == "__main__":
    import collections
    qs = build()
    dump_json(CONTENT / "generated" / "A-tables.json", {"generator": "generators/parta_tables.py", "questions": qs})
    print(len(qs), dict(collections.Counter(q["unit"] for q in qs)), "level2:", sum(q["level"] == 2 for q in qs))
