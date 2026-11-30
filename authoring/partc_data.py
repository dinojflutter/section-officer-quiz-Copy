"""Part C (English Language Competence) source data. Compiled by authoring/partc_compile.py."""

# (word, synonym, antonym, cluster) – distractors are never drawn from the same cluster
VOCAB = [
    ("abandon", "desert", "retain", "leave"), ("abundant", "plentiful", "scarce", "much"), ("accelerate", "quicken", "decelerate", "speed"),
    ("accurate", "precise", "erroneous", "correct"), ("adversity", "misfortune", "prosperity", "luck"), ("affluent", "wealthy", "impoverished", "rich"),
    ("amiable", "friendly", "hostile", "kind"), ("ancient", "archaic", "modern", "old"), ("apparent", "evident", "obscure", "clear"),
    ("arrogant", "haughty", "humble", "proud"), ("benevolent", "charitable", "malevolent", "kind"), ("brave", "courageous", "cowardly", "brave"),
    ("brief", "concise", "lengthy", "short"), ("candid", "frank", "deceitful", "honest"), ("cautious", "careful", "reckless", "care"),
    ("conceal", "hide", "reveal", "hide"), ("condemn", "denounce", "praise", "praise"), ("confident", "assured", "diffident", "sure"),
    ("consent", "agreement", "refusal", "agree"), ("contract", "shrink", "expand", "size"), ("courteous", "polite", "rude", "polite"),
    ("dawn", "daybreak", "dusk", "time"), ("decline", "decrease", "increase", "less"), ("diligent", "industrious", "lazy", "work"),
    ("diminish", "lessen", "augment", "less"), ("durable", "lasting", "fragile", "last"), ("eager", "keen", "reluctant", "want"),
    ("elegant", "graceful", "clumsy", "grace"), ("eminent", "distinguished", "unknown", "fame"), ("encourage", "inspire", "discourage", "support"),
    ("enormous", "huge", "tiny", "big"), ("feeble", "weak", "strong", "strong"), ("fertile", "fruitful", "barren", "fertile"),
    ("frugal", "thrifty", "extravagant", "money"), ("genuine", "authentic", "fake", "real"), ("gradual", "steady", "abrupt", "slow"),
    ("hasty", "hurried", "deliberate", "speed"), ("hinder", "obstruct", "facilitate", "block"), ("honest", "truthful", "dishonest", "honest"),
    ("immense", "vast", "minute", "big"), ("imitate", "copy", "originate", "copy"), ("inferior", "lesser", "superior", "rank"),
    ("innocent", "guiltless", "guilty", "innocent"), ("jubilant", "joyful", "dejected", "happy"), ("lenient", "tolerant", "strict", "strict"),
    ("liberty", "freedom", "captivity", "free"), ("loyal", "faithful", "treacherous", "loyal"), ("meagre", "scanty", "abundant", "much"),
    ("mitigate", "alleviate", "aggravate", "ease"), ("modest", "unassuming", "boastful", "proud"), ("negligent", "careless", "attentive", "care"),
    ("novice", "beginner", "expert", "skill"), ("obedient", "dutiful", "defiant", "obey"), ("obstinate", "stubborn", "flexible", "flex"),
    ("optimistic", "hopeful", "pessimistic", "hope"), ("ordinary", "common", "extraordinary", "common"), ("permanent", "enduring", "temporary", "last"),
    ("placid", "calm", "agitated", "calm"), ("prohibit", "forbid", "permit", "allow"), ("prudent", "wise", "foolish", "wise"),
    ("punctual", "timely", "tardy", "time"), ("rare", "infrequent", "frequent", "common"), ("robust", "sturdy", "frail", "strong"),
    ("rigid", "stiff", "pliable", "flex"), ("sincere", "earnest", "insincere", "honest"), ("slender", "slim", "stout", "thin"),
    ("solitary", "lonely", "sociable", "alone"), ("spacious", "roomy", "cramped", "big"), ("sporadic", "occasional", "constant", "freq"),
    ("tranquil", "peaceful", "turbulent", "calm"), ("trivial", "insignificant", "significant", "important"), ("vague", "unclear", "explicit", "clear"),
    ("valiant", "heroic", "timid", "brave"), ("vanish", "disappear", "appear", "appear"), ("verbose", "wordy", "concise", "short"),
    ("vigilant", "watchful", "heedless", "care"), ("vital", "essential", "unimportant", "important"), ("wicked", "evil", "virtuous", "good"),
    ("zeal", "enthusiasm", "apathy", "want"), ("abolish", "eliminate", "establish", "end"), ("absurd", "ridiculous", "sensible", "sense"),
    ("accumulate", "gather", "disperse", "collect"), ("acquire", "obtain", "lose", "get"), ("admire", "esteem", "despise", "like"),
    ("advance", "progress", "retreat", "move"), ("anxious", "worried", "composed", "calm"), ("artificial", "synthetic", "natural", "real"),
    ("barbarous", "savage", "civilised", "cruel"), ("bold", "daring", "meek", "brave"), ("capable", "competent", "incompetent", "skill"),
    ("cease", "stop", "continue", "end"), ("compassion", "sympathy", "cruelty", "kind"), ("complex", "complicated", "simple", "hard"),
    ("comply", "obey", "defy", "obey"), ("contempt", "scorn", "respect", "like"), ("cordial", "warm", "unfriendly", "kind"),
    ("deny", "reject", "admit", "agree"), ("dense", "thick", "sparse", "much"), ("derogatory", "disparaging", "complimentary", "praise"),
    ("detest", "loathe", "adore", "like"), ("dismal", "gloomy", "cheerful", "happy"), ("docile", "submissive", "unruly", "obey"),
    ("dynamic", "energetic", "static", "energy"), ("eloquent", "articulate", "inarticulate", "speak"), ("emancipate", "liberate", "enslave", "free"),
    ("endorse", "approve", "oppose", "agree"), ("ephemeral", "transient", "eternal", "last"), ("exonerate", "acquit", "convict", "innocent"),
    ("fallacy", "misconception", "truth", "correct"), ("famine", "starvation", "plenty", "much"), ("futile", "vain", "worthwhile", "use"),
    ("generous", "liberal", "stingy", "money"), ("grave", "serious", "light-hearted", "serious"), ("harmony", "accord", "discord", "agree"),
    ("hazardous", "dangerous", "safe", "danger"), ("humane", "merciful", "brutal", "kind"), ("hypocrisy", "pretence", "sincerity", "honest"),
    ("illiterate", "uneducated", "literate", "edu"), ("immaculate", "spotless", "soiled", "clean"), ("impartial", "unbiased", "prejudiced", "fair"),
    ("inevitable", "unavoidable", "avoidable", "sure"), ("integrity", "uprightness", "corruption", "honest"), ("intrepid", "fearless", "fearful", "brave"),
    ("lethargic", "sluggish", "energetic", "energy"), ("lucid", "intelligible", "confusing", "clear"), ("malicious", "spiteful", "benign", "good"),
    ("meticulous", "thorough", "slipshod", "care"), ("mock", "ridicule", "flatter", "praise"), ("mundane", "commonplace", "exceptional", "common"),
    ("notorious", "infamous", "reputable", "fame"), ("obsolete", "outdated", "current", "old"), ("opaque", "cloudy", "transparent", "clear"),
    ("opulent", "luxurious", "squalid", "rich"), ("pacify", "appease", "provoke", "calm"), ("paucity", "scarcity", "abundance", "much"),
    ("perilous", "risky", "secure", "danger"), ("persuade", "convince", "dissuade", "support"), ("pious", "devout", "impious", "religion"),
    ("precarious", "unstable", "stable", "danger"), ("profound", "deep", "shallow", "deep"), ("rational", "logical", "irrational", "sense"),
    ("rebellious", "insubordinate", "obedient", "obey"), ("remote", "distant", "nearby", "far"), ("renowned", "celebrated", "obscure", "fame"),
    ("resolute", "determined", "irresolute", "sure"), ("shrewd", "astute", "naive", "wise"), ("superficial", "cursory", "thorough", "deep"),
    ("tedious", "monotonous", "exciting", "bore"), ("tenacious", "persistent", "yielding", "flex"), ("thrive", "flourish", "wither", "grow"),
    ("unanimous", "undivided", "divided", "agree"), ("urban", "metropolitan", "rural", "place"), ("vacant", "empty", "occupied", "empty"),
    ("venerate", "revere", "dishonour", "like"), ("vulnerable", "defenceless", "protected", "danger"), ("wane", "dwindle", "wax", "less"),
    ("wholesome", "healthy", "harmful", "health"), ("yield", "surrender", "resist", "give"), ("zenith", "peak", "nadir", "top"),
    ("deteriorate", "worsen", "improve", "grow"), ("hamper", "impede", "assist", "block"), ("lavish", "sumptuous", "sparing", "money"),
    ("conspicuous", "noticeable", "inconspicuous", "clear"), ("innate", "inborn", "acquired", "born"), ("ambiguous", "equivocal", "definite", "clear"),
]

# (definition, word, family) – family groups words for harder distractors
ONE_WORD = [
    ("A person who does not believe in the existence of God", "atheist", "ist"), ("A person who believes in the existence of God", "theist", "ist"),
    ("A person who cannot be corrected or reformed", "incorrigible", "ible"), ("Handwriting that cannot be read", "illegible", "ible"),
    ("Government by the people", "democracy", "cracy"), ("Government by a small group of people", "oligarchy", "cracy"),
    ("Government by one person with absolute power", "autocracy", "cracy"), ("Government by the wealthy", "plutocracy", "cracy"),
    ("Government by religious leaders", "theocracy", "cracy"), ("Government by officials rather than elected representatives", "bureaucracy", "cracy"),
    ("A person who lives on others without doing anything in return", "parasite", "person"), ("A person who walks in sleep", "somnambulist", "ist"),
    ("Abnormal fear of water", "hydrophobia", "phobia"), ("Abnormal fear of heights", "acrophobia", "phobia"), ("Abnormal fear of enclosed spaces", "claustrophobia", "phobia"),
    ("The life story of a person written by himself or herself", "autobiography", "graphy"), ("The life story of a person written by someone else", "biography", "graphy"),
    ("A speech made without preparation", "extempore", "speech"), ("A person who loves and helps mankind", "philanthropist", "ist"),
    ("A person who hates mankind", "misanthrope", "person"), ("A person who hates women", "misogynist", "ist"), ("A person who eats human flesh", "cannibal", "eat"),
    ("A place where birds are kept", "aviary", "place"), ("A place where bees are kept", "apiary", "place"), ("A place where dead bodies are kept", "mortuary", "place"),
    ("A place where weapons are stored", "armoury", "place"), ("A place where orphans live", "orphanage", "place"), ("A place where coins are made", "mint", "place"),
    ("A cure for all diseases or problems", "panacea", "misc"), ("The killing of a king", "regicide", "cide"), ("The killing of one's father", "patricide", "cide"),
    ("The killing of a whole race or group", "genocide", "cide"), ("The killing of one's mother", "matricide", "cide"), ("The killing of an infant", "infanticide", "cide"),
    ("That which cannot be seen", "invisible", "ible"), ("That which cannot be heard", "inaudible", "ible"), ("That which cannot be believed", "incredible", "ible"),
    ("That which is fit to be eaten", "edible", "ible"), ("That which cannot be satisfied", "insatiable", "able"), ("That which cannot be conquered", "invincible", "ible"),
    ("That which cannot be avoided", "inevitable", "able"), ("That which cannot be described", "indescribable", "able"), ("That which cannot be divided", "indivisible", "ible"),
    ("A person unable to pay his or her debts", "insolvent", "person"), ("A person who travels on foot", "pedestrian", "person"), ("A person who wanders from place to place", "nomad", "person"),
    ("An animal that eats only plants", "herbivore", "eat"), ("An animal that eats flesh", "carnivore", "eat"), ("An animal that eats both plants and flesh", "omnivore", "eat"),
    ("The study of birds", "ornithology", "ology"), ("The study of insects", "entomology", "ology"), ("The study of ancient remains and monuments", "archaeology", "ology"),
    ("The study of human society", "sociology", "ology"), ("The study of the mind and behaviour", "psychology", "ology"), ("The study of earthquakes", "seismology", "ology"),
    ("The study of handwriting", "graphology", "ology"), ("To leave one's own country to settle in another", "emigrate", "move"),
    ("To come into a foreign country to settle there", "immigrate", "move"), ("A collection of poems or other writings", "anthology", "collection"),
    ("A list of books or articles referred to in a work", "bibliography", "graphy"), ("A list of items to be discussed at a meeting", "agenda", "collection"),
    ("The written record of what was said at a meeting", "minutes", "collection"), ("A person who does something for pleasure rather than as a profession", "amateur", "person"),
    ("A person who pretends to be someone else in order to deceive", "impostor", "person"), ("A book or document written by hand", "manuscript", "misc"),
    ("A disease that spreads by contact", "contagious", "disease"), ("A disease affecting many people in an area at the same time", "epidemic", "disease"),
    ("A disease that spreads across many countries or the whole world", "pandemic", "disease"), ("A word or practice no longer in use", "obsolete", "misc"),
    ("A post with a salary but little or no work", "sinecure", "misc"), ("One who knows everything", "omniscient", "omni"), ("One who is present everywhere", "omnipresent", "omni"),
    ("One who is all-powerful", "omnipotent", "omni"), ("A person who is easily deceived", "gullible", "able"), ("A speech made by a character alone on stage", "soliloquy", "speech"),
    ("An inscription on a tomb", "epitaph", "speech"), ("A short, witty saying", "epigram", "speech"), ("Lasting for a very short time", "ephemeral", "misc"),
    ("Animals that can live both on land and in water", "amphibians", "eat"), ("A person who opposes war and violence", "pacifist", "ist"),
    ("A person who believes that all events are predetermined", "fatalist", "ist"), ("A person who regards the whole world as his or her country", "cosmopolitan", "person"),
    ("A state of complete lawlessness and disorder", "anarchy", "cracy"), ("A person with excessive zeal for a cause", "fanatic", "person"),
    ("A person who compiles a dictionary", "lexicographer", "person"), ("The art of beautiful handwriting", "calligraphy", "graphy"),
    ("A person who studies or collects coins", "numismatist", "ist"), ("A person who collects postage stamps", "philatelist", "ist"),
    ("That through which light cannot pass", "opaque", "misc"), ("Happening at the same time", "simultaneous", "misc"), ("A harsh, unpleasant mixture of sounds", "cacophony", "speech"),
    ("A government in which the head of state is elected and not a monarch", "republic", "cracy"), ("A person who is new to a job or activity", "novice", "person"),
]

# (sentence with ___, correct, [three distractors], explanation)
CONFUSABLES = [
    ("The ___ of the new medicine was immediate.", "effect", ["affect", "effort", "afford"], "'Effect' is the noun meaning result; 'affect' is usually a verb."),
    ("Smoking can seriously ___ your health.", "affect", ["effect", "infect", "afford"], "'Affect' (verb) means to influence."),
    ("She gave me some useful ___.", "advice", ["advise", "advices", "advised"], "'Advice' is an uncountable noun; 'advise' is the verb."),
    ("The doctor will ___ you to take rest.", "advise", ["advice", "advices", "advisory"], "'Advise' is the verb."),
    ("The ___ of the school addressed the students.", "principal", ["principle", "principals", "principled"], "'Principal' means head of a school."),
    ("Honesty is a sound ___ of life.", "principle", ["principal", "principally", "principals"], "'Principle' means a basic rule or belief."),
    ("Please buy some ___ such as paper and pens for the office.", "stationery", ["stationary", "stations", "stationed"], "'Stationery' means writing materials."),
    ("The bus remained ___ at the traffic light.", "stationary", ["stationery", "stationed", "station"], "'Stationary' means not moving."),
    ("___ going to the market this evening.", "They're", ["Their", "There", "Theirs"], "'They're' = they are."),
    ("The farmers sold ___ crops at the market.", "their", ["there", "they're", "theirs"], "'Their' shows possession."),
    ("The dog wagged ___ tail.", "its", ["it's", "its'", "it"], "'Its' is possessive; 'it's' = it is."),
    ("Do not ___ your ticket.", "lose", ["loose", "loss", "lost"], "'Lose' is the verb meaning to misplace."),
    ("The screw is ___; please tighten it.", "loose", ["lose", "loss", "lost"], "'Loose' means not tight."),
    ("Everyone came to the meeting ___ Ram.", "except", ["accept", "expect", "excess"], "'Except' means apart from."),
    ("Please ___ my apology.", "accept", ["except", "expect", "access"], "'Accept' means to receive willingly."),
    ("She is older ___ her brother.", "than", ["then", "that", "the"], "'Than' is used in comparisons."),
    ("The municipal ___ met yesterday to pass the budget.", "council", ["counsel", "consul", "cancel"], "'Council' is an assembly."),
    ("He sought legal ___ before signing the contract.", "counsel", ["council", "consul", "cancel"], "'Counsel' means advice."),
    ("She paid me a ___ on my speech.", "compliment", ["complement", "complaint", "compliance"], "'Compliment' means praise."),
    ("We had ice cream for ___.", "dessert", ["desert", "deserts", "deserve"], "'Dessert' is the sweet course."),
    ("I do not know ___ he will come.", "whether", ["weather", "wither", "whither"], "'Whether' introduces alternatives."),
    ("All ___ must wear identity cards in the office.", "personnel", ["personal", "persona", "personally"], "'Personnel' means staff."),
    ("Please ___ that the door is locked before leaving.", "ensure", ["insure", "assure", "unsure"], "'Ensure' means make certain."),
    ("The storm is ___; take shelter now.", "imminent", ["eminent", "immanent", "imminence"], "'Imminent' means about to happen."),
    ("There were ___ people at the meeting than expected.", "fewer", ["less", "lesser", "little"], "'Fewer' is used with countable nouns."),
    ("___ English, she speaks French and Hindi.", "Besides", ["Beside", "Despite", "Between"], "'Besides' means in addition to."),
    ("The teacher tried to ___ a response from the class.", "elicit", ["illicit", "solicit", "elect"], "'Elicit' means to draw out."),
    ("Please ___ the sources you have used in the report.", "cite", ["site", "sight", "sit"], "'Cite' means to quote as evidence."),
    ("The team's ___ was high after the victory.", "morale", ["moral", "morality", "mortal"], "'Morale' means confidence and spirit."),
    ("Candidates went door to door to ___ for votes.", "canvass", ["canvas", "convas", "canvases"], "'Canvass' means to seek votes."),
    ("Do not ___ the original document.", "alter", ["altar", "alteration", "alternate"], "'Alter' means to change."),
    ("Please be ___ about this confidential matter.", "discreet", ["discrete", "discretion", "indiscreet"], "'Discreet' means careful and tactful."),
    ("This motorbike is very ___ on fuel.", "economical", ["economic", "economics", "economy"], "'Economical' means not wasteful."),
    ("The promulgation of the new constitution was a ___ event.", "historic", ["historical", "history", "historian"], "'Historic' means important in history."),
    ("Please ___ the book on the table.", "lay", ["lie", "lain", "lying"], "'Lay' takes an object; 'lie' does not."),
    ("The government plans to ___ the salary of civil servants.", "raise", ["rise", "arise", "rose"], "'Raise' takes an object; 'rise' does not."),
    ("Can you ___ me your pen for a minute?", "lend", ["borrow", "loan of", "lent"], "You lend to someone; you borrow from someone."),
    ("The portrait was ___ on the wall of the office.", "hung", ["hanged", "hang", "hunged"], "'Hanged' is used only for executing a person."),
]

# (topic, question, correct, [three distractors], explanation)
SYNTAX = [
    ("Agreement", "Each of the students ___ a laptop.", "has", ["have", "are having", "were having"], "'Each' is singular and takes a singular verb."),
    ("Agreement", "Neither Ram nor his friends ___ present yesterday.", "were", ["was", "is", "has been"], "With 'neither…nor', the verb agrees with the nearer subject ('friends')."),
    ("Agreement", "Mathematics ___ my favourite subject.", "is", ["are", "were", "have been"], "Names of subjects ending in -s are singular."),
    ("Agreement", "Bread and butter ___ his usual breakfast.", "is", ["are", "were", "have"], "Two nouns expressing one idea take a singular verb."),
    ("Agreement", "One of my friends ___ a doctor.", "is", ["are", "were", "have"], "The subject is 'one', which is singular."),
    ("Agreement", "The number of applicants ___ increased this year.", "has", ["have", "are", "were"], "'The number of' takes a singular verb."),
    ("Agreement", "A number of students ___ absent today.", "are", ["is", "was", "has"], "'A number of' means 'many' and takes a plural verb."),
    ("Agreement", "The news ___ very encouraging.", "is", ["are", "were", "have been"], "'News' is uncountable and singular."),
    ("Agreement", "Either you or I ___ responsible for this.", "am", ["is", "are", "were"], "The verb agrees with the nearer subject 'I'."),
    ("Agreement", "The police ___ arrested the suspect.", "have", ["has", "is", "was"], "'Police' is a plural noun."),
    ("Agreement", "Ten kilometres ___ a long distance to walk.", "is", ["are", "were", "have"], "An amount treated as a single unit takes a singular verb."),
    ("Agreement", "The officer, along with his assistants, ___ visiting the site.", "is", ["are", "were", "have been"], "Phrases like 'along with' do not change the subject 'officer'."),
    ("Tense", "I ___ in Kathmandu since 2075 BS.", "have lived", ["live", "am living", "lived"], "'Since' with an action continuing to now takes the present perfect."),
    ("Tense", "She ___ the report before the meeting started.", "had finished", ["has finished", "finishes", "will finish"], "The earlier of two past actions takes the past perfect."),
    ("Tense", "By next year, he ___ his degree.", "will have completed", ["will complete", "completes", "has completed"], "'By + future time' takes the future perfect."),
    ("Tense", "Water ___ at 100°C at sea level.", "boils", ["is boiling", "boiled", "has boiled"], "Universal truths take the simple present."),
    ("Tense", "While I ___ dinner, the phone rang.", "was cooking", ["cooked", "am cooking", "have cooked"], "An action in progress interrupted in the past takes the past continuous."),
    ("Tense", "He ___ for two hours when it started to rain.", "had been walking", ["has been walking", "was walk", "walks"], "Duration up to a past point takes the past perfect continuous."),
    ("Tense", "Look! The children ___ in the rain.", "are playing", ["play", "played", "have played"], "An action happening now takes the present continuous."),
    ("Tense", "I ___ him at the bus park yesterday.", "met", ["have met", "had met", "meet"], "A finished past time ('yesterday') takes the simple past."),
    ("Tense", "She ___ in Pokhara for five years before she moved to Kathmandu.", "had lived", ["has lived", "lives", "is living"], "The earlier past action takes the past perfect."),
    ("Conditionals", "If I ___ rich, I would build a school in my village.", "were", ["am", "will be", "had"], "The second conditional uses 'were' for all persons."),
    ("Conditionals", "If he had studied harder, he ___ the exam.", "would have passed", ["would pass", "will pass", "passed"], "The third conditional: if + past perfect, would have + past participle."),
    ("Conditionals", "Unless you work hard, you ___ succeed.", "will not", ["would not", "did not", "had not"], "First conditional: unless + present, will + verb."),
    ("Conditionals", "Had I known about the meeting, I ___ attended it.", "would have", ["will have", "would", "had"], "Inverted third conditional: had + subject + past participle, would have…"),
    ("Conditionals", "If you heat ice, it ___.", "melts", ["melted", "would melt", "had melted"], "The zero conditional states general truths with the present tense."),
    ("Prepositions", "He is good ___ mathematics.", "at", ["in", "on", "with"], "We say 'good at' a subject or skill."),
    ("Prepositions", "She was born ___ 15 Baishakh.", "on", ["in", "at", "by"], "'On' is used with dates and days."),
    ("Prepositions", "The meeting will start ___ 10 a.m.", "at", ["on", "in", "by"], "'At' is used with clock times."),
    ("Prepositions", "He has been ill ___ last Sunday.", "since", ["for", "from", "by"], "'Since' marks a point in time."),
    ("Prepositions", "She is married ___ a teacher.", "to", ["with", "by", "for"], "We say 'married to' someone."),
    ("Prepositions", "He died ___ cancer.", "of", ["from", "with", "by"], "'Die of' is used with diseases."),
    ("Prepositions", "I prefer tea ___ coffee.", "to", ["than", "over", "from"], "'Prefer A to B'."),
    ("Prepositions", "She is fond ___ music.", "of", ["for", "with", "about"], "'Fond of' is the fixed expression."),
    ("Prepositions", "The book is divided ___ five chapters.", "into", ["in", "to", "with"], "'Divided into' parts."),
    ("Prepositions", "He insisted ___ paying the bill.", "on", ["for", "at", "to"], "'Insist on' + -ing."),
    ("Prepositions", "We should abide ___ the rules.", "by", ["with", "to", "for"], "'Abide by' means to follow."),
    ("Prepositions", "She congratulated him ___ his success.", "on", ["for", "at", "with"], "'Congratulate someone on' something."),
    ("Prepositions", "He was accused ___ theft.", "of", ["for", "with", "about"], "'Accused of' a crime."),
    ("Prepositions", "Bhaktapur is famous ___ its pottery and temples.", "for", ["of", "with", "by"], "'Famous for'."),
    ("Prepositions", "The child is afraid ___ dogs.", "of", ["from", "with", "by"], "'Afraid of'."),
    ("Conjunctions", "He was tired, ___ he kept working.", "yet", ["so", "because", "unless"], "'Yet' shows contrast."),
    ("Conjunctions", "___ it was raining, we went out.", "Although", ["Because", "Unless", "So"], "'Although' introduces a contrast."),
    ("Conjunctions", "Hardly had he arrived ___ the meeting began.", "when", ["than", "then", "that"], "'Hardly … when' is the correct pair."),
    ("Conjunctions", "No sooner had the bell rung ___ the students left.", "than", ["when", "then", "as"], "'No sooner … than' is the correct pair."),
    ("Conjunctions", "Work hard, ___ you will fail.", "or", ["and", "but", "so"], "'Or' here means 'otherwise'."),
    ("Conjunctions", "He is not only intelligent ___ hardworking.", "but also", ["and also", "as well", "yet"], "'Not only … but also' is the correlative pair."),
    ("Conjunctions", "Neither Sita ___ Gita came to the office.", "nor", ["or", "and", "but"], "'Neither … nor' is the correlative pair."),
    ("Articles", "She is ___ honest officer.", "an", ["a", "the", "no article"], "'Honest' begins with a vowel sound."),
    ("Articles", "___ Koshi is the largest river system of eastern Nepal.", "The", ["A", "An", "No article"], "Names of rivers take 'the'."),
    ("Articles", "He is ___ university student.", "a", ["an", "the", "no article"], "'University' begins with a consonant sound /j/."),
    ("Articles", "___ sun rises in the east.", "The", ["A", "An", "No article"], "Unique objects take 'the'."),
    ("Articles", "Mount Everest is ___ highest peak in the world.", "the", ["a", "an", "no article"], "Superlatives take 'the'."),
    ("Articles", "He goes to ___ office by bus every day.", "the", ["a", "an", "no article"], "A specific, known place takes 'the'."),
    ("Question tags", "She is a doctor, ___?", "isn't she", ["is she", "doesn't she", "wasn't she"], "Positive statement → negative tag with the same auxiliary."),
    ("Question tags", "Let's go for a walk, ___?", "shall we", ["will we", "don't we", "won't you"], "'Let's' takes 'shall we'."),
    ("Question tags", "Nobody came to the party, ___?", "did they", ["didn't they", "did he", "do they"], "'Nobody' is negative, so the tag is positive; it uses 'they'."),
    ("Question tags", "You have finished the work, ___?", "haven't you", ["didn't you", "have you", "don't you"], "The tag repeats the auxiliary 'have'."),
    ("Question tags", "I am right, ___?", "aren't I", ["am not I", "isn't I", "don't I"], "The standard tag for 'I am' is 'aren't I'."),
    ("Question tags", "He hardly ever comes late, ___?", "does he", ["doesn't he", "is he", "did he"], "'Hardly' is negative, so the tag is positive."),
    ("Voice", "Choose the passive form: They are building a new bridge.", "A new bridge is being built by them.", ["A new bridge is built by them.", "A new bridge was being built by them.", "A new bridge has been built by them."], "Present continuous passive: is/are + being + past participle."),
    ("Voice", "Choose the passive form: Somebody stole my bag.", "My bag was stolen.", ["My bag has been stolen.", "My bag is stolen.", "My bag had stolen."], "Simple past passive: was/were + past participle; the vague agent is dropped."),
    ("Voice", "Choose the passive form: The commission will announce the results.", "The results will be announced by the commission.", ["The results would be announced by the commission.", "The results will announced by the commission.", "The results are announced by the commission."], "Future passive: will be + past participle."),
    ("Voice", "Choose the passive form: Who wrote this letter?", "By whom was this letter written?", ["Who was this letter written?", "By whom this letter was written?", "By whom is this letter written?"], "Question passive keeps question word order: By whom was … written?"),
    ("Voice", "Choose the passive form: Open the door.", "Let the door be opened.", ["The door is opened.", "Let the door opened.", "The door should opened."], "Imperatives become 'Let + object + be + past participle'."),
    ("Voice", "Choose the passive form: He has completed the task.", "The task has been completed by him.", ["The task had been completed by him.", "The task was completed by him.", "The task is being completed by him."], "Present perfect passive: has/have been + past participle."),
    ("Voice", "Choose the active form: The letter was written by Sita.", "Sita wrote the letter.", ["Sita has written the letter.", "Sita writes the letter.", "Sita had written the letter."], "Simple past passive → simple past active."),
    ("Narration", "Choose the indirect speech: He said, \"I am tired.\"", "He said that he was tired.", ["He said that he is tired.", "He said that I was tired.", "He said that he has been tired."], "Present becomes past; 'I' becomes 'he'."),
    ("Narration", "Choose the indirect speech: She said to me, \"Where do you live?\"", "She asked me where I lived.", ["She asked me where do I live.", "She asked me where did I live.", "She asked me that where I lived."], "Reported questions use statement word order and no 'that'."),
    ("Narration", "Choose the indirect speech: He said, \"I will come tomorrow.\"", "He said that he would come the next day.", ["He said that he will come tomorrow.", "He said that he would come tomorrow.", "He said that he will come the next day."], "'Will' → 'would'; 'tomorrow' → 'the next day'."),
    ("Narration", "Choose the indirect speech: The teacher said, \"The earth revolves round the sun.\"", "The teacher said that the earth revolves round the sun.", ["The teacher said that the earth revolved round the sun.", "The teacher said that the earth had revolved round the sun.", "The teacher said that the earth is revolving round the sun."], "Universal truths keep the present tense."),
    ("Narration", "Choose the indirect speech: She said to me, \"Please help me.\"", "She requested me to help her.", ["She told me please help her.", "She requested me that help her.", "She said me to help her."], "Requests are reported with 'requested + object + to-infinitive'."),
    ("Narration", "Choose the indirect speech: He said, \"I have finished my work.\"", "He said that he had finished his work.", ["He said that he has finished his work.", "He said that he had finished my work.", "He said that he finished his work."], "Present perfect → past perfect; pronouns change."),
    ("Narration", "Choose the indirect speech: Ram said, \"Did you see the notice?\"", "Ram asked if I had seen the notice.", ["Ram asked did I see the notice.", "Ram asked that if I had seen the notice.", "Ram asked if I saw the notice yesterday."], "Yes/no questions are reported with if/whether; simple past → past perfect."),
    ("Parallel structures", "Choose the correct sentence.", "She likes reading, writing and swimming.", ["She likes reading, writing and to swim.", "She likes to read, writing and swimming.", "She likes reading, to write and swim."], "Items in a series should have the same grammatical form."),
    ("Parallel structures", "The job requires honesty, patience and ___.", "diligence", ["to be diligent", "being diligent", "diligent"], "The list is of nouns, so a noun completes it."),
    ("Parallel structures", "Choose the correct sentence.", "The plan is to collect data, analyse it and publish the results.", ["The plan is to collect data, analysing it and publish the results.", "The plan is collecting data, to analyse it and publishing the results.", "The plan is to collect data, analysis of it and publishing the results."], "Each item uses the same infinitive form."),
    ("Modifiers", "Choose the correct sentence.", "Walking along the road, I saw a snake.", ["Walking along the road, a snake was seen by me.", "Walking along the road, the snake saw me.", "While walking along the road, a snake was seen."], "The opening participle must refer to the subject that performs it."),
    ("Modifiers", "Which sentence means 'He has no more than five rupees'?", "He has only five rupees.", ["Only he has five rupees.", "He alone has five rupees.", "Only he has got five rupees."], "Place 'only' next to the word it limits: here, 'five rupees'."),
    ("Phrasal expressions", "Please ___ the form before submitting it.", "fill in", ["fill on", "fill at", "fill with"], "'Fill in' means to complete a form."),
    ("Phrasal expressions", "The meeting has been ___ till next week.", "put off", ["put on", "put up", "put out"], "'Put off' means postpone."),
    ("Phrasal expressions", "He ___ his father in looks.", "takes after", ["takes up", "takes on", "takes in"], "'Take after' means resemble an older relative."),
    ("Phrasal expressions", "The plane ___ at 10 a.m.", "took off", ["took up", "took over", "took in"], "'Take off' means leave the ground."),
    ("Phrasal expressions", "We have ___ sugar; please buy some.", "run out of", ["run over", "run into", "run down"], "'Run out of' means have none left."),
    ("Phrasal expressions", "She ___ a good idea at the meeting.", "came up with", ["came up to", "came across with", "came along"], "'Come up with' means suggest or produce."),
    ("Phrasal expressions", "I ___ an old friend in the market yesterday.", "ran into", ["ran over", "ran out", "ran through"], "'Run into' means meet by chance."),
    ("Phrasal expressions", "The fire brigade ___ the fire.", "put out", ["put off", "put up", "put by"], "'Put out' means extinguish."),
    ("Phrasal expressions", "Do not ___; keep trying.", "give up", ["give out", "give away", "give off"], "'Give up' means stop trying."),
    ("Phrasal expressions", "The officer promised to ___ the complaint.", "look into", ["look after", "look up to", "look over to"], "'Look into' means investigate."),
    ("Parts of speech", "In 'She sings beautifully', the word 'beautifully' is a/an:", "adverb", ["adjective", "noun", "verb"], "It describes how she sings."),
    ("Parts of speech", "In 'The honest man was rewarded', the word 'honest' is a/an:", "adjective", ["adverb", "noun", "verb"], "It describes the noun 'man'."),
    ("Parts of speech", "In 'He ran fast', the word 'fast' is a/an:", "adverb", ["adjective", "noun", "preposition"], "It modifies the verb 'ran'."),
    ("Parts of speech", "In 'Alas! He is no more', the word 'Alas' is a/an:", "interjection", ["adverb", "conjunction", "noun"], "It expresses sudden emotion."),
    ("Parts of speech", "In 'Honesty is the best policy', which word is an abstract noun?", "Honesty", ["is", "best", "the"], "'Honesty' names a quality."),
    ("Parts of speech", "What is the plural of 'criterion'?", "criteria", ["criterions", "criterias", "criterion"], "Greek-origin plural."),
    ("Parts of speech", "What is the plural of 'phenomenon'?", "phenomena", ["phenomenons", "phenomenas", "phenomenon"], "Greek-origin plural."),
    ("Parts of speech", "What is the plural of 'passer-by'?", "passers-by", ["passer-bys", "passers-bys", "passer-by's"], "The main word takes the plural."),
    ("Parts of speech", "Which word is a verb formed from the noun 'beauty'?", "beautify", ["beautiful", "beautifully", "beautician"], "'-ify' forms verbs."),
    ("Degrees of comparison", "He is the ___ of the two brothers.", "elder", ["eldest", "most elder", "more elder"], "'Elder' compares two members of a family."),
    ("Degrees of comparison", "This is the ___ book I have ever read.", "best", ["better", "good", "most good"], "Superlative after 'the … ever'."),
    ("Degrees of comparison", "She is ___ than her sister.", "more intelligent", ["most intelligent", "intelligenter", "much intelligent"], "Long adjectives use 'more' in the comparative."),
    ("Degrees of comparison", "Of all the candidates, Hari is the ___.", "most qualified", ["more qualified", "qualified", "much qualified"], "Comparison among many takes the superlative."),
    ("Transformations", "Choose the sentence with the same meaning: He is too weak to walk.", "He is so weak that he cannot walk.", ["He is so weak that he can walk.", "He is very weak to walk.", "He is so weak to walk."], "'Too … to' = 'so … that … cannot'."),
    ("Transformations", "Choose the sentence with the same meaning: As soon as he arrived, the meeting started.", "No sooner had he arrived than the meeting started.", ["No sooner did he arrived than the meeting started.", "No sooner he had arrived when the meeting started.", "No sooner had he arrived then the meeting started."], "'No sooner had … than'."),
    ("Transformations", "Choose the sentence with the same meaning: Although he is poor, he is honest.", "In spite of being poor, he is honest.", ["Despite of being poor, he is honest.", "In spite he is poor, he is honest.", "Because he is poor, he is honest."], "'In spite of' + noun/-ing; never 'despite of'."),
    ("Transformations", "Choose the sentence with the same meaning: She is the best singer in the class.", "No other singer in the class is as good as she.", ["No other singer in the class is better as she.", "No other singer in the class is good as she.", "No other singer in the class is best as she."], "Superlative → 'No other … as … as'."),
    ("Transformations", "Choose the complex sentence: He worked hard and passed the exam.", "Because he worked hard, he passed the exam.", ["He worked hard, so he passed the exam.", "Working hard, he passed the exam.", "He worked hard and he passed the exam."], "A complex sentence has a subordinate clause ('Because …')."),
    ("Shifts", "Choose the correct sentence.", "One should keep one's promises.", ["One should keep your promises.", "One should keeps one's promises.", "One should keeping one's promises."], "Keep the same pronoun ('one … one's') throughout."),
    ("Shifts", "Choose the correct sentence.", "He did not go there, nor did he call.", ["He did not go there, nor he called.", "He did not go there, nor he did call.", "He did not go there, neither did he called."], "After 'nor' the auxiliary comes before the subject."),
    ("Shifts", "Choose the correct sentence.", "She opened the file and started reading it.", ["She opened the file and starts reading it.", "She opens the file and started reading it.", "She opened the file and will start reading it yesterday."], "Avoid unnecessary tense shifts within a sentence."),
    ("Agreement", "Choose the correct sentence.", "The furniture in this room is new.", ["The furnitures in this room are new.", "The furniture in this room are new.", "The furnitures in this room is new."], "'Furniture' is uncountable and singular."),
    ("Clauses", "I look forward to ___ you.", "meeting", ["meet", "met", "be meeting"], "'Look forward to' is followed by -ing."),
    ("Clauses", "She has been working here ___ three years.", "for", ["since", "from", "by"], "'For' is used with a period of time."),
    ("Clauses", "Choose the correct sentence.", "He suggested that we should leave early.", ["He suggested us to leave early.", "He suggested to leave early us.", "He suggested we to leave early."], "'Suggest' is not followed by object + to-infinitive."),
    ("Clauses", "This is the house ___ I was born.", "where", ["which", "who", "whom"], "'Where' introduces a clause about place."),
    ("Clauses", "The man ___ car was stolen went to the police.", "whose", ["who", "whom", "which"], "'Whose' shows possession."),
    ("Clauses", "I know the person ___ you met yesterday.", "whom", ["whose", "which", "where"], "'Whom' is the object of 'met'."),
    ("Clauses", "Tell me ___ you are going.", "where", ["what", "which", "whom"], "Indirect question about place."),
    ("Varieties", "Which word is used in American English for the British 'lift'?", "elevator", ["escalator", "ladder", "hoist"], "Lift (BrE) = elevator (AmE)."),
    ("Varieties", "Which word is used in British English for the American 'truck'?", "lorry", ["van", "wagon", "trolley"], "Truck (AmE) = lorry (BrE)."),
    ("Varieties", "Which word is used in American English for the British 'petrol'?", "gasoline", ["kerosene", "diesel", "gas cylinder"], "Petrol (BrE) = gasoline/gas (AmE)."),
    ("Varieties", "Which word is used in American English for the British 'flat'?", "apartment", ["cottage", "bungalow", "mansion"], "Flat (BrE) = apartment (AmE)."),
]

PASSAGES = [
    {"id": "P001", "title": "Local governments", "text":
     "The Constitution of Nepal created three levels of government: federal, provincial and local. Of these, the local level is closest to "
     "citizens. Its 753 units, made up of municipalities and rural municipalities, now deliver services that once required a long journey "
     "to a district headquarters. Birth registration, basic health services, school management and local roads are among their responsibilities. "
     "Local governments can also levy certain taxes and receive grants from the federal and provincial governments. Supporters argue that this "
     "arrangement makes the state more accountable, since elected representatives live among the people they serve. Critics, however, point to "
     "weak technical capacity, overlapping jurisdictions and a tendency to spread small budgets across too many projects. Experience so far suggests "
     "that federalism works best where local leaders plan carefully, publish their decisions and invite citizens to monitor results.",
     "questions": [
         ("Fact finding", "How many local-level units does the passage mention?", "753", ["7", "77", "308"], "The passage states that there are 753 units."),
         ("Fact finding", "Which of the following is NOT mentioned as a responsibility of local governments?", "Foreign trade", ["Birth registration", "School management", "Local roads"], "Foreign trade is not listed."),
         ("Inference", "According to supporters, why does local government make the state more accountable?", "Elected representatives live among the people they serve.", ["Local governments receive federal grants.", "Local governments levy all taxes.", "Districts headquarters have been closed."], "This reason is given directly."),
         ("Core theme", "Which is the most suitable title for the passage?", "Local government: promise and challenges", ["The history of Nepal's districts", "How to register a birth", "Taxation in federal countries"], "The passage weighs benefits and problems of local government."),
         ("Language based", "In the passage, the word 'levy' most nearly means:", "impose", ["remove", "collect voluntarily", "postpone"], "To levy a tax is to impose it."),
     ]},
    {"id": "P002", "title": "Glacial lakes", "text":
     "Rising temperatures are causing many Himalayan glaciers to retreat. As the ice melts, water collects behind loose walls of rock and debris, "
     "forming glacial lakes. Some of these lakes have grown rapidly over the past few decades. If a natural dam suddenly fails, the lake can empty "
     "within hours, sending a powerful flood down the valley. Such events, called glacial lake outburst floods, can destroy bridges, hydropower "
     "plants and villages far downstream. Nepal has carried out projects to lower the water level of the most dangerous lakes, such as Tsho Rolpa "
     "and Imja, by cutting channels through their moraine walls. Early warning systems with sensors and sirens have also been installed in some "
     "valleys. Scientists stress, however, that local measures can only reduce risk; the underlying cause is global warming, which requires "
     "action by all countries.",
     "questions": [
         ("Fact finding", "What forms glacial lakes, according to the passage?", "Meltwater collecting behind walls of rock and debris", ["Heavy monsoon rain on plains", "Rivers changing their course", "Underground springs"], "Stated in the second sentence."),
         ("Fact finding", "Which lakes does the passage name as having had their water level lowered?", "Tsho Rolpa and Imja", ["Rara and Phewa", "Tilicho and Rara", "Imja and Phewa"], "Both are named."),
         ("Inference", "Why do scientists say local measures 'can only reduce risk'?", "Because the root cause is global warming, which needs global action", ["Because sirens do not work in the mountains", "Because the lakes are too small", "Because channels cannot be cut"], "The last sentence explains this."),
         ("True/false", "Which statement is TRUE according to the passage?", "An outburst flood can damage places far downstream.", ["Glacial lakes take centuries to empty.", "All Himalayan glaciers are growing.", "Early warning systems exist in every valley."], "The passage says floods can destroy villages far downstream."),
         ("Language based", "The word 'retreat' in the first sentence means:", "shrink back", ["advance", "freeze", "collapse suddenly"], "Retreating glaciers become shorter."),
     ]},
    {"id": "P003", "title": "Remittance", "text":
     "Every year hundreds of thousands of young Nepalis leave to work in the Gulf countries, Malaysia and elsewhere. The money they send home, "
     "known as remittance, has become one of the largest sources of foreign currency for the country. It has helped families pay for food, "
     "education and health care, and it has contributed to a fall in poverty. Yet economists warn that heavy dependence on remittance carries risks. "
     "Much of the money is spent on imported consumer goods rather than invested in production, which widens the trade deficit. Villages lose "
     "their most active workers, and farmland is sometimes left uncultivated. A sudden fall in demand for foreign labour could hurt millions of "
     "households at once. The challenge for policy makers is to turn remittance into productive investment and to create enough decent jobs at home.",
     "questions": [
         ("Fact finding", "What is remittance, as used in the passage?", "Money sent home by workers abroad", ["Foreign aid from donor countries", "Tax paid by migrant workers", "Loans from international banks"], "Defined in the second sentence."),
         ("Fact finding", "According to the passage, how has remittance helped families?", "By paying for food, education and health care", ["By building new airports", "By reducing imports", "By increasing farm production"], "Stated directly."),
         ("Inference", "Why does spending remittance on imported goods widen the trade deficit?", "Imports rise without a matching rise in exports", ["Exports increase too quickly", "Foreign workers return home", "The currency becomes stronger"], "More imports and unchanged exports widen the gap."),
         ("Core theme", "What is the author's main point?", "Remittance brings benefits but heavy dependence on it is risky.", ["Nepalis should stop working abroad.", "Remittance has no effect on poverty.", "Farmland in Nepal is fully used."], "The passage balances benefits and risks."),
         ("Language based", "In the passage, 'uncultivated' means:", "not farmed", ["fertile", "sold", "irrigated"], "Uncultivated land is not used for growing crops."),
     ]},
    {"id": "P004", "title": "Digital services", "text":
     "Government offices in Nepal are increasingly offering services online. Citizens can now apply for some documents, pay certain taxes and "
     "check the status of their applications without standing in long queues. Digital systems reduce paperwork and can limit opportunities "
     "for petty corruption because each step leaves a record. However, the benefits are not shared equally. People in remote areas may lack "
     "reliable internet, and older citizens or those with limited literacy may find online forms difficult. If the government moves too quickly, "
     "it risks excluding the very people who most need public services. A sensible approach is to keep help desks in offices, design simple forms "
     "in Nepali and English, and protect personal data with strong security rules. Technology, after all, should serve citizens rather than replace "
     "human judgement and care.",
     "questions": [
         ("Fact finding", "How can digital systems limit petty corruption, according to the passage?", "Each step leaves a record.", ["Officials are paid more.", "Offices are closed.", "Queues become longer."], "Stated directly."),
         ("Inference", "Who are most likely to be excluded by a rapid shift to online services?", "People in remote areas and those with limited literacy", ["Young people in cities", "Government officials", "Internet companies"], "The passage names these groups."),
         ("Fact finding", "Which of the following does the passage recommend?", "Keeping help desks in offices", ["Closing all physical offices", "Using English-only forms", "Removing data security rules"], "Help desks are recommended."),
         ("Core theme", "Which sentence best expresses the main idea?", "Digital services are useful but must be introduced inclusively.", ["Online services should be stopped.", "Technology should replace civil servants.", "Paper records are more secure."], "The passage supports digital services with safeguards."),
         ("Language based", "The word 'petty' in the passage means:", "minor", ["serious", "organised", "international"], "Petty corruption is small-scale."),
     ]},
    {"id": "P005", "title": "Ethics in public service", "text":
     "A civil servant holds a position of trust. The authority to issue licences, approve payments or decide on applications is given not for "
     "personal benefit but for the public good. Ethical conduct therefore begins with impartiality: every citizen must be treated equally, whatever "
     "their wealth, caste, gender or political connection. It also requires transparency, so that decisions can be explained and checked, and "
     "accountability, so that mistakes are corrected rather than hidden. Codes of conduct and anti-corruption laws set minimum standards, but they "
     "cannot cover every situation. In the end, the quality of public service depends on the character of individual officials. A clerk who "
     "politely explains a procedure to a confused farmer may do as much for public trust as a minister who announces a new policy.",
     "questions": [
         ("Fact finding", "According to the passage, why is authority given to civil servants?", "For the public good", ["For personal benefit", "For political parties", "For senior officials only"], "Stated in the second sentence."),
         ("Fact finding", "Which value requires that mistakes be corrected rather than hidden?", "Accountability", ["Impartiality", "Seniority", "Secrecy"], "Defined in the passage."),
         ("Inference", "What does the example of the clerk and the farmer suggest?", "Small acts of courtesy build public trust.", ["Farmers do not understand procedures.", "Clerks are more important than ministers.", "Policies are unnecessary."], "The example stresses everyday conduct."),
         ("Issues raised", "Why does the author say codes of conduct are not enough?", "They cannot cover every situation.", ["They are written in English.", "They are too strict.", "They are never enforced."], "Stated directly."),
         ("Language based", "The word 'impartiality' means:", "fairness without favour", ["strictness", "speed", "secrecy"], "Impartial means not taking sides."),
     ]},
    {"id": "P006", "title": "Community forestry", "text":
     "In the 1970s, Nepal's hills were losing forest cover at an alarming rate. The government responded by handing over the management of "
     "many forests to local user groups. These community forest user groups protect the forest, decide how much timber and fodder may be "
     "harvested, and use the income for local development such as schools and drinking water. Studies have shown that forest cover has "
     "increased in many areas managed by communities. The programme is often cited internationally as a successful example of participatory "
     "resource management. Problems remain: poorer and lower-caste members are sometimes excluded from decision-making, and conflicts arise over "
     "the sharing of benefits. Nevertheless, community forestry shows that when people gain a real stake in a resource, they have a strong reason "
     "to conserve it.",
     "questions": [
         ("Fact finding", "What did the government do in response to forest loss?", "Handed forest management to local user groups", ["Banned all use of forests", "Sold forests to private companies", "Planted forests only in the Terai"], "Stated in the second sentence."),
         ("Fact finding", "How do user groups use forest income, according to the passage?", "For local development such as schools and drinking water", ["To pay government taxes", "To buy imported timber", "To build national highways"], "Stated directly."),
         ("Issues raised", "Which problem does the passage mention?", "Poorer members are sometimes excluded from decisions.", ["Forest cover has fallen everywhere.", "No one wants to join user groups.", "Foreign donors control the forests."], "Mentioned under 'Problems remain'."),
         ("Core theme", "What lesson does the passage draw?", "People conserve resources when they have a real stake in them.", ["Forests should be managed only by the state.", "Timber should not be harvested.", "International praise is unimportant."], "The final sentence states the lesson."),
         ("Language based", "The word 'participatory' means:", "involving the people concerned", ["controlled by experts", "secret", "temporary"], "Participatory management includes local people."),
     ]},
    {"id": "P007", "title": "Urban growth", "text":
     "The Kathmandu Valley has grown faster than its infrastructure. Fields that once produced rice now hold houses, and narrow roads carry far "
     "more vehicles than they were built for. Rapid, unplanned urbanisation has brought problems of traffic congestion, air pollution, shortage "
     "of drinking water and loss of open space. Open spaces matter not only for recreation but also as places of safety after an earthquake. "
     "Urban planners argue that the valley needs better public transport, strict enforcement of building codes and protection of its remaining "
     "farmland and heritage sites. Some also suggest developing other cities so that people do not feel they must move to Kathmandu to find "
     "jobs and services. Without such measures, they warn, the valley's quality of life will continue to decline.",
     "questions": [
         ("Fact finding", "Which problem is NOT mentioned as a result of unplanned urbanisation?", "Rising sea level", ["Traffic congestion", "Air pollution", "Shortage of drinking water"], "Rising sea level is not mentioned."),
         ("Fact finding", "Why are open spaces important besides recreation?", "They are places of safety after an earthquake.", ["They produce rice.", "They reduce taxes.", "They are used for parking."], "Stated directly."),
         ("Inference", "Why might developing other cities help Kathmandu?", "Fewer people would feel the need to move there.", ["Kathmandu would get more farmland automatically.", "Earthquakes would stop.", "Vehicles would become cheaper."], "The passage links other cities to reduced migration."),
         ("True/false", "Which statement is TRUE according to the passage?", "Infrastructure in the valley has not kept pace with its growth.", ["The valley's roads are wide enough.", "Building codes are strictly enforced.", "Farmland in the valley is increasing."], "The first sentence says so."),
         ("Language based", "The word 'congestion' means:", "overcrowding", ["cleanliness", "speed", "silence"], "Traffic congestion means overcrowded roads."),
     ]},
    {"id": "P008", "title": "Tourism and heritage", "text":
     "Nepal's temples, stupas, palaces and mountain landscapes attract visitors from around the world. Tourism provides jobs for guides, porters, "
     "hotel workers and artisans, and it brings valuable foreign currency. Yet the same visitors who admire heritage can also damage it. Crowds "
     "wear down ancient steps, unplanned hotels spoil historic townscapes, and litter accumulates on popular trekking routes. After the 2015 "
     "earthquake, the reconstruction of monuments raised another question: should damaged buildings be rebuilt with traditional materials and "
     "craftsmanship or with modern concrete? Conservation experts generally favour traditional methods, both to preserve authenticity and to keep "
     "craft skills alive. Sustainable tourism, they argue, means earning income from heritage while making sure that future generations can still "
     "enjoy it.",
     "questions": [
         ("Fact finding", "Which group does the passage NOT mention as benefiting from tourism?", "Bank auditors", ["Guides", "Porters", "Artisans"], "Bank auditors are not mentioned."),
         ("Fact finding", "Why do conservation experts favour traditional methods?", "To preserve authenticity and keep craft skills alive", ["Because concrete is unavailable", "Because they are cheaper", "Because tourists demand concrete"], "Stated directly."),
         ("Issues raised", "What question did post-earthquake reconstruction raise?", "Whether to rebuild with traditional materials or modern concrete", ["Whether to stop tourism", "Whether to move monuments", "Whether to sell heritage sites"], "Stated in the passage."),
         ("Core theme", "What does 'sustainable tourism' mean in the passage?", "Earning from heritage while preserving it for the future", ["Attracting as many tourists as possible", "Closing heritage sites", "Building more hotels near temples"], "Defined in the last sentence."),
         ("Language based", "The word 'accumulates' means:", "builds up", ["disappears", "is recycled", "is sold"], "Litter accumulating means it piles up."),
     ]},
]
