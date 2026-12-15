KITAP="""afraid agree angry arrive attack bottom clever cruel finally hide hunt lot middle moment pleased promise reply safe trick well
adventure approach carefully chemical create evil experiment kill laboratory laugh loud nervous noise project scare secret shout smell terrible worse
alien among chart cloud comprehend describe ever fail friendly grade instead library planet report several solve suddenly suppose universe view
appropriate avoid behave calm concern content expect frequently habit instruct issue none patient positive punish represent shake spread stroll village
aware badly belong continue error experience field hurt judgment likely normal rare relax request reside result roll since visible wild
advantage cause choice community dead distance escape face follow fright ghost individual pet reach return survive upset voice weather wise
allow announce beside challenge claim condition contribute difference divide expert famous force harm lay peace prince protect sense sudden therefore
accept arrange attend balance contrast encourage familiar grab hang huge necessary pattern propose purpose release require single success tear theory
against beach damage discover emotion fix frank identify island ocean perhaps pleasant prevent rock save step still taste throw wave
benefit certain chance effect essential far focus function grass guard image immediate primary proud remain rest separate site tail trouble
anymore asleep berry collect compete conversation creature decision either forest ground introduce marry prepare sail serious spend strange truth wake
alone apartment article artist attitude compare judge magazine material meal method neighbor professional profit quality shape space stair symbol thin
blood burn cell contain correct crop demand equal feed hole increase lord owe position raise responsible sight spot structure whole
coach control description direct exam example limit local magical mail novel outline poet print scene sheet silly store suffer technology
across breathe characteristic consume excite extreme fear fortunate happen length mistake observe opportunity prize race realize respond risk wonder yet
academy ancient board century clue concert county dictionary exist flat gentleman hidden maybe officer original pound process publish theater wealth
appreciate available beat bright celebrate determine disappear else fair flow forward hill level lone puddle response season solution waste whether
argue communicate crowd depend dish empty exact fresh gather indicate item offer price product property purchase recommend select tool treat
alive bone bother captain conclusion doubt explore foreign glad however injustice international lawyer mention policy social speech staff toward wood
achieve advise already basic bit consider destroy entertain extra goal lie meat opinion real reflect regard serve vegetable war worth
appear base brain career clerk effort enter excellent hero hurry inform later leave locate nurse operation pain refuse though various
actual amaze charge comfort contact customer deliver earn gate include manage mystery occur opposite plate receive reward set steal thief
advance athlete average behavior behind course lower match member mental passenger personality poem pole remove safety shoot sound swim web
block cheer complex critic event exercise fit friendship guide lack passage perform pressure probable public strike support task term unite
associate environment factory feature instance involve medicine mix organize period populate produce range recognize regular sign tip tradition trash wide
advice along attention attract climb drop final further imply maintain neither otherwise physical prove react ride situated society standard suggest
actually bite coast deal desert earthquake effective examine false gift hunger imagine journey puzzle quite rather specific tour trip value
band barely boring cancel driveway garbage instrument list magic message notice own predict professor rush schedule share stage storm within
advertise assign audience breakfast competition cool gain importance knowledge major mean prefer president progress respect rich skill somehow strength vote
above ahead amount belief center common cost demonstrate different evidence honesty idiom independent inside master memory proper scan section surface"""
P={1:"afraid agree angry arrive bottom carefully clever finally hide laugh loud middle moment noise promise reply safe secret shout smell",
2:"price fresh vegetable meat offer item product select purchase recommend crowd empty dish taste bit extra customer lot cost quality",
3:"neighbor apartment stair beside friendly familiar introduce conversation belong pleasant share bother message return well glad alone garbage driveway trash",
4:"behind inside notice leave already mistake maybe mail gate hole drop hurry enter upset steal thief officer suddenly truth reward",
5:"prepare meal plate serve mix burn single arrange expect later accept cancel list schedule rush barely gift celebrate set store",
6:"asleep wake relax calm habit avoid rest brain regular normal mental lack effect breathe badly cause frequently result lie advise",
7:"blood cell contain essential flow amount necessary require increase lower benefit certain consume function physical control maintain level immediate exact",
8:"patient nurse pain medicine operation hurt serious examine condition staff comfort treat alive save suffer bone responsible report attention trouble",
9:"village local community far distance reach weather support respect advice refuse appreciate worse terrible storm wise bite wild fortunate continue",
10:"exercise step fit stroll grass strength positive along across average rather goal achieve forward instead progress hill toward choice limit",
11:"trick silly claim owe belief argue judge dead pleased request doubt sense actually however correct false whole imply honesty injustice",
12:"beach ocean wave island throw sail coast rock captain escape survive perhaps wonder lone response hidden adventure discover still hunger",
13:"poet poem describe image symbol reflect season bright novel publish print article magazine original critic create description voice shape peace",
14:"magic magical mystery strange evil prince gentleman hero ghost fright scare disappear appear ever audience follow marry imagine cruel force",
15:"hunt attack kill tail grab climb hang creature forest ground shake berry wood against harm either neither guard proud approach",
16:"collect feed divide crop member field produce task gather protect separate communicate raise indicate direct populate structure individual material amaze",
17:"surface swim huge visible explore among rare extreme pressure various spot several wide length sight damage environment waste remove situated",
18:"cloud experiment laboratory chemical theory observe prove evidence project comprehend conclusion process demonstrate solve above thin contrast occur therefore fail",
19:"cool desert period within instance further determine difference range compare characteristic purpose beat likely whether predict exist balance identify example",
20:"planet universe alien opposite space earthquake release strike sound view equal position base react involve complex actual term center specific",
21:"century common public famous opinion social speech society tradition own wealth rich event policy major attract spend entertain allow unite",
22:"ancient deal foreign international value worth profit risk property band passage journey guide demand pound mean include charge war roll",
23:"site section block reside spread organize destroy expert fix recognize otherwise proper method outline locate safety manage quite importance feature",
24:"error represent knowledge skill master judgment clue library real receive effort artist chart lay memory effective regard though success pattern",
25:"technology advance factory academy dictionary professor sheet standard independent yet concern solution instruct respond board anymore content available primary propose",
26:"passenger trip tour boring face behave chance aware happen experience final announce nervous personality puzzle sudden fair tip tear excite",
27:"career clerk earn lawyer decision prefer attitude challenge course exam grade excellent suggest attend encourage frank contact assign focus consider",}
P[28]="advertise deliver sign inform depend none realize suppose tool basic ahead probable prevent opportunity issue advantage professional appropriate friendship associate"
P[29]="pet breakfast county flat puddle ride somehow else fear since scene remain different emotion concert instrument perform theater stage idiom"
P[30]="president vote race prize athlete match competition compete cheer shoot pole web scan mention behavior contribute gain coach lord punish"
# A2: 2. kitabın 30 ünitesi, kitaptaki sırayla (başlık, kelimeler). 31-40: 3. kitabın ilk 10 ünitesi (35'te 'scare' A1'de geçtiği için yerine 'pumpkin').
A2={
1:('The Twelve Months',
   "anxious awful consist desire eager household intent landscape lift load lung motion pace polite possess rapidly remark seek shine spill"),
2:('The Dragon',
   "bring castle command counsel ensure explosion jewelry land meteor monster northern remote southern statue steam submit temple upper weed wing"),
3:('The Battle of Thermopylae',
   "arrow battle bow brave chief disadvantage enemy entrance hardly intend laughter log military obey secure steady trust twist unless weapon"),
4:('The Deer and His Image',
   "chest confidence consequence disaster disturb estimate honor impress marathon narrow pale rough satisfy scream sensitive shade supplement terror threat victim"),
5:('May 29, 1953',
   "ancestor angle boot border congratulate frame heaven incredible legend praise proceed pure relative senior silent sink superior surround thick wrap"),
6:('The Frog Prince',
   "abroad anger bride brief chase disappoint dive exchange favor fee forever guy lovely mood palace permit protest sculpture tribe youth"),
7:('A Beautiful Bird',
   "basis biology cage colleague colony debate depart depress factual fascinate mission nevertheless occupation overseas persuade route ruins scholar significant volcano"),
8:('Tricky Turtle',
   "broad bush capable cheat concentrate conclude confident considerable convey definite delight destination dictate edge path resort shadow succeed suspect valley"),
9:("The Tale of Bartelby O'Boyle",
   "admire aid attempt authority capital cooperate defend destruction disorder division enable frustrate govern plenty relieve reputation royal slave struggle stupid"),
10:('Blackbeard',
   "citizen council declare enormous extraordinary fog funeral giant impression income mad ought resist reveal rid sword tale trap trial violent"),
11:('Dinosaur Drawings',
   "admission astronomy blame chemistry despite dinosaur exhibit fame forecast genius gentle geography interfere lightly principal row shelf spite super wet"),
12:('The Mean Chef',
   "abuse afford bake bean candle convert debt decrease fault fund generous ingredient insist mess metal monitor oppose passive quantity sue"),
13:('The Cat and the Fox',
   "anxiety army billion carve consult emergency fortune guarantee hike initial intense lend peak potential pride proof quit spin tiny tutor"),
14:('The Good Student',
   "apparent blind calculate chat commit compose dormitory exhaust greenhouse ignore obvious physics portion remind secretary severe talent thesis uniform vision"),
15:('The Lucky Knife',
   "absorb boss committee contract crew devote dig dine donate double elevate flavor foundation generation handle layer mud smooth soil unique"),
16:('Prince Sam',
   "chamber deny document emphasize fever flu freeze gesture interrupt last likeness moreover perspective rational recover rely shock shy stare thus"),
17:("Henry Ford's Famous Car",
   "aim attach bet carriage classic commute confirm criticize differ expense formal height invent junior labor mechanic prime shift signal sincere"),
18:('The Priest',
   "ability agriculture cartoon ceiling convince curious delay diary element faith grain greet investigate joy label monk odd pause priest profession"),
19:('Mrs. May and the Green Girl',
   "adopt beg beyond costume exclaim extend fool forbid illustrate indeed interpret kindly motive nest origin reception reject silence stream tone"),
20:('Albert Einstein',
   "accomplish approve approximate barrier detect duty elementary failure gradual immigrant insert instant poverty pretend rank recognition refrigerate rent retire statistic"),
21:('From the Earth to the Stars',
   "astronaut awake courage float grant gravity jewel miner mineral participate permission pour presence raw satellite scale skip stretch telescope underground"),
22:('The Farm Festival',
   "alarm apart arrest award breed bucket contest convict garage journalist pup qualify repair resume rob slip somewhat stable tissue yard"),
23:('The Clever Thief',
   "alike annoy architecture artificial chain distinct distinguish dust excitement heal inherit manner mount roof shortage solid stock substance tomb wound"),
24:("The Doctor's Cure",
   "bath bend chew disabled fantastic fiction flag inspect journal liquid marvel nutrient overcome recall regret soul sufficient surgery tough tube"),
25:('The Criminal',
   "admit bin bowl cabin cash criminal dozen elder facial fence inspire mere neat occasion penalty rude settle vehicle wallet yell"),
26:('The Two Captains',
   "accuse adjust amuse coral cotton crash deck engage firm fuel grand hurricane loss plain reef shut strict surf rescue zone"),
27:('The Duke and the Minister',
   "apology bold capture cardinal duke expose guilty hire innocent jail minister ordinary permanent preserve pronounce resemble symptom tobacco twin witch"),
28:('The Fisherman',
   "accompany bare branch breath bridge cast dare electronic inn net philosophy pot seed sharp sort subtract tight virtual weigh whisper"),
29:('Osiris and the Nile',
   "abstract annual clay cloth curtain deserve feather fertile flood furniture grave ideal intelligence nowadays obtain religious romantic shell shore wheel"),
30:('The Taxi Driver',
   "appeal assume borrow client downtown dull embarrass fare former formula found invest loan practical quarter salary scholarship temporary treasure urge"),
31:('The Real St. Nick',
   "arise benefactor blacksmith charitable chimney compensate encounter exceed forge humble iron ladder modest occupy penny preach prosper province satisfaction sustain"),
32:('The Shepherd and the Wild Sheep',
   "acquire awkward caretaker deceive discourage fake hatred hut inferior lodge neglect newcomer offense overlook repay ridiculous satisfactory shepherd venture wheat"),
33:('The Boy and His Sled',
   "alley ax bunch chore decent disgrace elbow grateful irritate kid loose offend overnight persist pine scar sensation sled tease valentine"),
34:('Tiny Tina',
   "bloom compact curl decay dessert dip distant eclipse fairy grace leisure mankind passion pillow pulse refresh sneeze spice whistle wool"),
35:('Trick-or-Treat!',
   "acquaint cemetery curse disguise fancy flashlight hood inhabitant nourish pirate publication riddle rot pumpkin shortly skeleton spoil starve thrill wicked"),
36:('The Senator and the Worm',
   "alert broadcast bulletin bump chop closet console district drawer endure execute grasp rear senator skull stir tap tremendous underneath worm"),
37:('Patsy Ann',
   "abandon ambitious bark bay brilliant chin complaint deaf enthusiastic expedition horizon loyal mayor mutual overweight refuge restore rub senses veterinarian"),
38:('The Anniversary Gift',
   "anniversary arithmetic ashamed burst carpenter coal couch drip elegant fabric highlands ivory mill needle polish sew shed thread trim upwards"),
39:('Dalton vs. the Bully',
   "ail ally boast bounce bully carbohydrate crawl defeat dial dominant mercy nod opponent quarrel rival sore sting strain torture wrestle"),
40:('Anna the Babysitter',
   "absence aloud bald blanket creep divorce imitate infant kidnap nap nowhere pat relief reproduce rhyme suck urgent vanish wagon wrinkle"),
}
# B1: 1-20 = 3. kitabın 11-30. üniteleri, 21-50 = 4. kitabın 30 ünitesi. Değişenler: 13'te Aborigine → Aboriginal, 14'te baggage çıktı (luggage ile eş anlamlı, kitapta 21 kelime), 15'te suicide → lighthouse, 27'de offense (A2 32'de var) → court, 29'da rumor (B1 17'de var) → stadium.
B1={
1:('Peter and the Dwarf',
   "abnormal bamboo blossom compass dialect dishonest dwarf ecosystem fatal impatient leaf manuscript marsh patience perfume pond proverb pursuit recite wilderness"),
2:('The Ice Cream Cone Explosion',
   "anticipate barrel beam casual caution contrary deliberate dissolve explode fasten germ kit puff rag scatter scent steel swift toss triumph"),
3:('Sheriff Dan',
   "aboard bitter bullet devil drift enforce fountain harbor inhabit march millionaire port sheriff startle sweat trigger unify vessel voyage worship"),
4:('The Helpful Apprentice',
   "apprentice assure bandage bleed bond chef crown departure diligent emperor fiber horrible impolite kneel luxury massive panic priority robe scold"),
5:('Why Monkey Has No Home',
   "affair assembly bless cereal cheerful diameter exploit famine harvest merry nut pardon pharaoh ripe roast routine scheme slim stove theft"),
6:('Matthew Learns a Lesson',
   "adolescent aptitude compliment hinder journalism jury justice liberty literary pharmacy pill presume privacy punishment sensible slice sorrow straw swell tidy"),
7:('The Magic Cup',
   "affection agency ash confine dismiss erupt fate lava miserable navigate originate remainder retrieve shallow slope span superstition sympathy vibrate wander"),
8:("The Knight's Plan",
   "armor blaze boom cliff flame independence invasion knight lightning rebel retreat revolution spear steep summit thunder troops warrior withdraw yield"),
9:('The Magic Pear Tree',
   "bench confront daisy dispute horror incident mist object orphan plot pregnant rage revenge shame sigh sneak spare stem supper tender"),
10:('Little Wolf and Mother Wolf',
   "beneath cub dawn dissatisfied ease evident hail howl leap magnificent necessity outcome pile profound seize squeeze supreme terrific trait vital"),
11:('The Old Man with a Bump',
   "accustomed affirm astonished bang clan dim emphasis fable feast glow hollow instinct joint leak physician sacrifice stiff stroke tragic tune"),
12:('The Circus',
   "accommodate circus coincide commission dose dye extent gender headline informal inquire messenger peer portrait pose ranch steer stripe tame tempt"),
13:('Lazy Hans',
   "Aboriginal ban cautious confess cottage daytime desperate fade fierce gamble lawn mow outlaw prospect purse rod seldom shave terrified wizard"),
14:('The Bremen Town Musicians',
   "bulb bundle cattle flee graze greed herd initiate lane luggage nerve optimist parade pave phantom portable poster scratch symphony widow"),
15:('How Did Greenland Get Its Name?',
   "circulate consequent derive drown dynasty fraction frost illusion invade lieutenant marine merit navy polar ray resign lighthouse tremble underlying via"),
16:('Everyone is Special',
   "alter aside autumn blend collapse crush curve disgusting drain embrace envy fireworks flour fuse ginger jealous paste receipt wipe wire"),
17:('Pizarro and the Inca Gold',
   "acknowledge ambassador blonde conquer drag exaggerate heritage insult meanwhile necklace noble precious prejudice rumor sin spectacle stack suspicious tin vase"),
18:('The Boy Who Saved the Town',
   "ache arctic canal chemist chill congress dairy descend grocer hesitate institution jog merchant poke postpone splash stubborn suburb tide tragedy"),
19:('An Interesting Life',
   "bomb certificate circumstance coffin cope criticism devastate frown gaze glance grief groom license microscope nuclear portray rotate souvenir submarine trace"),
20:('The Kitten and the Caterpillar',
   "appliance basin broom caterpillar cupboard delicate emerge handicap hook hop laundry pursue reluctant sleeve spine stain strip swear swing utilize"),
21:('The History of Chocolate',
   "aroma beverage cluster combine condensed contemporary cultivate divine humid odor palate paradise plantation rapid rate soothing subtle texture toxic vary"),
22:('Monkey Island',
   "accident admiral arc character conscience fiery flesh grapefruit hay horrified kerosene loop paddle raft sour stake steward string thorn wreck"),
23:('The Young Man and the Old Man',
   "admonish audible awesome beware brag conscious disagree echo eventual hint idiot immense indirect option pastime perfect pinpoint switch thorough torment"),
24:('The Tricky Fox',
   "beak damp disapprove except flight fond immoral ivy moan oblivious perish pit rim roost slippery soar trivial typical utterly weep"),
25:('The Magic Computer',
   "awhile cyberspace edit essay evaluate faint global gymnasium highlight ignorant index lecture moral operate private recent resolution semester typewritten weird"),
26:('Jack Frost and the Pudding',
   "absolute alas attentive cape envision evenly folk melt patch pleasure pop pudding rail recipe role shrink soak spark spirit suit"),
27:("The Architect's Plan",
   "account architect conceal court crime deed gratitude habitat intervene landmark legal memorable oblige proclaim rally resolve resource sentence volunteer witness"),
28:('Janie and the Music Player',
   "access conduct constant crack device enclose grip halt impending influence law mode perspire replace snap sly tend valid version whatsoever"),
29:('Growing to be Great',
   "alongside appetite assist breeze defy display efficient feeble forgive lively majestic nor outraged pessimistic slap smash stadium subject wage whereas"),
30:("Anton's Great Discovery",
   "animate classify concede concept construct decade diagram ferry handy isolate longing numerous particle plea refrain review sophisticated surrender upright worthwhile"),
}
T=KITAP.split()
if __name__=='__main__':
    import collections
    print(len(T),len(set(T)),[w for w,c in collections.Counter(T).items() if c>1])
    u=[w for v in P.values() for w in v.split()]
    print('adet',{k:len(v.split()) for k,v in P.items() if len(v.split())!=20},'cift',[w for w,c in collections.Counter(u).items() if c>1],'kitapta yok',[w for w in u if w not in T])
    print('kalan',len(set(T)-set(u)),[w for w in T if w not in u])
