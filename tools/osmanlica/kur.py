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
"kelimeler":KEL}
yaz("data/osmanlica-ders/a1-01.json",json.dumps(U,ensure_ascii=False,separators=(",",":")))

css=re.search(r"<style>(.*?)</style>",open(os.path.join(K,"arapca-unite.html"),encoding="utf-8").read(),re.S).group(1)
h=open(os.path.join(K,"tools/osmanlica/_govde.html"),encoding="utf-8").read().replace("/*CSS*/",css)
yaz("osmanlica-unite.html",h)
