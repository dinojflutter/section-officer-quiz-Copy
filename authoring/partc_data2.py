"""Part C batch 2 – harder English items. Compiled by authoring/partc_compile.py."""

# Advanced vocabulary (word, synonym, antonym, cluster)
HARD_VOCAB = [
    ("acrimonious", "bitter", "amicable", "hostile"), ("alacrity", "eagerness", "reluctance", "want"), ("ameliorate", "improve", "worsen", "grow"),
    ("anachronistic", "outdated", "contemporary", "old"), ("antipathy", "aversion", "affinity", "like"), ("assiduous", "diligent", "indolent", "work"),
    ("audacious", "bold", "cautious", "brave"), ("austere", "severe", "lavish", "money"), ("avarice", "greed", "generosity", "money"),
    ("belligerent", "aggressive", "peaceable", "hostile"), ("benign", "harmless", "malignant", "good"), ("bolster", "reinforce", "undermine", "support"),
    ("brusque", "curt", "courteous", "polite"), ("cajole", "coax", "coerce", "persuade"), ("capricious", "fickle", "steadfast", "flex"),
    ("castigate", "rebuke", "commend", "praise"), ("circumspect", "wary", "rash", "care"), ("clandestine", "secret", "overt", "hide"),
    ("cogent", "convincing", "unconvincing", "sense"), ("complacent", "self-satisfied", "dissatisfied", "happy"), ("conciliatory", "appeasing", "antagonistic", "calm"),
    ("copious", "profuse", "sparse", "much"), ("culpable", "blameworthy", "blameless", "innocent"), ("dearth", "shortage", "surplus", "much"),
    ("debilitate", "weaken", "invigorate", "strong"), ("decorum", "propriety", "impropriety", "polite"), ("deference", "respect", "disrespect", "like"),
    ("deleterious", "harmful", "beneficial", "health"), ("desultory", "aimless", "methodical", "work"), ("diatribe", "tirade", "eulogy", "praise"),
    ("didactic", "instructive", "entertaining", "edu"), ("diffident", "shy", "self-assured", "sure"), ("disparage", "belittle", "extol", "praise"),
    ("dogmatic", "opinionated", "open-minded", "flex"), ("ebullient", "exuberant", "subdued", "happy"), ("eclectic", "diverse", "homogeneous", "common"),
    ("efficacious", "effective", "ineffective", "use"), ("egregious", "flagrant", "minor", "serious"), ("elucidate", "clarify", "obscure", "clear"),
    ("enervate", "exhaust", "energize", "energy"), 
    ("equanimity", "composure", "agitation", "calm"), ("erudite", "learned", "ignorant", "edu"), ("exacerbate", "aggravate", "alleviate", "ease"),
    ("exculpate", "exonerate", "incriminate", "innocent"), ("exorbitant", "excessive", "reasonable", "money"), ("expedite", "hasten", "delay", "speed"),
    ("extraneous", "irrelevant", "pertinent", "important"), ("facetious", "flippant", "serious", "serious"), ("fastidious", "meticulous", "careless", "care"),
    ("fervent", "passionate", "apathetic", "want"), ("fortuitous", "accidental", "planned", "luck"), ("frivolous", "trivial", "weighty", "important"),
    ("garrulous", "talkative", "taciturn", "speak"), ("gregarious", "sociable", "reclusive", "alone"), ("hackneyed", "clichéd", "original", "common"),
    ("haughty", "arrogant", "modest", "proud"), ("impecunious", "penniless", "wealthy", "rich"), ("imperturbable", "unflappable", "excitable", "calm"),
    ("impetuous", "impulsive", "deliberate", "speed"), ("incessant", "ceaseless", "intermittent", "freq"), ("indigenous", "native", "foreign", "born"),
    ("indolent", "lazy", "industrious", "work"), ("ineffable", "indescribable", "expressible", "speak"), ("inimical", "harmful", "favourable", "health"),
    ("innocuous", "harmless", "injurious", "danger"), ("insipid", "bland", "flavourful", "bore"), ("intransigent", "uncompromising", "flexible", "flex"),
    ("inundate", "flood", "drain", "much"), ("irascible", "irritable", "even-tempered", "calm"), ("judicious", "wise", "imprudent", "wise"),
    ("laconic", "terse", "verbose", "short"), ("languid", "listless", "vigorous", "energy"), ("lucrative", "profitable", "unprofitable", "money"),
    ("magnanimous", "generous", "petty", "kind"), ("malleable", "pliable", "rigid", "flex"), ("mendacious", "lying", "truthful", "honest"),
    ("munificent", "bountiful", "miserly", "money"), ("nefarious", "wicked", "virtuous", "good"),
    ("nonchalant", "unconcerned", "anxious", "calm"), ("obdurate", "stubborn", "yielding", "flex"), ("obsequious", "servile", "assertive", "obey"),
    ("onerous", "burdensome", "effortless", "hard"), ("ostentatious", "showy", "modest", "proud"), ("palpable", "tangible", "imperceptible", "clear"),
    ("parsimonious", "stingy", "lavish", "money"), ("pejorative", "derogatory", "complimentary", "praise"),
    ("perfunctory", "cursory", "thorough", "deep"), ("pernicious", "destructive", "beneficial", "health"), ("perspicacious", "perceptive", "obtuse", "wise"),
    ("placate", "pacify", "provoke", "calm"), ("plausible", "credible", "implausible", "sense"), ("precocious", "advanced", "backward", "grow"),
    ("prodigal", "wasteful", "thrifty", "money"), ("prolific", "productive", "unproductive", "fertile"), ("propensity", "tendency", "aversion", "want"),
    ("prosaic", "dull", "imaginative", "bore"), ("quiescent", "dormant", "active", "energy"), ("recalcitrant", "defiant", "compliant", "obey"),
    ("rectitude", "uprightness", "depravity", "honest"), ("redundant", "superfluous", "necessary", "important"), ("relegate", "demote", "promote", "rank"),
    ("reticent", "reserved", "forthcoming", "speak"), ("sagacious", "shrewd", "foolish", "wise"), ("salubrious", "healthy", "unwholesome", "health"),
    ("sanguine", "optimistic", "gloomy", "hope"), ("scrupulous", "conscientious", "unscrupulous", "care"), ("soporific", "sleep-inducing", "stimulating", "energy"),
    ("spurious", "false", "genuine", "real"), ("stoic", "impassive", "emotional", "calm"), ("succinct", "concise", "long-winded", "short"),
    ("superfluous", "unnecessary", "essential", "important"), ("surreptitious", "stealthy", "open", "hide"), ("tacit", "implied", "explicit", "clear"),
    ("temerity", "audacity", "timidity", "brave"), ("tenuous", "flimsy", "substantial", "strong"), ("trepidation", "fear", "confidence", "sure"),
    ("truculent", "defiant", "cooperative", "hostile"), ("ubiquitous", "omnipresent", "rare", "common"), ("vacillate", "waver", "persist", "sure"),
    ("venal", "corrupt", "incorruptible", "honest"), ("veracity", "truthfulness", "falsehood", "honest"), ("vindicate", "justify", "condemn", "innocent"),
    ("virulent", "malignant", "harmless", "danger"), ("vociferous", "clamorous", "silent", "speak"), ("wary", "cautious", "unwary", "care"),
    ("zealous", "fervent", "indifferent", "want"),
]

# (idiom, meaning, [three wrong meanings])
IDIOMS = [
    ("a blessing in disguise", "something good that first seemed bad", ["an unexpected visitor", "a hidden danger", "a false promise"]),
    ("a dime a dozen", "very common and of little value", ["very expensive", "rare and precious", "sold in bulk only"]),
    ("beat around the bush", "avoid coming to the point", ["work very hard", "search everywhere", "attack suddenly"]),
    ("bite the bullet", "face a painful situation bravely", ["speak without thinking", "eat in a hurry", "refuse to cooperate"]),
    ("break the ice", "make people feel comfortable at the start", ["end a friendship", "cause a quarrel", "reveal a secret"]),
    ("burn the midnight oil", "work late into the night", ["waste resources", "start a fire", "celebrate late"]),
    ("call a spade a spade", "speak frankly and directly", ["dig deep into a matter", "praise someone falsely", "refuse to decide"]),
    ("cry over spilt milk", "regret what cannot be undone", ["complain about food", "waste money", "weep for others"]),
    ("cut corners", "do something cheaply or carelessly", ["take a shortcut on a road", "reduce one's expenses wisely", "trim the edges"]),
    ("hit the nail on the head", "describe exactly what is right", ["make a serious mistake", "work as a carpenter", "start a fight"]),
    ("let the cat out of the bag", "reveal a secret by mistake", ["set someone free", "cause confusion", "avoid responsibility"]),
    ("once in a blue moon", "very rarely", ["every month", "at night", "suddenly"]),
    ("a red-letter day", "a memorable and important day", ["a public holiday only", "a day of danger", "a day of mourning"]),
    ("at the eleventh hour", "at the last possible moment", ["at eleven o'clock", "too early", "in the middle of the night"]),
    ("bear the brunt", "suffer the main impact of something", ["carry a heavy load", "behave rudely", "take the credit"]),
    ("in hot water", "in trouble", ["in a hurry", "feeling ill", "very popular"]),
    ("a white elephant", "a costly possession that is useless", ["a rare animal", "a generous gift", "a great achievement"]),
    ("to smell a rat", "to suspect something is wrong", ["to find something dirty", "to feel sick", "to discover treasure"]),
    ("to turn a deaf ear", "to refuse to listen", ["to become deaf", "to whisper", "to listen carefully"]),
    ("to throw cold water on", "to discourage a plan or idea", ["to cool someone down", "to clean thoroughly", "to start a project"]),
    ("to take with a pinch of salt", "to accept with doubt", ["to accept fully", "to make something tasty", "to reject angrily"]),
    ("to see eye to eye", "to agree fully", ["to stare at someone", "to quarrel", "to meet face to face"]),
    ("to be on cloud nine", "to be extremely happy", ["to be confused", "to be very tired", "to be in danger"]),
    ("to pull someone's leg", "to tease or joke with someone", ["to hurt someone", "to help someone walk", "to trip someone"]),
    ("to spill the beans", "to reveal secret information", ["to waste food", "to make a mistake", "to start cooking"]),
    ("a wild goose chase", "a hopeless search", ["a hunting trip", "an exciting race", "a planned journey"]),
    ("by hook or by crook", "by any means, fair or unfair", ["by fishing", "honestly only", "with great difficulty"]),
    ("to add fuel to the fire", "to make a bad situation worse", ["to help solve a problem", "to cook food", "to save energy"]),
    ("to keep the ball rolling", "to keep something going", ["to play football", "to stop an activity", "to waste time"]),
    ("to be in the same boat", "to be in the same difficult situation", ["to travel together", "to own a boat", "to compete"]),
    ("a bolt from the blue", "a sudden, unexpected event", ["a thunderstorm", "a planned attack", "a bright idea"]),
    ("to cost an arm and a leg", "to be very expensive", ["to cause injury", "to be cheap", "to require hard labour"]),
    ("to face the music", "to accept the consequences of one's actions", ["to enjoy a concert", "to sing in public", "to avoid blame"]),
    ("to get cold feet", "to become nervous and back out", ["to catch a cold", "to walk in snow", "to become very calm"]),
    ("to go the extra mile", "to make more effort than expected", ["to travel far", "to waste time", "to give up halfway"]),
    ("to hit the sack", "to go to bed", ["to box", "to lose a job", "to pack quickly"]),
    ("to keep at arm's length", "to avoid becoming close to someone", ["to hold someone tightly", "to protect someone", "to measure distance"]),
    ("to leave no stone unturned", "to try every possible means", ["to build a wall", "to give up", "to search carelessly"]),
    ("to nip in the bud", "to stop something at an early stage", ["to grow plants", "to encourage growth", "to delay action"]),
    ("to be at loggerheads", "to be in strong disagreement", ["to be close friends", "to be confused", "to be at work"]),
    ("to rest on one's laurels", "to be satisfied with past success and stop trying", ["to sleep well", "to win a prize", "to work harder"]),
    ("to rub salt into the wound", "to make someone's pain worse", ["to heal quickly", "to cook carefully", "to help someone"]),
    ("to sit on the fence", "to avoid taking sides", ["to rest outdoors", "to build a fence", "to decide quickly"]),
    ("to steal the show", "to attract the most attention", ["to rob a theatre", "to cancel an event", "to perform badly"]),
    ("to take the bull by the horns", "to deal with a problem directly", ["to fight an animal", "to avoid danger", "to act cruelly"]),
    ("the lion's share", "the largest part", ["a small portion", "an equal share", "a brave act"]),
    ("to wash one's hands of", "to refuse further responsibility", ["to become clean", "to accept blame", "to welcome someone"]),
    ("Achilles' heel", "a weak point", ["great strength", "a foot injury", "a hero's courage"]),
    ("to bury the hatchet", "to make peace", ["to hide a weapon", "to start a war", "to dig a grave"]),
    ("to make both ends meet", "to manage on limited income", ["to tie a rope", "to finish a journey", "to become rich"]),
]

# (topic, sentence with error/choice, correct, [three wrong], explanation)
CORRECTION = [
    ("Sentence correction", "Choose the correct sentence.", "Neither of the two candidates was selected.", ["Neither of the two candidates were selected.", "None of the two candidates was selected.", "Neither of the two candidate was selected."], "'Neither' is singular; for two people use 'neither', not 'none'."),
    ("Sentence correction", "Choose the correct sentence.", "Scarcely had he entered the room when the lights went out.", ["Scarcely had he entered the room than the lights went out.", "Scarcely he had entered the room when the lights went out.", "Scarcely did he entered the room when the lights went out."], "'Scarcely … when' with inversion."),
    ("Sentence correction", "Choose the correct sentence.", "It is high time we took action.", ["It is high time we take action.", "It is high time we will take action.", "It is high time we have taken action."], "'It is high time' is followed by the past tense."),
    ("Sentence correction", "Choose the correct sentence.", "He is one of those officers who work late.", ["He is one of those officers who works late.", "He is one of those officer who work late.", "He is one of those officers which work late."], "The relative clause refers to 'officers' (plural)."),
    ("Sentence correction", "Choose the correct sentence.", "The committee has submitted its report.", ["The committee have submitted its report.", "The committee has submitted their report.", "The committee has submitted it's report."], "Committee acting as one unit takes singular verb and 'its'."),
    ("Sentence correction", "Choose the correct sentence.", "Had he worked harder, he would have succeeded.", ["If he would have worked harder, he would have succeeded.", "Had he worked harder, he would succeed.", "Had he work harder, he would have succeeded."], "Inverted third conditional: Had + past participle … would have + past participle."),
    ("Sentence correction", "Choose the correct sentence.", "Not only did she apply, but she was also selected.", ["Not only she applied, but she was also selected.", "Not only did she applied, but she was also selected.", "Not only she did apply, but also she was selected."], "Inversion after 'Not only' at the start."),
    ("Sentence correction", "Choose the correct sentence.", "I prefer reading to watching television.", ["I prefer reading than watching television.", "I prefer to read than watching television.", "I prefer reading rather to watching television."], "'Prefer A to B' with matching forms."),
    ("Sentence correction", "Choose the correct sentence.", "The data were collected over two years.", ["The datas were collected over two years.", "The data was collecting over two years.", "The data were collect over two years."], "In formal usage 'data' is plural."),
    ("Sentence correction", "Choose the correct sentence.", "She has lived in Pokhara since 2075.", ["She lives in Pokhara since 2075.", "She is living in Pokhara since 2075.", "She has lived in Pokhara from 2075."], "Present perfect with 'since' + point in time."),
    ("Sentence correction", "Choose the correct sentence.", "No sooner had the minister arrived than the protest began.", ["No sooner did the minister arrive when the protest began.", "No sooner the minister had arrived than the protest began.", "No sooner had the minister arrived then the protest began."], "'No sooner … than' with inversion."),
    ("Sentence correction", "Choose the correct sentence.", "Each of the files has been checked.", ["Each of the files have been checked.", "Each of the file has been checked.", "Each of the files were checked."], "'Each' takes a singular verb."),
    ("Sentence correction", "Choose the correct sentence.", "He denied having taken the money.", ["He denied to have taken the money.", "He denied that he has took the money.", "He denied having took the money."], "'Deny' is followed by -ing."),
    ("Sentence correction", "Choose the correct sentence.", "The number of tourists has increased this year.", ["The number of tourists have increased this year.", "A number of tourists has increased this year.", "The numbers of tourist has increased this year."], "'The number of' takes a singular verb."),
    ("Sentence correction", "Choose the correct sentence.", "Unless you hurry, you will miss the bus.", ["Unless you do not hurry, you will miss the bus.", "Unless you will hurry, you will miss the bus.", "Unless you hurried, you will miss the bus."], "'Unless' already means 'if not'; no extra negative."),
    ("Sentence correction", "Choose the correct sentence.", "Between you and me, the plan is weak.", ["Between you and I, the plan is weak.", "Between you and myself, the plan is weak.", "Among you and me, the plan is weak."], "A preposition takes the object pronoun 'me'."),
    ("Sentence correction", "Choose the correct sentence.", "Hardly anyone attended the meeting.", ["Hardly no one attended the meeting.", "Hardly anyone didn't attend the meeting.", "Hardly nobody attended the meeting."], "Avoid double negatives with 'hardly'."),
    ("Sentence correction", "Choose the correct sentence.", "The furniture was arranged neatly.", ["The furnitures were arranged neatly.", "The furniture were arranged neatly.", "The furnitures was arranged neatly."], "'Furniture' is uncountable."),
    ("Sentence correction", "Choose the correct sentence.", "He has been absent since Monday.", ["He is absent since Monday.", "He has been absent from Monday.", "He was absent since Monday."], "Present perfect continuous/perfect with 'since'."),
    ("Sentence correction", "Choose the correct sentence.", "The officer as well as his assistants was praised.", ["The officer as well as his assistants were praised.", "The officer as well as his assistants have been praised.", "The officer as well as his assistant were praised."], "Verb agrees with the first subject when 'as well as' is used."),
    ("Error spotting", "Identify the part with an error: (A) Each of the boys / (B) have completed / (C) his assignment / (D) on time.", "B", ["A", "C", "D"], "'Each' needs 'has completed'."),
    ("Error spotting", "Identify the part with an error: (A) He is senior / (B) than me / (C) in the office / (D) by two years.", "B", ["A", "C", "D"], "'Senior' takes 'to', not 'than'."),
    ("Error spotting", "Identify the part with an error: (A) One should / (B) respect / (C) his elders / (D) always.", "C", ["A", "B", "D"], "Use 'one's elders' to keep the pronoun consistent."),
    ("Error spotting", "Identify the part with an error: (A) I have been / (B) waiting here / (C) since two hours / (D) for the bus.", "C", ["A", "B", "D"], "Use 'for two hours' with a period of time."),
    ("Error spotting", "Identify the part with an error: (A) The scenery / (B) of Pokhara / (C) are / (D) breathtaking.", "C", ["A", "B", "D"], "'Scenery' is uncountable: 'is'."),
    ("Error spotting", "Identify the part with an error: (A) He told / (B) that he / (C) would come / (D) the next day.", "A", ["B", "C", "D"], "'Told' needs an object (told me) or use 'said'."),
    ("Error spotting", "Identify the part with an error: (A) No sooner / (B) did he reach / (C) the station / (D) when the train left.", "D", ["A", "B", "C"], "'No sooner' pairs with 'than'."),
    ("Error spotting", "Identify the part with an error: (A) The quality / (B) of these mangoes / (C) are not / (D) good.", "C", ["A", "B", "D"], "Subject is 'quality' (singular): 'is not'."),
    ("Error spotting", "Identify the part with an error: (A) She is / (B) more cleverer / (C) than / (D) her sister.", "B", ["A", "C", "D"], "Double comparative; use 'cleverer' or 'more clever'."),
]

# (correct spelling, [three misspellings])
SPELLING = [
    ("accommodate", ["accomodate", "acommodate", "accommadate"]), ("embarrass", ["embarass", "embarras", "embbarrass"]),
    ("occurrence", ["occurence", "ocurrence", "occurrance"]), ("necessary", ["neccessary", "necesary", "neccesary"]),
    ("committee", ["commitee", "comittee", "committe"]), ("millennium", ["millenium", "milennium", "millenneum"]),
    ("conscientious", ["conscientous", "consciencious", "consientious"]), ("bureaucracy", ["beaurocracy", "bureacracy", "bureaucrasy"]),
    ("entrepreneur", ["entrepeneur", "enterpreneur", "entrepreneure"]), ("parliament", ["parliment", "parlament", "parliamint"]),
    ("questionnaire", ["questionaire", "questionnair", "questionnare"]), ("privilege", ["priviledge", "privelege", "privilage"]),
    ("liaison", ["liason", "liaisson", "laison"]), ("maintenance", ["maintainance", "maintenence", "maintanance"]),
    ("perseverance", ["perseverence", "perserverance", "persaverance"]), ("recommend", ["reccommend", "recomend", "reccomend"]),
    ("separate", ["seperate", "separete", "seperete"]), ("occasionally", ["occassionally", "ocasionally", "occasionaly"]),
    ("guarantee", ["guarentee", "garantee", "gaurantee"]), ("harass", ["harrass", "haras", "harras"]),
    ("independent", ["independant", "indipendent", "independint"]), ("irresistible", ["irresistable", "iresistible", "irrisistible"]),
    ("conscience", ["concience", "conscence", "consience"]), ("definitely", ["definately", "definitly", "defenitely"]),
    ("lieutenant", ["leutenant", "lieutenent", "lieutinant"]), ("mischievous", ["mischievious", "mischevous", "mischeivous"]),
    ("pronunciation", ["pronounciation", "pronuncation", "prononciation"]), ("receive", ["recieve", "receeve", "receve"]),
    ("rhythm", ["rythm", "rhythem", "rhytm"]), ("threshold", ["threshhold", "thresold", "treshold"]),
    ("vacuum", ["vaccum", "vacum", "vaccuum"]), ("withhold", ["withold", "witthold", "withhould"]),
    ("hierarchy", ["heirarchy", "hierarcy", "hiearchy"]), ("exaggerate", ["exagerate", "exaggarate", "exxagerate"]),
    ("acquaintance", ["aquaintance", "acquaintence", "acquantance"]), ("fluorescent", ["florescent", "flourescent", "fluorecent"]),
    ("surveillance", ["surveilance", "survellance", "surveillence"]),
    ("pharaoh", ["pharoah", "pharoh", "pharaho"]), ("connoisseur", ["connoiseur", "conoisseur", "connoissuer"]),
]

# Harder comprehension passages
PASSAGES2 = [
    {"id": "P009", "title": "Policy and evidence", "text":
     "Public policy is too often made on the basis of intuition, ideology or the loudest voice in the room. Evidence-based policy asks a "
     "simpler question: what actually works? It draws on careful evaluation, pilot projects and data rather than assumptions. Yet evidence "
     "rarely speaks for itself. Data can be incomplete, studies may contradict one another, and what succeeds in one district may fail in "
     "another because of local institutions and culture. Moreover, policy choices involve values as well as facts; evidence can show the likely "
     "cost of a programme, but it cannot by itself decide whether that cost is worth bearing. The real contribution of evidence, therefore, is "
     "not to replace political judgement but to discipline it, forcing decision makers to state their assumptions openly and to revise them "
     "when results fall short of expectations.",
     "questions": [
         ("Core theme", "What is the central argument of the passage?", "Evidence should inform and discipline policy judgement rather than replace it.",
          ["Policy should be made only by experts using data.", "Political values should be removed from policy making.", "Pilot projects always succeed when scaled up."], "The last sentence states the argument."),
         ("Inference", "Why might a programme that worked in one district fail in another?", "Local institutions and culture differ.",
          ["The data were deliberately falsified.", "Evaluation is always too expensive.", "Pilot projects are never measured."], "Stated in the passage."),
         ("Issues raised", "According to the passage, what can evidence NOT do by itself?", "Decide whether a programme's cost is worth bearing",
          ["Estimate the likely cost of a programme", "Reveal what actually works", "Show that studies contradict one another"], "Values decide that question."),
         ("True/false", "Which statement is consistent with the passage?", "Decision makers should revise assumptions when results disappoint.",
          ["Intuition is a reliable basis for policy.", "Evidence always speaks for itself.", "Ideology and evidence never conflict."], "From the final sentence."),
         ("Language based", "In the passage, 'discipline' (last sentence) most nearly means:", "hold to a standard",
          ["punish", "replace", "weaken"], "Evidence holds judgement to account."),
     ]},
    {"id": "P010", "title": "The paradox of plenty", "text":
     "Countries rich in natural resources are not always the most prosperous. Economists call this the 'resource curse'. Large revenues from oil "
     "or minerals can push up the value of the national currency, making other exports less competitive, a phenomenon known as 'Dutch disease'. "
     "Resource income can also weaken the link between governments and citizens: a state that earns most of its money from a single commodity "
     "has less need to tax its people and therefore less reason to answer to them. Volatile commodity prices make budgets unpredictable, "
     "encouraging cycles of overspending and painful cuts. None of this is inevitable. Countries with strong institutions, transparent revenue "
     "management and savings funds for lean years have turned resource wealth into broad development. The curse, in other words, is less about "
     "the resources themselves than about the quality of governance that manages them.",
     "questions": [
         ("Fact finding", "What is 'Dutch disease', according to the passage?", "Resource revenues raising the currency's value and hurting other exports",
          ["A health crisis in mining areas", "A fall in commodity prices", "A rise in taxes on citizens"], "Defined in the passage."),
         ("Inference", "Why may resource-rich governments be less accountable to citizens?", "They depend less on taxing their citizens.",
          ["They hold more elections.", "Their citizens are wealthier.", "They spend nothing on public services."], "The link between tax and accountability."),
         ("Core theme", "What is the author's main conclusion?", "The resource curse depends mainly on the quality of governance.",
          ["Natural resources always harm development.", "Countries should stop exporting minerals.", "Commodity prices are always stable."], "Stated in the final sentence."),
         ("Issues raised", "Which measure does the passage say helps avoid the curse?", "Savings funds for lean years",
          ["Raising commodity exports quickly", "Abolishing taxes", "Fixing the exchange rate permanently"], "Listed among good practices."),
         ("Language based", "The word 'volatile' most nearly means:", "liable to change rapidly",
          ["steadily rising", "fixed by law", "very low"], "Volatile prices change unpredictably."),
     ]},
    {"id": "P011", "title": "Trust in institutions", "text":
     "Trust is the invisible infrastructure of a functioning state. When citizens believe that courts are impartial, that officials follow rules "
     "and that public money is spent honestly, they pay taxes more willingly, obey laws without constant enforcement and accept decisions they "
     "dislike. When trust erodes, every transaction becomes costly: people seek informal connections, demand guarantees and assume the worst. "
     "Rebuilding trust is slow. Grand announcements achieve little if a citizen's next visit to a government office ends in delay or a request for "
     "a bribe. Consistency matters more than spectacle; small, reliable experiences of fair treatment accumulate into confidence. Paradoxically, "
     "admitting mistakes openly can strengthen trust, because it signals that an institution values truth over its own image.",
     "questions": [
         ("Fact finding", "What happens, according to the passage, when trust erodes?", "Transactions become costly as people seek connections and guarantees.",
          ["Taxes are paid more willingly.", "Courts become more impartial.", "Laws are obeyed without enforcement."], "Stated in the passage."),
         ("Inference", "Why does the author say 'consistency matters more than spectacle'?", "Repeated fair experiences build confidence more than announcements do.",
          ["Public events are too expensive.", "Citizens dislike all government programmes.", "Officials should avoid publicity entirely."], "Explained in the following sentence."),
         ("Issues raised", "What does the author describe as paradoxical?", "Admitting mistakes can increase trust.",
          ["Courts can be impartial.", "Taxes can be paid willingly.", "Trust can be rebuilt quickly."], "Final sentence."),
         ("Core theme", "Which title best suits the passage?", "Trust: the invisible infrastructure of the state",
          ["How to collect more taxes", "The history of courts", "Why officials take bribes"], "The opening sentence."),
         ("Language based", "The word 'erodes' most nearly means:", "gradually wears away",
          ["suddenly increases", "remains stable", "is restored"], "Erosion is gradual loss."),
     ]},
    {"id": "P012", "title": "Automation and work", "text":
     "Every wave of automation has provoked fears of mass unemployment, and every previous wave has, in the long run, created more jobs than it "
     "destroyed. Mechanised looms displaced weavers but cheapened cloth, raising demand and creating employment elsewhere. Today's technologies, "
     "however, differ in one respect: they increasingly perform cognitive tasks such as sorting documents, answering queries and analysing data. "
     "Optimists argue that new occupations will again emerge; sceptics reply that the transition may be fast enough, and the new jobs skilled "
     "enough, to leave many workers behind. Both may be right. The aggregate effect on employment could be positive while particular groups suffer "
     "heavy losses. The policy challenge is therefore less to resist technology than to manage the transition through education, retraining and "
     "social protection.",
     "questions": [
         ("Fact finding", "According to the passage, how do today's technologies differ from earlier automation?", "They increasingly perform cognitive tasks.",
          ["They are cheaper to install.", "They only replace manual labour.", "They create no new products."], "Stated directly."),
         ("Inference", "What does the example of mechanised looms illustrate?", "Automation can cut prices, raise demand and create jobs elsewhere.",
          ["Weavers became richer than before.", "Cloth production fell sharply.", "Automation always causes permanent unemployment."], "The example shows indirect job creation."),
         ("Core theme", "What does the author recommend?", "Managing the transition through education, retraining and social protection",
          ["Banning new technologies", "Ignoring the losers of change", "Returning to manual production"], "Final sentence."),
         ("True/false", "Which statement reflects the passage?", "Total employment may rise even while some groups lose heavily.",
          ["Every worker gains from automation.", "Sceptics and optimists cannot both be right.", "Past automation destroyed more jobs than it created."], "'Both may be right.'"),
         ("Language based", "The word 'aggregate' most nearly means:", "total",
          ["individual", "temporary", "negative"], "Aggregate = overall total."),
     ]},
]
