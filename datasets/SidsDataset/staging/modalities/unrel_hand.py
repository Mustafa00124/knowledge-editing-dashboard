"""Choice and yes/no versions of the unrelated (locality) questions,
2026-12-13. U: {prompt: (yes/no template, distractor 1, distractor 2)}.
{x} in the template takes an answer (reference for the true question,
distractor 1 for the false one); distractors are written like the
reference. Choice versions list the reference and both distractors.
"""
U = {}


def _add(rows):
    for line in rows.strip('\n').split('\n'):
        p, t, d1, d2 = [s.strip() for s in line.split(' || ')]
        U[p] = (t, d1, d2)


_add('''
On which country's islands does the Komodo dragon live? || Does the Komodo dragon live on the islands of {x}? || the Philippines || Malaysia
How many hours are in a day? || Are there {x} hours in a day? || 12 || 36
Which organ does tuberculosis mainly affect? || Does tuberculosis mainly affect {x}? || The liver || The kidneys
What is the largest ocean on Earth? || Is {x} the largest ocean on Earth? || the Atlantic Ocean || the Indian Ocean
In which season does influenza spread most in temperate countries? || Does influenza spread most in {x} in temperate countries? || Summer || Spring
Which gas makes up most of Earth's atmosphere? || Does {x} make up most of Earth's atmosphere? || oxygen || carbon dioxide
Which organ releases insulin into the blood? || Does {x} release insulin into the blood? || The liver || The spleen
How many sides does a triangle have? || Does a triangle have {x} sides? || 4 || 5
What is a group of lions called? || Is a group of lions called {x}? || A pack || A herd
What is the freezing point of water in degrees Fahrenheit? || Is the freezing point of water {x} degrees Fahrenheit? || 0 || 100
What does the giant panda mainly eat? || Does the giant panda mainly eat {x}? || Fish || Insects
Which animal is known as the king of the jungle? || Is {x} known as the king of the jungle? || the tiger || the elephant
What sound does a house cat make when it is content? || When it is content, does a house cat make this sound: {x}? || It hisses || It howls
What colour do you get by mixing blue and yellow? || Do you get {x} by mixing blue and yellow? || purple || orange
Which organ does the malaria parasite first multiply in? || Does the malaria parasite first multiply in {x}? || The lungs || The heart
What is the boiling point of water at sea level in degrees Celsius? || Is the boiling point of water at sea level {x} degrees Celsius? || 90 || 120
What does the green iguana mainly eat? || Does the green iguana mainly eat {x}? || Insects || Small mammals
What colour is chlorophyll? || Is chlorophyll {x}? || Red || Blue
Which kind of bacteria causes strep throat? || Does {x} cause strep throat? || Salmonella || Escherichia coli
Who developed the theory of evolution by natural selection? || Did {x} develop the theory of evolution by natural selection? || Isaac Newton || Gregor Mendel
What are the tusks of an elephant made of? || Are the tusks of an elephant made of {x}? || Keratin || Bone marrow
How many legs does an insect have? || Does an insect have {x} legs? || Eight || Four
What is the dance honeybees use to show where flowers are? || Is {x} the dance honeybees use to show where flowers are? || The circle dance || The spiral dance
What is the capital of Italy? || Is {x} the capital of Italy? || Milan || Florence
How is hepatitis C mainly spread? || Is hepatitis C mainly spread {x}? || Through coughing and sneezing || Through contaminated food
Which metal is liquid at room temperature? || Is {x} liquid at room temperature? || Iron || Aluminium
Which organ pumps blood around the body? || Does {x} pump blood around the body? || The liver || The lungs
How many days are in a leap year? || Are there {x} days in a leap year? || 365 || 364
Which continent do wild lions mainly live on? || Do wild lions mainly live in {x}? || South America || Australia
Who painted the Mona Lisa? || Did {x} paint the Mona Lisa? || Michelangelo || Raphael
In which US national park were wolves reintroduced in 1995? || Were wolves reintroduced in {x} in 1995? || Yosemite || Grand Canyon
What is the square root of 64? || Is the square root of 64 {x}? || 6 || 16
Which screening test checks for cervical cancer? || Does {x} check for cervical cancer? || The mammogram || The colonoscopy
Which response does adrenaline trigger? || Does adrenaline trigger {x}? || The rest-and-digest response || The immune response
What is the largest planet in the Solar System? || Is {x} the largest planet in the Solar System? || Saturn || Neptune
Which disease do deer ticks spread to people? || Do deer ticks spread {x} to people? || Malaria || Rabies
How many strings does a standard guitar have? || Does a standard guitar have {x} strings? || Four || Twelve
Which kind of organism produces penicillin? || Does {x} produce penicillin? || A bacterium (Streptomyces) || A seaweed (kelp)
What is H2O commonly called? || Is H2O commonly called {x}? || Salt || Hydrogen peroxide
What causes influenza? || Does {x} cause influenza? || A bacterium || A fungus
What causes tuberculosis? || Does {x} cause tuberculosis? || A virus || A fungus
What does haemoglobin carry around the body? || Does haemoglobin carry {x} around the body? || Glucose || Insulin
To which genus does the grey wolf belong? || Does the grey wolf belong to the genus {x}? || Vulpes || Felis
How many continents are there? || Are there {x} continents? || five || nine
Which animals is Madagascar famous for? || Is Madagascar famous for {x}? || Kangaroos || Pandas
Which planet is known as the Red Planet? || Is {x} known as the Red Planet? || Venus || Jupiter
Which family is the genus Felis in? || Is the genus Felis in {x}? || The dog family (Canidae) || The bear family (Ursidae)
What is the chemical symbol for sodium? || Is {x} the chemical symbol for sodium? || So || Sd
Who wrote Romeo and Juliet? || Did {x} write Romeo and Juliet? || Charles Dickens || Christopher Marlowe
Who discovered penicillin? || Did {x} discover penicillin? || Louis Pasteur || Robert Koch
Which organs do fish breathe with? || Do fish breathe with {x}? || Lungs || Skin pores
Which drug was the first antibiotic? || Was {x} the first antibiotic? || Aspirin || Insulin
What do we call two species that both benefit from living together? || Do we call two species that both benefit from living together {x}? || Parasites || Predators
What do caterpillars mostly feed on? || Do caterpillars mostly feed on {x}? || Nectar || Other insects
Which organ sits on top of each kidney? || Does {x} sit on top of each kidney? || The pancreas || The gallbladder
Which continent is Egypt in? || Is Egypt in {x}? || Asia || Europe
What is the deepest lake in the world? || Is {x} the deepest lake in the world? || Lake Superior || Lake Victoria
How many minutes are in an hour? || Are there {x} minutes in an hour? || 100 || 30
What do voles mainly eat? || Do voles mainly eat {x}? || Fish || Insects only
What are drugs used against diseases called? || Are drugs used against diseases called {x}? || Pesticides || Fertilisers
What kind of pathogen causes Crimean-Congo haemorrhagic fever? || Is Crimean-Congo haemorrhagic fever caused by {x}? || a bacterium || a fungus
How many days are there in a leap year? || Are there {x} days in a leap year? || 365 || 364
How many sides does a hexagon have? || Does a hexagon have {x} sides? || five || eight
What do adult green iguanas mainly eat? || Do adult green iguanas mainly eat {x}? || Insects || Small mammals
Which part of the body does strep throat infect? || Does strep throat infect {x}? || The stomach || The ears
Which is the largest land animal? || Is {x} the largest land animal? || The giraffe || The hippopotamus
What sweet food do honeybees make? || Do honeybees make {x}? || Maple syrup || Jam
Which organ does hepatitis C damage? || Does hepatitis C damage {x}? || The lungs || The kidneys
How is syphilis mainly spread? || Is syphilis mainly spread {x}? || Through coughing and sneezing || Through mosquito bites
What pattern does a zebra's coat have? || Does a zebra's coat have {x}? || Brown spots || Grey patches
What is a group of wolves called? || Is a group of wolves called {x}? || A pride || A flock
What does HPV stand for? || Does HPV stand for {x}? || Human parainfluenza virus || Hepatitis P virus
What does the kidney filter out of the blood to make urine? || Does the kidney filter {x} out of the blood to make urine? || Red blood cells || Oxygen
What do male deer grow and shed each year? || Do male deer grow and shed {x} each year? || Tusks || Horns that never fall off
Who discovered penicillin in 1928? || Did {x} discover penicillin in 1928? || Louis Pasteur || Joseph Lister
What colour does neon glow in a sign? || Does neon glow {x} in a sign? || Blue || Green
What is vinegar mainly used for in the kitchen? || Is vinegar mainly used in the kitchen for {x}? || Frying || Thickening sauces
Which compound of sodium is table salt? || Is table salt {x}? || Sodium bicarbonate || Sodium hydroxide
What does iron form when it rusts? || Does iron form {x} when it rusts? || Iron sulfide || Iron chloride
How many elements are in the first row of the periodic table? || Are there {x} elements in the first row of the periodic table? || Eight || Four
In which unit is the weight of a diamond measured? || Is the weight of a diamond measured in {x}? || Ounces || Grains
Which chemist led the team that invented nylon? || Did {x} lead the team that invented nylon? || Linus Pauling || Leo Baekeland
Which metal is added to steel to make it stainless? || Is {x} added to steel to make it stainless? || Copper || Tin
Why is argon used inside light bulbs? || Is argon used inside light bulbs because of this: {x}? || It makes the light brighter || It is cheaper than air
Which is the lightest metal? || Is {x} the lightest metal? || Aluminium || Magnesium
Which fruit is famous for being rich in potassium? || Is {x} famous for being rich in potassium? || The apple || The strawberry
Which acid gives lemons their sour taste? || Does {x} give lemons their sour taste? || Acetic acid || Lactic acid
Which element gives bleach its strong smell? || Does {x} give bleach its strong smell? || Sulfur || Nitrogen
In which kind of engine is petrol burned? || Is petrol burned in {x}? || A steam engine || A jet engine only
In which body fluid is urea mainly found? || Is urea mainly found in {x}? || Saliva || Tears
What colour is pure copper? || Is pure copper {x}? || Silver-grey || Yellow
Which element is named after the state of California? || Is {x} named after the state of California? || Americium || Berkelium
Who developed the Haber process together with Carl Bosch? || Did {x} develop the Haber process together with Carl Bosch? || Walther Nernst || Wilhelm Ostwald
What is the chemical formula of water? || Is {x} the chemical formula of water? || CO2 || H2O2
In which column of the periodic table are the alkali metals? || Are the alkali metals in {x}? || The last column (group 18) || The second column (group 2)
Which noble gas is used to fill party balloons? || Is {x} used to fill party balloons? || Neon || Argon
Which precious metal is used to make traditional cutlery? || Is {x} used to make traditional cutlery? || Platinum || Gold
Which two elements did Marie Curie discover? || Did Marie Curie discover {x}? || Uranium and thorium || Radon and helium
Which metal is used to plate Olympic first-place medals? || Is {x} used to plate Olympic first-place medals? || Silver || Bronze
In which country is the University of Bologna? || Is the University of Bologna in {x}? || Spain || France
In which country is Uppsala University? || Is Uppsala University in {x}? || Norway || Denmark
Which metal is a liquid at room temperature? || Is {x} a liquid at room temperature? || Iron || Aluminium
Which gas makes up most of the air? || Does {x} make up most of the air? || Oxygen || Carbon dioxide
What colour does a base turn litmus paper? || Does a base turn litmus paper {x}? || Red || Green
Which group of the periodic table holds the noble gases? || Does {x} of the periodic table hold the noble gases? || Group 1 || Group 14
What is the pH of pure water? || Is the pH of pure water {x}? || 0 || 14
Which element does sodium react with to make table salt? || Does sodium react with {x} to make table salt? || Oxygen || Sulfur
Which element is found in every organic compound? || Is {x} found in every organic compound? || Nitrogen || Oxygen
What is an alloy? || Is an alloy {x}? || A pure chemical element || A compound of two gases
What does a catalyst do to a reaction? || Does a catalyst do this to a reaction: {x}? || Stops it || Reverses it
What is a mineral made of? || Is a mineral made of {x}? || Living cells || Only water
How many days are there in a week? || Are there {x} days in a week? || 5 || 10
What colour is ozone gas? || Is ozone gas {x}? || deep red || bright yellow
Who painted the ceiling of the Sistine Chapel? || Did {x} paint the ceiling of the Sistine Chapel? || Leonardo da Vinci || Raphael
Who designed the Statue of Liberty? || Did {x} design the Statue of Liberty? || Gustave Eiffel || Auguste Rodin
Which ocean is the largest? || Is {x} the largest ocean? || the Atlantic Ocean || the Indian Ocean
Roughly what share of the air is argon? || Is argon roughly this share of the air: {x}? || About half || About one fifth
Which kind of battery powers most phones? || Do {x} power most phones? || Lead-acid batteries || Alkaline batteries
What colour flame does potassium give? || Does potassium give a {x} flame? || Green || Bright red
Which vitamin is lemon juice rich in? || Is lemon juice rich in {x}? || Vitamin D || Vitamin B12
In which kind of car headlight is xenon used? || Is xenon used in {x}? || Halogen headlights || LED headlights
What is household bleach mainly used for? || Is household bleach mainly used for {x}? || Cooking || Painting walls
What is petrol called in the United States? || Is petrol called {x} in the United States? || Kerosene || Diesel
In which country was Friedrich Wöhler born? || Was Friedrich Wöhler born in {x}? || France || Sweden
Which period of prehistory is named after bronze? || Is {x} named after bronze? || The Iron Age || The Stone Age
Which two gases are combined in the Haber process? || Are {x} combined in the Haber process? || Oxygen and hydrogen || Nitrogen and oxygen
From which plant is most table sugar made? || Is most table sugar made from {x}? || Maize || Wheat
In which city is Barclays headquartered? || Is Barclays headquartered in {x}? || Manchester || Edinburgh
In which city is the Bank of Japan headquartered? || Is the Bank of Japan headquartered in {x}? || Osaka || Kyoto
Under what name did the creator of bitcoin publish its white paper? || Did the creator of bitcoin publish its white paper under the name {x}? || Vitalik Buterin || Hal Finney
Who has been the chief executive of JPMorgan Chase since 2006? || Has {x} been the chief executive of JPMorgan Chase since 2006? || Lloyd Blankfein || Warren Buffett
In which German city is Volkswagen headquartered? || Is Volkswagen headquartered in {x}? || Munich || Stuttgart
In which South Korean city is Samsung headquartered? || Is Samsung headquartered in {x}? || Busan || Incheon
Which smartphone does Apple make? || Does Apple make {x}? || The Galaxy || The Pixel
Which hybrid car is Toyota known for? || Is Toyota known for {x}? || The Leaf || The Insight
What is the currency of Canada? || Is {x} the currency of Canada? || The US dollar || The pound sterling
Who proposed the Ethereum blockchain? || Did {x} propose the Ethereum blockchain? || Satoshi Nakamoto || Charlie Lee
What is the ISO code of the Swiss franc? || Is {x} the ISO code of the Swiss franc? || SFR || SWF
In which year was Dogecoin created? || Was Dogecoin created in {x}? || 2009 || 2017
What is the symbol of the Indian rupee? || Is {x} the symbol of the Indian rupee? || ¥ || ₩
''')

_add('''
Which Spanish city gave Santander its name? || Did the Spanish city of {x} give Santander its name? || Bilbao || Valencia
In which year did Microsoft acquire LinkedIn? || Did Microsoft acquire LinkedIn in {x}? || 2012 || 2019
In which US state is Nvidia headquartered? || Is Nvidia headquartered in {x}? || Texas || Washington
In which year did Facebook buy Instagram? || Did Facebook buy Instagram in {x}? || 2010 || 2016
What is the name of Honda's luxury car brand? || Is {x} the name of Honda's luxury car brand? || Lexus || Infiniti
Who co-founded LinkedIn? || Did {x} co-found LinkedIn? || Jack Dorsey || Larry Page
What does CFO stand for? || Does CFO stand for {x}? || Chief facilities officer || Corporate funding officer
Which central bank sets interest rates for the United Kingdom? || Does {x} set interest rates for the United Kingdom? || The European Central Bank || The Royal Mint
In which year was bitcoin launched? || Was bitcoin launched in {x}? || 2001 || 2015
What is the currency of Japan? || Is {x} the currency of Japan? || The yuan || The won
In which country is Sydney? || Is Sydney in {x}? || New Zealand || Canada
What is the capital of Japan? || Is {x} the capital of Japan? || Osaka || Kyoto
Which country is the DAX the stock index of? || Is the DAX the stock index of {x}? || France || Switzerland
In which country is Lyon? || Is Lyon in {x}? || Belgium || Switzerland
In which country is Milan? || Is Milan in {x}? || Spain || France
Which central bank sets interest rates in the euro area? || Does {x} set interest rates in the euro area? || The Bundesbank || The Bank of England
Which was the first decentralized cryptocurrency? || Was {x} the first decentralized cryptocurrency? || Ether || Dogecoin
What is the process of creating new bitcoins called? || Is the process of creating new bitcoins called {x}? || Minting || Printing
What is the name of the technology that records decentralized cryptocurrency transactions? || Is {x} the name of the technology that records decentralized cryptocurrency transactions? || A spreadsheet || A mainframe
What is the currency of India? || Is {x} the currency of India? || The Pakistani rupee || The taka
Who usually controls a private commercial bank? || Is a private commercial bank usually controlled by {x}? || The government || Its customers
What is a company that buys another called? || Is a company that buys another called {x}? || The target || The subsidiary
What does CEO stand for? || Does CEO stand for {x}? || Chief engineering officer || Company executive organiser
What is a company controlled by another company called? || Is a company controlled by another company called {x}? || A parent company || A holding company
Which Japanese city is famous for its castle and its street food? || Is {x} the Japanese city famous for its castle and its street food? || Sapporo || Nagoya
What do two firms selling the same product to the same customers do? || Do two firms selling the same product to the same customers do this: {x}? || They merge || They own each other
Who keeps the accounts of a company? || Does {x} keep the accounts of a company? || Its marketing department || Its customers
Which symbol is used for the Japanese yen? || Is {x} the symbol used for the Japanese yen? || € || £
In which year did BHP merge with Billiton? || Did BHP merge with Billiton in {x}? || 1995 || 2008
How many minutes are there in an hour? || Are there {x} minutes in an hour? || 100 || 30
What animal appears on the tail of Qantas aircraft? || Does {x} appear on the tail of Qantas aircraft? || a koala || an emu
In which city is the Bank of Canada? || Is the Bank of Canada in {x}? || Toronto || Montreal
On which blockchain is ether the native currency? || Is ether the native currency of the {x} blockchain? || Bitcoin || Solana
Which central bank issues the Swiss franc? || Does {x} issue the Swiss franc? || The European Central Bank || The Bank of Zurich
Which dog breed appears on the Dogecoin logo? || Does {x} appear on the Dogecoin logo? || The Labrador || The Corgi
Which central bank issues the Indian rupee? || Does {x} issue the Indian rupee? || The State Bank of India || The Bank of Bombay
In which country is Santander headquartered? || Is Santander headquartered in {x}? || Portugal || Mexico
Who founded Microsoft with Bill Gates? || Did {x} found Microsoft with Bill Gates? || Steve Wozniak || Steve Ballmer
What kind of chips is Nvidia best known for? || Is Nvidia best known for {x}? || Memory chips (RAM) || Mobile phone modems
Who founded Facebook? || Did {x} found Facebook? || Jack Dorsey || Larry Page
In which country is Honda headquartered? || Is Honda headquartered in {x}? || South Korea || China
What kind of website is LinkedIn? || Is LinkedIn {x}? || A video-sharing site || An online shop
In which US state is Microsoft headquartered? || Is Microsoft headquartered in {x}? || California || Oregon
Which Indian state is Thiruvananthapuram the capital of? || Is Thiruvananthapuram the capital of {x}? || Tamil Nadu || Karnataka
What is the chemical symbol for gold? || Is {x} the chemical symbol for gold? || Ag || Go
In which US state is Mount Hood located? || Is Mount Hood located in {x}? || Washington || Idaho
In which country is Bergen located? || Is Bergen located in {x}? || Sweden || Denmark
Who wrote the play Hamlet? || Did {x} write the play Hamlet? || Christopher Marlowe || Ben Jonson
Of which country is Bamako the capital? || Is Bamako the capital of {x}? || Senegal || Niger
Which planet is closest to the Sun? || Is {x} the planet closest to the Sun? || Venus || Mars
In what year was the Space Needle completed? || Was the Space Needle completed in {x}? || 1972 || 1955
What is the largest organ of the human body? || Is {x} the largest organ of the human body? || the liver || the brain
Into which sea does the Danube drain? || Does the Danube drain into {x}? || The North Sea || The Adriatic Sea
In what year did the Berlin Wall fall? || Did the Berlin Wall fall in {x}? || 1991 || 1985
Who designed the Gateway Arch? || Did {x} design the Gateway Arch? || Frank Lloyd Wright || I. M. Pei
In which US state is the Hollywood Sign located? || Is the Hollywood Sign located in {x}? || Nevada || New York
Which US state is Mammoth Cave in? || Is Mammoth Cave in {x}? || Tennessee || Virginia
Which Indian state is Panaji the capital of? || Is Panaji the capital of {x}? || Kerala || Maharashtra
What kind of lava does Mauna Loa mainly erupt? || Does Mauna Loa mainly erupt {x}? || Sticky rhyolitic lava || Thick andesitic lava
In which country is Durban located? || Is Durban located in {x}? || Kenya || Australia
Which country is the Sognefjord in? || Is the Sognefjord in {x}? || Sweden || Iceland
What is the capital of France? || Is {x} the capital of France? || Lyon || Marseille
Which ocean does Kenya border? || Does Kenya border {x}? || The Atlantic Ocean || The Pacific Ocean
What is the capital of Lesotho? || Is {x} the capital of Lesotho? || Mbabane || Gaborone
Into which sea does the Elbe drain? || Does the Elbe drain into {x}? || The Baltic Sea || The Black Sea
What is the capital of Australia? || Is {x} the capital of Australia? || Sydney || Melbourne
Which desert is the largest hot desert in the world? || Is {x} the largest hot desert in the world? || the Gobi || the Kalahari
In which US state is Mount St. Helens located? || Is Mount St. Helens located in {x}? || Oregon || Idaho
Which sea lies between southern Europe and North Africa? || Does {x} lie between southern Europe and North Africa? || the Black Sea || the Red Sea
What is the name of the flat-topped mountain that overlooks Cape Town? || Is {x} the flat-topped mountain that overlooks Cape Town? || Kilimanjaro || Ayers Rock
What is the largest planet in the solar system? || Is {x} the largest planet in the solar system? || Saturn || Neptune
Which Pennsylvania city lies where the Allegheny and Monongahela rivers meet? || Does {x} lie where the Allegheny and Monongahela rivers meet? || Philadelphia || Harrisburg
Which large salt lake lies near Salt Lake City? || Does {x} lie near Salt Lake City? || the Dead Sea || Lake Tahoe
What is the name of the barrier-island city that lies across Biscayne Bay from Miami? || Is {x} the barrier-island city that lies across Biscayne Bay from Miami? || Key West || Palm Beach
Which gas do plants absorb from the air for photosynthesis? || Do plants absorb {x} from the air for photosynthesis? || oxygen || nitrogen
What is the capital of Canada? || Is {x} the capital of Canada? || Toronto || Vancouver
How many legs does a spider have? || Does a spider have {x} legs? || six || ten
In which months does Mumbai get its heaviest rain? || Does Mumbai get its heaviest rain from {x}? || December to March || March to May
In which month does Santiago have its summer solstice? || Does Santiago have its summer solstice in {x}? || June || March
What is the square root of 81? || Is the square root of 81 {x}? || eight || eleven
Which metal has the chemical symbol Fe? || Does {x} have the chemical symbol Fe? || lead || copper
Which city is the capital of Norway? || Is {x} the capital of Norway? || Bergen || Stockholm
How many strings does a standard violin have? || Does a standard violin have {x} strings? || six || five
What is the capital of Portugal? || Is {x} the capital of Portugal? || Porto || Madrid
What is the hardest natural substance? || Is {x} the hardest natural substance? || quartz || granite
What is the largest mammal? || Is {x} the largest mammal? || the African elephant || the giraffe
In which Indian state is the city of Udupi? || Is the city of Udupi in {x}? || Kerala || Goa
In which country is Vienna? || Is Vienna in {x}? || Germany || Switzerland
Which sea lies on Morocco's north coast? || Does {x} lie on Morocco's north coast? || The Red Sea || The Black Sea
What is the capital of Brazil? || Is {x} the capital of Brazil? || Rio de Janeiro || São Paulo
Which island did Claudius invade in AD 43? || Did Claudius invade {x} in AD 43? || Sicily || Ireland
Which river flows through Egypt? || Does {x} flow through Egypt? || The Euphrates || The Congo
Which emperor began building the Colosseum? || Did {x} begin building the Colosseum? || Nero || Hadrian
Which English king was Anne Boleyn married to? || Was Anne Boleyn married to {x}? || Edward VI || Henry VII
At which battle was Napoleon finally defeated in 1815? || Was Napoleon finally defeated at {x} in 1815? || Austerlitz || Trafalgar
Who assassinated Abraham Lincoln? || Did {x} assassinate Abraham Lincoln? || Lee Harvey Oswald || Charles Guiteau
In which year did the Titanic sink? || Did the Titanic sink in {x}? || 1905 || 1920
Which amphitheatre did Titus inaugurate? || Did Titus inaugurate {x}? || The Arena of Verona || The amphitheatre of Pompeii
In which year did Germany invade Poland? || Did Germany invade Poland in {x}? || 1941 || 1914
Which river runs past Memphis in Egypt? || Does {x} run past Memphis in Egypt? || The Tigris || The Jordan
Which monument did Thutmose IV clear of sand, according to his Dream Stele? || According to his Dream Stele, did Thutmose IV clear {x} of sand? || The temple of Karnak || The tomb of Tutankhamun
Who was the mother of Nero? || Was {x} the mother of Nero? || Livia || Messalina
In which year was Lincoln assassinated? || Was Lincoln assassinated in {x}? || 1861 || 1870
In which year did Augustus become emperor? || Did Augustus become emperor in {x}? || 44 BC || AD 14
Which English king sealed Magna Carta? || Did {x} seal Magna Carta? || King Richard I || King Henry II
In which year did Anton Chekhov die? || Did Anton Chekhov die in {x}? || 1910 || 1895
In which year was Charles I executed? || Was Charles I executed in {x}? || 1660 || 1625
Who lives in Vatican City as its head of state? || Does {x} live in Vatican City as its head of state? || The Italian president || The Archbishop of Canterbury
In which year did the Second World War end? || Did the Second World War end in {x}? || 1944 || 1918
Where does the Great Pyramid stand? || Does the Great Pyramid stand at {x}? || Luxor || Saqqara
What is the capital of Mexico? || Is {x} the capital of Mexico? || Guadalajara || Monterrey
What is the capital of Peru? || Is {x} the capital of Peru? || Cusco || Bogotá
In which ocean is Tahiti? || Is Tahiti in {x}? || The Indian Ocean || The Atlantic Ocean
In which country is Genoa? || Is Genoa in {x}? || France || Spain
Which city hosted the founding conference of the United Nations? || Did {x} host the founding conference of the United Nations? || New York City || Geneva
Who was the first Roman emperor? || Was {x} the first Roman emperor? || Julius Caesar || Nero
In which year did the Second World War begin? || Did the Second World War begin in {x}? || 1914 || 1941
Which river flows through Thebes in Egypt? || Does {x} flow through Thebes in Egypt? || The Euphrates || The Jordan
Which pyramids stand at Giza? || Do {x} stand at Giza? || The Pyramids of Meroë || The Step Pyramid of Djoser
Who founded the Flavian dynasty? || Did {x} found the Flavian dynasty? || Augustus || Trajan
What is the capital of Poland? || Is {x} the capital of Poland? || Kraków || Prague
Who founded the city of Alexandria? || Did {x} found the city of Alexandria? || Julius Caesar || Ramesses II
Which empire built Cuzco as its capital? || Did {x} build Cuzco as its capital? || The Aztec Empire || The Maya civilisation
What was the capital of Japan before Tokyo? || Was {x} the capital of Japan before Tokyo? || Hiroshima || Sapporo
In which country is Kyoto? || Is Kyoto in {x}? || China || South Korea
What is the cathedral of Lyon called? || Is the cathedral of Lyon called {x}? || Notre-Dame Cathedral || Chartres Cathedral
In which year was the Declaration of Independence adopted? || Was the Declaration of Independence adopted in {x}? || 1789 || 1812
Between which two parties was the Treaty of Waitangi made? || Was the Treaty of Waitangi made between {x}? || the British Crown and France || Australia and New Zealand
In which year did Japan surrender? || Did Japan surrender in {x}? || 1943 || 1950
Which city did Titus capture in AD 70? || Did Titus capture {x} in AD 70? || Carthage || Alexandria
What is the capital of Germany? || Is {x} the capital of Germany? || Munich || Bonn
Which pyramid did Khufu build? || Did Khufu build {x}? || The Step Pyramid of Djoser || The Bent Pyramid
Which pharaoh was the father of Thutmose IV? || Was {x} the father of Thutmose IV? || Ramesses II || Akhenaten
During whose reign did the Great Fire of Rome happen in AD 64? || Did the Great Fire of Rome happen in AD 64 during the reign of {x}? || Augustus || Caligula
In which theatre was Lincoln shot? || Was Lincoln shot in {x}? || the Globe Theatre || Carnegie Hall
What was Augustus called before he became emperor? || Was Augustus called {x} before he became emperor? || Mark Antony || Brutus
In which century did the Black Death strike Europe? || Did the Black Death strike Europe in {x}? || The twelfth century || The sixteenth century
What profession did Anton Chekhov practise alongside his writing? || Did Anton Chekhov practise this profession alongside his writing: {x}? || Law (he was a lawyer) || Teaching (he was a teacher)
Who was the wife of King Charles I of England? || Was {x} the wife of King Charles I of England? || Catherine of Aragon || Anne of Cleves
Who designed the dome of St. Peter's Basilica? || Did {x} design the dome of St. Peter's Basilica? || Raphael || Christopher Wren
Which line opens Shakespeare's Sonnet 18? || Does Shakespeare's Sonnet 18 open with the line "{x}"? || Let me not to the marriage of true minds || My mistress' eyes are nothing like the sun
Which village was home to Monet's garden and lily pond? || Was {x} home to Monet's garden and lily pond? || Barbizon || Arles
Which city is the Museum of Modern Art in? || Is the Museum of Modern Art in {x}? || Chicago || Los Angeles
Who painted The Birth of Venus? || Did {x} paint The Birth of Venus? || Titian || Raphael
Which country is Hamlet the prince of? || Is Hamlet the prince of {x}? || Norway || Sweden
Who painted The Starry Night? || Did {x} paint The Starry Night? || Claude Monet || Paul Gauguin
Who painted The Night Watch? || Did {x} paint The Night Watch? || Johannes Vermeer || Frans Hals
Who wrote "A Book of Nonsense"? || Did {x} write "A Book of Nonsense"? || Lewis Carroll || Roald Dahl
Which country was Georges Braque from? || Was Georges Braque from {x}? || Spain || Belgium
Which part of a violin is drawn across the strings? || Is {x} the part of a violin drawn across the strings? || The bridge || The scroll
''')

_add('''
Which jazz musician was famous for playing the trumpet and singing "What a Wonderful World"? || Was {x} famous for playing the trumpet and singing "What a Wonderful World"? || Miles Davis || Duke Ellington
Which Paris district is the Moulin de la Galette in? || Is the Moulin de la Galette in {x}? || Le Marais || Montparnasse
How many sonnets did Shakespeare publish in 1609? || Did Shakespeare publish {x} sonnets in 1609? || 100 || 37
In which city is West Side Story set? || Is West Side Story set in {x}? || Chicago || Boston
What kind of animal is Moby Dick? || Is Moby Dick {x}? || A great white shark || A giant squid
Who is the hero of the Odyssey? || Is {x} the hero of the Odyssey? || Achilles || Aeneas
In which Italian city did Leonardo da Vinci begin the Mona Lisa? || Did Leonardo da Vinci begin the Mona Lisa in {x}? || Rome || Venice
Who composed the music for Schindler's List? || Did {x} compose the music for Schindler's List? || Hans Zimmer || Ennio Morricone
What is the first name of Frankenstein, the scientist in Mary Shelley's novel? || Is {x} the first name of Frankenstein, the scientist in Mary Shelley's novel? || Henry || William
Who wrote "A Book of Nonsense", full of limericks? || Did {x} write "A Book of Nonsense", full of limericks? || Lewis Carroll || Ogden Nash
Which Spanish artist co-founded Cubism? || Did the Spanish artist {x} co-found Cubism? || Salvador Dalí || Joan Miró
Which Monet painting gave Impressionism its name? || Did Monet's painting {x} give Impressionism its name? || Water Lilies || Haystacks
Which museum in Paris is the most visited in the world? || Is {x} the museum in Paris that is the most visited in the world? || The Musée d'Orsay || The Centre Pompidou
Who wrote A Christmas Carol? || Did {x} write A Christmas Carol? || Mark Twain || Jane Austen
In which country is the Louvre? || Is the Louvre in {x}? || Italy || Belgium
In which country is the Prado? || Is the Prado in {x}? || Portugal || Italy
How many lines does a haiku have? || Does a haiku have {x} lines? || Five || Fourteen
Which movement did Salvador Dalí belong to? || Did Salvador Dalí belong to {x}? || Impressionism || Cubism
Which family does the trumpet belong to? || Does the trumpet belong to the {x} family? || Woodwind || Percussion
What is a flute usually made of today? || Is a flute usually made of {x} today? || Plastic || Clay
Who painted Guernica? || Did {x} paint Guernica? || Joan Miró || Francisco Goya
Which metre has five pairs of syllables per line, unstressed then stressed? || Does {x} have five pairs of syllables per line, unstressed then stressed? || Trochaic tetrameter || Dactylic hexameter
What do two artists who work together on a piece do? || Do two artists who work together on a piece do this: {x}? || Compete || Plagiarise
What do we call the person who writes a book? || Do we call the person who writes a book {x}? || Its publisher || Its editor
What do two people who exchange letters do? || Do two people who exchange letters do this: {x}? || Negotiate || Debate
Which two rivers meet at Lyon? || Do {x} meet at Lyon? || The Seine and the Marne || The Loire and the Cher
What does a film editor do? || Does a film editor do this: {x}? || Writes the script || Operates the camera
Who illustrated the first edition of Alice in Wonderland? || Did {x} illustrate the first edition of Alice in Wonderland? || Beatrix Potter || Arthur Rackham
In which year was Cry, the Beloved Country first published? || Was Cry, the Beloved Country first published in {x}? || 1960 || 1935
On which day of the year does the picnic in Picnic at Hanging Rock take place? || Does the picnic in Picnic at Hanging Rock take place on {x}? || Christmas Day || New Year's Day
Which birds nested in the beard of the Old Man in Lear's limerick? || Did {x} nest in the beard of the Old Man in Lear's limerick? || Two eagles and a crow || A pair of doves
With which painter did Georges Braque found Cubism? || Did Georges Braque found Cubism with {x}? || Henri Matisse || Paul Cézanne
How many strings does a violin usually have? || Does a violin usually have {x} strings? || Six || Five
How many valves does a standard trumpet have? || Does a standard trumpet have {x} valves? || Two || Five
In which Paris museum is Bal du moulin de la Galette? || Is Bal du moulin de la Galette in {x}? || The Louvre || The Centre Pompidou
Which line opens Shakespeare's Sonnet 116? || Does Shakespeare's Sonnet 116 open with the line "{x}"? || Shall I compare thee to a summer's day || My mistress' eyes are nothing like the sun
In which year were Shakespeare's Sonnets first printed? || Were Shakespeare's Sonnets first printed in {x}? || 1623 || 1593
Who composed the music for West Side Story? || Did {x} compose the music for West Side Story? || Richard Rodgers || Stephen Sondheim
What is the name of the captain in Moby-Dick? || Is {x} the name of the captain in Moby-Dick? || Captain Nemo || Captain Hook
In which city does James Joyce's Ulysses take place? || Does James Joyce's Ulysses take place in {x}? || London || Paris
How many legs does a spider have? || Does a spider have {x} legs? || Six || Ten
Who played Oskar Schindler in Schindler's List? || Did {x} play Oskar Schindler in Schindler's List? || Ralph Fiennes || Ben Kingsley
In which year was Frankenstein first published? || Was Frankenstein first published in {x}? || 1831 || 1797
What colour is the stop sign? || Is the stop sign {x}? || Yellow || Blue
What do the numbers on opposite faces of a standard die add up to? || Do the numbers on opposite faces of a standard die add up to {x}? || Six || Eight
Which US government department has its headquarters in the Pentagon? || Does {x} have its headquarters in the Pentagon? || The Department of State || The Department of Justice
Which number sequence is named after Fibonacci? || Is {x} named after Fibonacci? || The Lucas sequence || The Catalan numbers
Which list of problems, each with a million-dollar prize, includes the Poincaré conjecture? || Is the Poincaré conjecture one of {x}? || Hilbert's problems || Landau's problems
How many books make up Euclid's Elements? || Do {x} books make up Euclid's Elements? || Ten || Seven
Who proved the four colour theorem in 1976? || Did {x} prove the four colour theorem in 1976? || Paul Erdős and Ronald Graham || John Conway and Richard Guy
Which museum holds most of the Rhind Papyrus? || Does {x} hold most of the Rhind Papyrus? || The Louvre || The Egyptian Museum in Cairo
What does UFC stand for? || Does UFC stand for {x}? || United Fighting Council || Universal Football Club
How many colours does a standard Rubik's Cube have? || Does a standard Rubik's Cube have {x} colours? || Four || Eight
Which way does the yield sign point? || Does the yield sign point {x}? || Upwards || To the left
Which chess piece moves only diagonally? || Does {x} move only diagonally? || The rook || The knight
Into which hot drinks are sugar cubes usually dropped? || Are sugar cubes usually dropped into {x}? || Hot soup || Hot chocolate only
What do bees store in honeycomb cells? || Do bees store {x} in honeycomb cells? || Water || Wax only
In a right triangle, what is the longest side called? || In a right triangle, is the longest side called {x}? || The adjacent side || The median
At which university was Andrew Wiles working when he proved the theorem? || Was Andrew Wiles working at {x} when he proved the theorem? || Harvard University || Oxford University
Which book by Isaac Newton set out his laws of motion? || Did Isaac Newton set out his laws of motion in {x}? || Opticks || Arithmetica Universalis
In which city was Leonhard Euler born? || Was Leonhard Euler born in {x}? || Zurich || Berlin
At which university did Gauss and Riemann both work? || Did Gauss and Riemann both work at {x}? || The University of Berlin || The University of Heidelberg
Which test for machine intelligence is named after Alan Turing? || Is {x} named after Alan Turing? || The Lovelace test || The Winograd test
How many sides does a pentagon have? || Does a pentagon have {x} sides? || Six || Four
How many faces does a tetrahedron have? || Does a tetrahedron have {x} faces? || Six || Three
How many sides does an octagon have? || Does an octagon have {x} sides? || Six || Ten
Which country was Carl Friedrich Gauss from? || Was Carl Friedrich Gauss from {x}? || France || Switzerland
At which university does Terence Tao work? || Does Terence Tao work at {x}? || MIT || Stanford University
Which script is Arabic written in? || Is Arabic written in {x}? || The Latin script || The Cyrillic script
In which country is Knossos? || Is Knossos in {x}? || Turkey || Cyprus
How many sides does a hexagon have? || Does a hexagon have {x} sides? || Five || Eight
How many faces does a square-based pyramid have? || Does a square-based pyramid have {x} faces? || Four || Six
How many sides does a triangle have? || Does a triangle have {x} sides? || Four || Two
How many diagonals does a triangle have? || Does a triangle have this many diagonals: {x}? || Three || One
What shape are the faces of a regular octahedron? || Are the faces of a regular octahedron {x}? || Squares || Regular pentagons
Which Indian mathematician collaborated with G. H. Hardy? || Did the Indian mathematician {x} collaborate with G. H. Hardy? || Aryabhata || Brahmagupta
Who is credited with the proof that there are infinitely many primes? || Is {x} credited with the proof that there are infinitely many primes? || Pythagoras || Archimedes
With which mathematician did Pierre de Fermat correspond about probability? || Did Pierre de Fermat correspond with {x} about probability? || René Descartes || Isaac Newton
What does a citation in a research paper point to? || Does a citation in a research paper point to {x}? || The paper's own appendix || The author's home page
Who is credited with inventing calculus together with Isaac Newton? || Is {x} credited with inventing calculus together with Isaac Newton? || René Descartes || Leonhard Euler
Which mathematician worked with Bertrand Russell on Principia Mathematica? || Did {x} work with Bertrand Russell on Principia Mathematica? || Ludwig Wittgenstein || Kurt Gödel
In the casino game craps, how many dice does the shooter roll? || In the casino game craps, does the shooter roll {x} dice? || Three || One
What is 3 cubed? || Is 3 cubed equal to {x}? || 9 || 81
Which Platonic solid has twenty triangular faces? || Does {x} have twenty triangular faces? || the regular octahedron || the regular dodecahedron
Which sport is fought in the UFC Octagon? || Is {x} fought in the UFC Octagon? || Sumo wrestling || Fencing
Who invented the Rubik's Cube? || Did {x} invent the Rubik's Cube? || Martin Gardner || Uwe Mèffert
What colour is the border of the yield sign? || Is the border of the yield sign {x}? || Blue || Green
How many squares are there on a chessboard? || Are there {x} squares on a chessboard? || 100 || 81
What is a sugar cube mostly made of? || Is a sugar cube mostly made of {x}? || Salt (sodium chloride) || Starch
Which insects build honeycombs? || Do {x} build honeycombs? || Ants || Termites
Who is the Pythagorean theorem named after? || Is the Pythagorean theorem named after {x}? || Euclid || Archimedes
In which year did Andrew Wiles announce his proof? || Did Andrew Wiles announce his proof in {x}? || 1985 || 2001
In which year did Andrew Wiles first publicly announce a proof of Fermat's Last Theorem? || Did Andrew Wiles first publicly announce a proof of Fermat's Last Theorem in {x}? || 1985 || 2001
Which university has the Lucasian chair of mathematics? || Does {x} have the Lucasian chair of mathematics? || The University of Oxford || The University of Edinburgh
What does the sum of the reciprocals of the squares equal? || Does the sum of the reciprocals of the squares equal {x}? || π/2 || 2
Which famous unsolved hypothesis is named after Bernhard Riemann? || Is {x} named after Bernhard Riemann? || The Goldbach conjecture || The continuum hypothesis
Which German cipher machine did Alan Turing help to break? || Did Alan Turing help to break the German cipher machine {x}? || Typex || Hagelin M-209
In which year did Michael Collins fly on Apollo 11? || Did Michael Collins fly on Apollo 11 in {x}? || 1967 || 1972
In which country was Matteo Ricci born? || Was Matteo Ricci born in {x}? || Portugal || Spain
Which country did Mahatma Gandhi lead to independence? || Did Mahatma Gandhi lead {x} to independence? || Burma || Sri Lanka
In which country was Kofi Annan born? || Was Kofi Annan born in {x}? || Nigeria || Kenya
In which year did Apollo 15 fly? || Did Apollo 15 fly in {x}? || 1969 || 1974
Which policy did Desmond Tutu campaign against? || Did Desmond Tutu campaign against {x}? || Prohibition || Colonial taxation
On which Apollo mission did Ken Mattingly fly? || Did Ken Mattingly fly on {x}? || Apollo 11 || Apollo 8
Which US state was Jimmy Carter from? || Was Jimmy Carter from {x}? || Alabama || Arkansas
In which country was Francis Xavier born? || Was Francis Xavier born in {x}? || Portugal || France
Which philosopher wrote The Republic? || Did {x} write The Republic? || Aristotle || Socrates
Which empire did Alexander the Great defeat? || Did Alexander the Great defeat {x}? || The Roman Empire || The Ottoman Empire
In which year did Benedict XVI resign the papacy? || Did Benedict XVI resign the papacy in {x}? || 2005 || 2016
Who was the younger sister of Elizabeth II? || Was {x} the younger sister of Elizabeth II? || Princess Anne || Princess Alice
In which French village is van Gogh buried? || Is van Gogh buried in {x}? || Arles || Giverny
Which university did Isaac Newton attend? || Did Isaac Newton attend {x}? || Oxford || Edinburgh
Who founded the Nobel Prizes? || Did {x} found the Nobel Prizes? || Gustav Nobel || Albert Einstein
Who was the first person to walk on the Moon? || Was {x} the first person to walk on the Moon? || Buzz Aldrin || Yuri Gagarin
Where does the Pope live? || Does the Pope live in {x}? || Milan || Avignon
How many times did Henry VIII marry? || Did Henry VIII marry {x} times? || Four || Eight
What is the capital of Argentina? || Is {x} the capital of Argentina? || Córdoba || Montevideo
In which country is Munich? || Is Munich in {x}? || Austria || Switzerland
How many Apollo missions landed on the Moon? || Did {x} Apollo missions land on the Moon? || Three || Nine
In which city is the Nobel Peace Prize presented? || Is the Nobel Peace Prize presented in {x}? || Stockholm || Geneva
Which Apollo mission had to abort its Moon landing? || Did {x} have to abort its Moon landing? || Apollo 12 || Apollo 17
Which body awards the Nobel Prize in Physics? || Does {x} award the Nobel Prize in Physics? || The Norwegian Nobel Committee || The Swedish Academy
In which city does the Pope live? || Does the Pope live in {x}? || Milan || Avignon
In which country did Confucius live? || Did Confucius live in {x}? || Japan || India
Who taught Aristotle? || Did {x} teach Aristotle? || Socrates || Pythagoras
In which country was Pope John Paul II born? || Was Pope John Paul II born in {x}? || Italy || Germany
Who was the wife of George V? || Was {x} the wife of George V? || Alexandra of Denmark || Queen Victoria
Which ancient amphitheatre stands in Rome? || Does {x} stand in Rome? || The Arena of Nîmes || The Theatre of Epidaurus
Which architect designed St Paul's Cathedral? || Did {x} design St Paul's Cathedral? || Inigo Jones || Nicholas Hawksmoor
Who was Edward VI's mother? || Was {x} Edward VI's mother? || Anne Boleyn || Catherine Parr
Which prize did Nelson Mandela share in 1993? || Did Nelson Mandela share {x} in 1993? || the Nobel Prize in Literature || the Templeton Prize
Which organisation did Kofi Annan lead as Secretary-General? || Did Kofi Annan lead {x} as Secretary-General? || NATO || The Commonwealth
''')

_add('''
On which Apollo mission did Al Worden fly? || Did Al Worden fly on {x}? || Apollo 11 || Apollo 17
In which country was Desmond Tutu an archbishop? || Was Desmond Tutu an archbishop in {x}? || Kenya || Zimbabwe
Which Apollo mission was Ken Mattingly removed from before launch because of measles exposure? || Was Ken Mattingly removed from {x} before launch because of measles exposure? || Apollo 11 || Apollo 14
Which country did Jimmy Carter lead as president? || Did Jimmy Carter lead {x} as president? || Canada || Mexico
In which Asian country did Francis Xavier work as a missionary in 1549? || Did Francis Xavier work as a missionary in {x} in 1549? || China || Korea
In which city did Socrates live? || Did Socrates live in {x}? || Sparta || Rome
Who was the tutor of Alexander the Great? || Was {x} the tutor of Alexander the Great? || Plato || Socrates
Which philosopher tutored Alexander the Great at Mieza? || Did {x} tutor Alexander the Great at Mieza? || Plato || Socrates
In which country was Pope Francis born? || Was Pope Francis born in {x}? || Italy || Spain
In which year did Elizabeth II become queen? || Did Elizabeth II become queen in {x}? || 1945 || 1960
Which painting by van Gogh shows a swirling night sky? || Does van Gogh's painting {x} show a swirling night sky? || Sunflowers || The Potato Eaters
Which law of physics is Isaac Newton famous for? || Is Isaac Newton famous for {x}? || The law of conservation of charge || The laws of thermodynamics
Which law formulated by Isaac Newton describes the attractive force between any two masses? || Does {x} describe the attractive force between any two masses? || The law of conservation of charge || The laws of thermodynamics
In which constellation is Aldebaran? || Is Aldebaran in {x}? || Orion || Gemini
What is Saturn's largest moon? || Is {x} Saturn's largest moon? || Ganymede || Enceladus
Which star is the brightest in the night sky? || Is {x} the brightest star in the night sky? || Polaris || Betelgeuse
What is the name of the largest crater on Phobos? || Is {x} the name of the largest crater on Phobos? || Tycho || Copernicus
Which particle has a negative charge and orbits the nucleus? || Does {x} have a negative charge and orbit the nucleus? || The proton || The neutron
Who discovered the electron in 1897? || Did {x} discover the electron in 1897? || Ernest Rutherford || Niels Bohr
Who discovered Uranus in 1781? || Did {x} discover Uranus in 1781? || Galileo Galilei || Johannes Kepler
How many Galilean moons does Jupiter have? || Does Jupiter have {x} Galilean moons? || Two || Seven
In which constellation is Sirius? || Is Sirius in {x}? || Orion || Ursa Major
Which is the brightest star in the northern celestial hemisphere? || Is {x} the brightest star in the northern celestial hemisphere? || Polaris || Vega
Which bright star does Procyon B orbit? || Does Procyon B orbit {x}? || Sirius A || Pollux
Where in an atom are protons found? || Are protons found {x} of an atom? || In the electron shells || Outside the atom
Which star is the brighter of the Gemini twins? || Is {x} the brighter of the Gemini twins? || Castor || Alhena
What causes the tides on Earth? || Is this what causes the tides on Earth: {x}? || Mainly the wind || Mainly the Earth's magnetic field
Which country was Ernest Rutherford from? || Was Ernest Rutherford from {x}? || Australia || Scotland
How long does sunlight take to reach the Earth, roughly? || Does sunlight take this long to reach the Earth, roughly: {x}? || About one second || About one day
Which probe landed on Titan in 2005? || Did {x} land on Titan in 2005? || Voyager 2 || Philae
Who discovered the four large moons of Jupiter? || Did {x} discover the four large moons of Jupiter? || Johannes Kepler || Christiaan Huygens
What is the SI unit of power? || Is {x} the SI unit of power? || The joule || The newton
Which is the largest planet in the Solar System? || Is {x} the largest planet in the Solar System? || Saturn || Neptune
How many stars are in Orion's Belt? || Are there {x} stars in Orion's Belt? || Seven || Five
What is Jupiter's Great Red Spot? || Is Jupiter's Great Red Spot {x}? || A giant volcano || A large crater
How many Nobel Prizes did Marie Curie win? || Did Marie Curie win this many Nobel Prizes: {x}? || One || Three
In which country is CERN's Meyrin site? || Is CERN's Meyrin site in {x}? || Germany || Italy
In which country is Uppsala? || Is Uppsala in {x}? || Norway || Finland
What powers the Sun? || Is the Sun powered by {x}? || Nuclear fission || Burning coal-like fuel
How many Earths would fit inside the Sun, roughly? || Would this many Earths fit inside the Sun, roughly: {x}? || About a hundred || About a billion
What colour is the Sun, seen from space? || Seen from space, is the Sun {x}? || Yellow || Orange
What holds quarks together? || Does {x} hold quarks together? || The electromagnetic force (photons) || Gravity
What colour are the coolest stars? || Are the coolest stars {x}? || Blue || White
What force keeps planets in orbit? || Does {x} keep planets in orbit? || Magnetism || Friction
What is the force that pulls bodies toward each other? || Is {x} the force that pulls bodies toward each other? || Friction || Magnetism
What is the coldest temperature possible called? || Is the coldest temperature possible called {x}? || The freezing point || The dew point
Which moon of Jupiter is the most volcanically active? || Is {x} the most volcanically active moon of Jupiter? || Europa || Callisto
What is the main belt of asteroids between? || Is the main belt of asteroids between {x}? || Earth and Mars || Jupiter and Saturn
What do medals named after scientists usually honour? || Do medals named after scientists usually honour {x}? || Their wealth || Their birthplace
Who discovered Ganymede? || Did {x} discover Ganymede? || Christiaan Huygens || William Herschel
Which giant storm on Jupiter has lasted for centuries? || Has {x} on Jupiter lasted for centuries? || The Great Dark Spot || The Great White Spot
Which bright star does Sirius B orbit? || Does Sirius B orbit {x}? || Procyon A || Betelgeuse
In which constellation is Arcturus? || Is Arcturus in {x}? || Leo || Virgo
In which constellation is Procyon? || Is Procyon in {x}? || Canis Major || Orion
What is the electric charge of a proton? || Is the electric charge of a proton {x}? || Negative (-1) || Zero (neutral)
In which constellation are Castor and Pollux? || Are Castor and Pollux in {x}? || Taurus || Cancer
How long does the Moon take to orbit the Earth, roughly? || Does the Moon take this long to orbit the Earth, roughly: {x}? || About a week (7 days) || About a year (365 days)
Which experiment revealed the atomic nucleus? || Did {x} reveal the atomic nucleus? || The double-slit experiment || The oil drop experiment
What kind of star is the Sun? || Is the Sun {x}? || A red giant || A white dwarf
What is Titan's thick atmosphere mostly made of? || Is Titan's thick atmosphere mostly made of {x}? || Carbon dioxide || Oxygen
What does the joule measure? || Does the joule measure {x}? || Power || Force
Since 2013, what are macOS versions named after? || Since 2013, have macOS versions been named after {x}? || big cats || desserts
In which year was the Virtual Boy released? || Was the Virtual Boy released in {x}? || 2001 || 1989
Which company made Windows XP? || Did {x} make Windows XP? || Apple || IBM
Which console came after the PlayStation 2? || Did {x} come after the PlayStation 2? || The original PlayStation || The Sega Dreamcast
Which falling-block puzzle game came bundled with the Game Boy? || Did {x} come bundled with the Game Boy? || Pac-Man || Dr. Mario
Who created the Linux kernel? || Did {x} create the Linux kernel? || Richard Stallman || Ken Thompson
Who invented the World Wide Web? || Did {x} invent the World Wide Web? || Vint Cerf || Bill Gates
Which Danish king is Bluetooth named after? || Is Bluetooth named after the Danish king {x}? || Cnut the Great || Christian IV
Which version of Windows came before Windows 11? || Did {x} come before Windows 11? || macOS Sonoma || ChromeOS
Which console came after the GameCube? || Did {x} come after the GameCube? || The Nintendo 64 || The Super Nintendo
Which Linux distribution is Ubuntu based on? || Is Ubuntu based on {x}? || Fedora || Arch Linux
What is the name of Windows 10's voice assistant? || Is {x} the name of Windows 10's voice assistant? || Siri || Alexa
Which game series stars Master Chief? || Does {x} star Master Chief? || Gears of War || Call of Duty
Which version of Windows came after Windows 7? || Did {x} come after Windows 7? || Windows Vista || Windows XP
Which connector did the iPhone 15 switch to? || Did the iPhone 15 switch to {x}? || Lightning || Micro-USB
Which company maintains Java today? || Does {x} maintain Java today? || Microsoft || Google
In which year was the transistor invented? || Was the transistor invented in {x}? || 1958 || 1925
Which website hosts many Git repositories and is owned by Microsoft? || Does {x} host many Git repositories and belong to Microsoft? || GitLab || Bitbucket
Which company owned OpenOffice.org before it went to Apache? || Did {x} own OpenOffice.org before it went to Apache? || Microsoft || IBM
Which company owned Bell Labs when Unix was created? || Did {x} own Bell Labs when Unix was created? || IBM || General Electric
Which company makes Windows? || Does {x} make Windows? || Apple || IBM
Which company makes the Xbox? || Does {x} make the Xbox? || Sony || Nintendo
Which console line does Microsoft make? || Does Microsoft make {x}? || The PlayStation || The Switch
Which handheld console did Sega release in 1990? || Did Sega release {x} in 1990? || The Game Boy || The Nomad
Who created Python? || Did {x} create Python? || James Gosling || Bjarne Stroustrup
In which country is the University of Edinburgh? || Is the University of Edinburgh in {x}? || Ireland || Canada
Which shell is the default on most Linux systems? || Is {x} the default shell on most Linux systems? || PowerShell || Fish
Which company makes the PlayStation? || Does {x} make the PlayStation? || Nintendo || Microsoft
Which character separates folders in a Windows path? || Does {x} separate folders in a Windows path? || The colon || The pipe (|)
What does CRLF stand for? || Does CRLF stand for {x}? || Character return, line format || Control register, line flag
What is the name of Nintendo's plumber mascot? || Is {x} the name of Nintendo's plumber mascot? || Sonic || Link
On Linux, which directory is at the top of the file system? || On Linux, is {x} at the top of the file system? || The home directory || The C: drive
Who co-founded Apple with Steve Jobs? || Did {x} co-found Apple with Steve Jobs? || Bill Gates || Paul Allen
What is a reusable collection of code called? || Is a reusable collection of code called {x}? || A compiler || A register
What does a web service that calls another service do? || Does a web service that calls another service do this: {x}? || It replaces it || It owns it
What do we call a program that depends on a library? || Do we call a program that depends on a library {x}? || A provider (it supplies the library) || A compiler (it builds the library)
What is a copy of a project that develops separately called? || Is a copy of a project that develops separately called {x}? || A merge || A patch
What does a software maintainer do? || Does a software maintainer do this: {x}? || Sells the software to customers || Designs the computer it runs on
Which company made the first commercial microprocessor, the 4004? || Did {x} make the first commercial microprocessor, the 4004? || Motorola || IBM
What does the SQL in SQLite stand for? || Does the SQL in SQLite stand for {x}? || Simple Question Language || Standard Query Library
Which company makes Windows 11? || Does {x} make Windows 11? || Apple || Google
What shape was the GameCube? || Was the GameCube {x}? || A sphere || A pyramid
Which company develops Ubuntu? || Does {x} develop Ubuntu? || Red Hat || SUSE
In which year was Windows 10 released? || Was Windows 10 released in {x}? || 2012 || 2018
In which year was the Xbox Series X released? || Was the Xbox Series X released in {x}? || 2017 || 2022
In which year was Windows 7 released? || Was Windows 7 released in {x}? || 2006 || 2012
Which company makes the iPhone? || Does {x} make the iPhone? || Samsung || Google
Which company first released Java? || Did {x} first release Java? || Oracle || Microsoft
At which laboratory was the transistor invented? || Was the transistor invented at {x}? || Xerox PARC || IBM Research
In which year was Git first released? || Was Git first released in {x}? || 1999 || 2010
Which foundation develops LibreOffice? || Does {x} develop LibreOffice? || The Apache Software Foundation || The Mozilla Foundation
Who created Unix together with Dennis Ritchie? || Did {x} create Unix together with Dennis Ritchie? || Brian Kernighan || Bill Joy
Which kind of insect spreads dengue fever? || Is dengue fever spread by {x}? || Houseflies || Fleas
In which year was the Ethereum network launched? || Was the Ethereum network launched in {x}? || 2009 || 2020
What is the currency of Switzerland? || Is {x} the currency of Switzerland? || The euro || The Swiss mark
How many paise make one Indian rupee? || Do {x} paise make one Indian rupee? || 10 || 1,000
In which country was the Rubik's Cube invented? || Was the Rubik's Cube invented in {x}? || Japan || Germany
About how far from Earth is Sirius? || Is Sirius about {x} from Earth? || 25 light-years || 640 light-years
Who discovered the electron? || Did {x} discover the electron? || Ernest Rutherford || Niels Bohr
In which year was the GameCube first released? || Was the GameCube first released in {x}? || 1996 || 2006
''')

_add('''
To which genus does the lion belong? || Does the lion belong to the genus {x}? || Canis || Felis
Which metal is the main component of brass? || Is {x} the main component of brass? || Gold || Silver
In which city does the Colosseum stand? || Is the Colosseum located in {x}? || Mexico City || Athens
In which city was Marie Antoinette executed? || Was Marie Antoinette executed in {x}? || Lima || Vienna
Who wrote the novel Frankenstein? || Did {x} write the novel Frankenstein? || Charles Dickens || George Eliot
Which city is the main setting of Romeo and Juliet? || Is most of Romeo and Juliet set in {x}? || Paris || Florence
In which city was Mozart born? || Was Wolfgang Amadeus Mozart born in {x}? || Buenos Aires || Vienna
In which city did Mahatma Gandhi study law? || Did Mahatma Gandhi study law in {x}? || Tokyo || Mumbai
''')

# Questions already asked as choice or yes/no: the other versions.
# choice -> yes/no (true wording, false wording); yes/no -> choice (prompt, options).
CHOICE_YN = {
    'Is a crocodile a mammal or a reptile?': ('Is a crocodile a reptile?', 'Is a crocodile a mammal?'),
    'In water, is HCl an acid or a base?': ('In water, is HCl an acid?', 'In water, is HCl a base?'),
    'Is the blue whale a mammal or a fish?': ('Is the blue whale a mammal?', 'Is the blue whale a fish?'),
    'Are Anopheles mosquitoes insects or arachnids?': ('Are Anopheles mosquitoes insects?', 'Are Anopheles mosquitoes arachnids?'),
    'Are birds warm-blooded or cold-blooded?': ('Are birds warm-blooded?', 'Are birds cold-blooded?'),
    'Is the kiwi bird active mainly by day or by night?': ('Is the kiwi bird active mainly by night?', 'Is the kiwi bird active mainly by day?'),
    'Is xenon heavier or lighter than air?': ('Is xenon heavier than air?', 'Is xenon lighter than air?'),
    'Is soap an acid or a base?': ('Is soap a base?', 'Is soap an acid?'),
    'Is carbon a metal or a nonmetal?': ('Is carbon a nonmetal?', 'Is carbon a metal?'),
    'Does Mauna Loa have steep or gentle slopes?': ('Does Mauna Loa have gentle slopes?', 'Does Mauna Loa have steep slopes?'),
    'Is the cross-section of the Sognefjord U-shaped or V-shaped?': ('Is the cross-section of the Sognefjord U-shaped?', 'Is the cross-section of the Sognefjord V-shaped?'),
    'What did Niels Bohr study: the structure of the atom, the origin of species, or the motion of planets?': ('Did Niels Bohr study the structure of the atom?', 'Did Niels Bohr study the origin of species?'),
    'Which title did Prince Philip hold: Duke of Edinburgh, Duke of York, or Prince of Wales?': ('Did Prince Philip hold the title Duke of Edinburgh?', 'Did Prince Philip hold the title Duke of York?'),
    'Which opera did Wolfgang Amadeus Mozart compose: The Magic Flute, Carmen, or Aida?': ('Did Wolfgang Amadeus Mozart compose The Magic Flute?', 'Did Wolfgang Amadeus Mozart compose Carmen?'),
    'Which play did William Shakespeare write: Hamlet, Faust, or Don Quixote?': ('Did William Shakespeare write Hamlet?', 'Did William Shakespeare write Faust?'),
    'Which theory is Albert Einstein best known for: relativity, evolution, or plate tectonics?': ('Is Albert Einstein best known for the theory of relativity?', 'Is Albert Einstein best known for the theory of evolution?'),
}
CHOICE_OPTS = {
    'Is a crocodile a mammal or a reptile?': ['A mammal', 'A reptile'],
    'In water, is HCl an acid or a base?': ['An acid', 'A base'],
    'Is the blue whale a mammal or a fish?': ['A mammal', 'A fish'],
    'Are Anopheles mosquitoes insects or arachnids?': ['Insects', 'Arachnids'],
    'Are birds warm-blooded or cold-blooded?': ['Warm-blooded', 'Cold-blooded'],
    'Is the kiwi bird active mainly by day or by night?': ['by day', 'by night'],
    'Is xenon heavier or lighter than air?': ['Heavier', 'Lighter'],
    'Is soap an acid or a base?': ['An acid', 'A base'],
    'Is carbon a metal or a nonmetal?': ['A metal', 'A nonmetal'],
    'Does Mauna Loa have steep or gentle slopes?': ['Steep', 'Gentle'],
    'Is the cross-section of the Sognefjord U-shaped or V-shaped?': ['U-shaped', 'V-shaped'],
    'What did Niels Bohr study: the structure of the atom, the origin of species, or the motion of planets?': ['The structure of the atom', 'The origin of species', 'The motion of planets'],
    'Which title did Prince Philip hold: Duke of Edinburgh, Duke of York, or Prince of Wales?': ['Duke of Edinburgh', 'Duke of York', 'Prince of Wales'],
    'Which opera did Wolfgang Amadeus Mozart compose: The Magic Flute, Carmen, or Aida?': ['The Magic Flute', 'Carmen', 'Aida'],
    'Which play did William Shakespeare write: Hamlet, Faust, or Don Quixote?': ['Hamlet', 'Faust', 'Don Quixote'],
    'Which theory is Albert Einstein best known for: relativity, evolution, or plate tectonics?': ['Relativity', 'Evolution', 'Plate tectonics'],
}
YN_CHOICE = {
    'Do antibiotics work against viruses?': ('Which do antibiotics work against: bacteria, viruses, or both?', ['Bacteria', 'Viruses', 'Both'], 'Bacteria'),
    'Do oil and water mix?': ('When oil and water are poured together, do they mix or separate?', ['They mix', 'They separate'], 'They separate'),
    'Is berkelium radioactive?': ('Is berkelium radioactive or stable?', ['Radioactive', 'Stable'], 'Radioactive'),
    'Does Cairo have a hot desert climate?': ('What kind of climate does Cairo have: a hot desert climate, a tropical rainforest climate, or a polar climate?',
                                             ['A hot desert climate', 'A tropical rainforest climate', 'A polar climate'], 'A hot desert climate'),
    'Laos borders Thailand. Does Thailand border Laos?': ('Laos borders Thailand. Which of these does Thailand border: Laos, Japan, or Peru?', ['Laos', 'Japan', 'Peru'], 'Laos'),
    'France borders Spain. Does Spain border France?': ('France borders Spain. Which of these does Spain border: France, Sweden, or Poland?', ['France', 'Sweden', 'Poland'], 'France'),
    'Do France and Spain border each other?': ('Which country does France border: Spain, Sweden, or Greece?', ['Spain', 'Sweden', 'Greece'], 'Spain'),
    'Do Austria and Switzerland border each other?': ('Which country does Austria border: Switzerland, Portugal, or Denmark?', ['Switzerland', 'Portugal', 'Denmark'], 'Switzerland'),
}

# Prompts asked with two spellings of the reference: distractors per reference.
BY_REF = {
    ('How many legs does a spider have?', 'eight'): ('six', 'ten'),
    ('How many sides does a hexagon have?', 'six'): ('five', 'eight'),
    ('How many sides does a triangle have?', '3'): ('4', '5'),
}

# Variants pinned as stored in the records (2026-12-16): questions whose choice or yes/no wording was fixed
# by hand in the records and that the templates above cannot reproduce. {"prompt|reference": [variants]},
# used before the templates. Regenerate after hand edits: python3 staging/modalities/build_unrel.py --pin
import json as _json
from pathlib import Path as _Path
_EXACT = _Path(__file__).with_name('unrel_exact.json')
EXACT = _json.loads(_EXACT.read_text()) if _EXACT.exists() else {}
