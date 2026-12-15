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
T=KITAP.split()
if __name__=='__main__':
    import collections
    print(len(T),len(set(T)),[w for w,c in collections.Counter(T).items() if c>1])
    u=[w for v in P.values() for w in v.split()]
    print('adet',{k:len(v.split()) for k,v in P.items() if len(v.split())!=20},'cift',[w for w,c in collections.Counter(u).items() if c>1],'kitapta yok',[w for w in u if w not in T])
    print('kalan',len(set(T)-set(u)),[w for w in T if w not in u])
