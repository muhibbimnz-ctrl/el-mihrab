# Osmanlıca A1: harita + ünite verisi + sayfa. Görünüm Selîka'dan (arapca-unite.html) alınır.
import json,re,os
K=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
def yaz(p,v):
    open(os.path.join(K,p),"w",encoding="utf-8").write(v)

# Sıra, MEB Osmanlı Türkçesi öğretim programının sırasını izler (harfler, okutucular, kef, kalın-ince, ekler, metin).
AD=["Elif: a sesi","Elif: e sesi","Bitişen ve bitişmeyen harfler","He: e ve a","He: kelime sonu","Vav: o, ö","Vav: u, ü","Ye: ı, i",
"Ye: diğer kullanımlar","Okutucular: tekrar","Kef çeşitleri","Kalın ve ince ünsüzler","Sad ve tı","Çokluk ve iyelik ekleri",
"Hâl ekleri","Zamirler","İşaret sözleri","Fiil: mastar","Geçmiş zaman","Şimdiki ve geniş zaman","Gelecek zaman ve emir",
"Rakamlar ve tarih","Arapça-Farsça asıllı kelimeler","A1 tekrar: ilk metinler"]
yaz("data/osmanlica-ders/harita.json",json.dumps({"seviyeler":[{"id":"A1","ad":"Başlangıç"}],
 "uniteler":[{"id":"a1-%02d"%(i+1),"seviye":"A1","no":i+1,"ad":a,**({"dosya":"a1-01.json"} if i==0 else {})} for i,a in enumerate(AD)]},ensure_ascii=False,indent=1))

# [Osmanlıca, okunuş]
KEL=[["آت","at"],["آق","ak"],["آچ","aç"],["آی","ay"],["آل","al"],["بابا","baba"],["آنا","ana"],["آرپا","arpa"],
["قایا","kaya"],["قاباق","kabak"],["طاباق","tabak"],["بایراق","bayrak"],["داها","daha"],["ماصا","masa"]]
U={"id":"a1-01","baslik":"Elif ile «a» sesi",
"anlatim":["Osmanlıca sağdan sola yazılır. Ünlüleri göstermek için kullanılan harflere <b>okutucu harf</b> denir: elif, he, vav, ye.",
"Kelime başında «a» sesi medli elif ile yazılır: <span class='fa'>آ</span>. Uzun okunmaz: <span class='fa'>آت</span> at.",
"Kelime ortasında ve sonunda «a» sesi için düz elif (<span class='fa'>ا</span>) görülür: <span class='fa'>بابا</span> baba. (Sonda he de kullanılabilir; 5. ünitede.)",
"Elif kendinden sonraki harfe bitişmez."],
"harfler":[["ا","elif"],["ب","be"],["پ","pe"],["ت","te"],["ط","tı"],["چ","çim"],["د","dal"],["ر","rı"],["ص","sad"],["ق","kaf"],["ل","lam"],["م","mim"],["ن","nun"],["ه","he"],["ی","ye"]],
"kelimeler":KEL,
"diyalog":{"baslik":"Pazarda","satirlar":[
["Ali","صباح خیر، آیشه.","Sabah hayır, Ayşe."],
["Ayşe","صباح خیر، علی. نره‌یه؟","Sabah hayır, Ali. Nereye?"],
["Ali","پازاره. بابام بکا پاره ویردی.","Pazara. Babam bana para verdi."],
["Ayşe","نه آلاجقسك؟","Ne alacaksın?"],
["Ali","قارپوز، قاباق و بر طاباق.","Karpuz, kabak ve bir tabak."],
["Ayşe","آنام ده آرپا ایستیور.","Anam da arpa istiyor."],
["Ali","آرپا آته می؟","Arpa ata mı?"],
["Ayşe","اوت، بزم آق آته.","Evet, bizim ak ata."],
["Ali","قارپوز چوق آغیر. بكا یاردم ایت.","Karpuz çok ağır. Bana yardım et."],
["Ayşe","پكی، سن طاباغی آل، بن آرپایی آلایم.","Peki, sen tabağı al, ben arpayı alayım."]]},
"okuma":{"baslik":"Ali'nin Evi","cumleler":[
["بو علینك اوی.","Bu Ali'nin evi."],
["او كوچوك فقط كوزل.","Ev küçük fakat güzel."],
["قاپیده بر بایراق وار.","Kapıda bir bayrak var."],
["اوده بر ماصا وار.","Evde bir masa var."],
["ماصاده بر طاباق و بر قارپوز وار.","Masada bir tabak ve bir karpuz var."],
["آناسی آش پیشیریور.","Anası aş pişiriyor."],
["باباسی صو كتیریور.","Babası su getiriyor."]]},
"hikaye":{"baslik":"Ak At","cumleler":[
["علینك بر آتی واردی.","Ali'nin bir atı vardı."],
["آتك رنگی آق ایدی.","Atın rengi ak idi."],
["علی اوكا «آی» دیردی.","Ali ona «Ay» derdi."],
["بر صباح علی قالقدی و باغچه‌یه باقدی.","Bir sabah Ali kalktı ve bahçeye baktı."],
["آت یوقدی!","At yoktu!"],
["علی چوق قورقدی.","Ali çok korktu."],
["«آنا، آتم نره‌ده؟» دیدی.","«Ana, atım nerede?» dedi."],
["آناسی: «بابا‌كه صور» دیدی.","Anası: «Babana sor» dedi."],
["باباسی: «كورمدم، قایانك یاننه باق» دیدی.","Babası: «Görmedim, kayanın yanına bak» dedi."],
["علی قوشدی، قوشدی.","Ali koştu, koştu."],
["بویوك قایانك آردنده بر سس ایشیتدی.","Büyük kayanın ardında bir ses işitti."],
["آق آت اوراده ایدی.","Ak at orada idi."],
["یاننده كوچوك بر طای واردی.","Yanında küçük bir tay vardı."],
["طای آیاغه قالقمق ایستیوردی.","Tay ayağa kalkmak istiyordu."],
["علی كولدی و آته آرپا ویردی.","Ali güldü ve ata arpa verdi."],
["«آی، آرتق سنك ده بر یاوروك وار» دیدی.","«Ay, artık senin de bir yavrun var» dedi."],
["آقشام اوچی برابر اوه دوندیلر.","Akşam üçü beraber eve döndüler."]]},
"sorular":[
["Atın rengi neydi?",["Ak","Kara","Kır"]],
["Ali ata ne ad vermişti?",["Ay","Tay","Kaya"]],
["Babası nereye bakmasını söyledi?",["Kayanın yanına","Pazara","Evin içine"]],
["Atın yanında ne vardı?",["Küçük bir tay","Bir koyun","Bir kuş"]],
["Ali ata ne verdi?",["Arpa","Karpuz","Su"]]]}
yaz("data/osmanlica-ders/a1-01.json",json.dumps(U,ensure_ascii=False,separators=(",",":")))

css=re.search(r"<style>(.*?)</style>",open(os.path.join(K,"arapca-unite.html"),encoding="utf-8").read(),re.S).group(1)
h=open(os.path.join(K,"tools/osmanlica/_govde.html"),encoding="utf-8").read().replace("/*CSS*/",css)
yaz("osmanlica-unite.html",h)
