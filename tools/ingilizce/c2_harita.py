# İngilizce C2 = YDS hazırlık seviyesini data/ingilizce/harita.json'a ekler/günceller ("dosya" alanları korunur)
import json, os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "ingilizce", "harita.json")
L = [("Getting to Know the Exam", "YDS'yi Tanıyalım", "YDS İngilizce: 80 soru, 180 dakika, soru tipleri ve zaman planı · akademik metin dili"),
("Vocabulary Questions", "Kelime Soruları", "Bağlamdan anlam çıkarma · eşdizim · phrasal verb · ek ve kökten tahmin"),
("Conjunctions and Transitions", "Bağlaçlar ve Geçiş İfadeleri", "although / despite / however / whereas / unless · bağlaç soruları"),
("Verbs and Prepositions", "Fiil ve Edat", "Fiil, sıfat ve isim + edat eşleşmeleri: result in / from, contribute to, capable of"),
("Grammar Questions", "Gramer Soruları", "Zaman uyumu, modal, edilgen, koşul, relative clause · YDS'de sık gramer"),
("Cloze Test", "Cloze Test", "Paragrafta boşluk doldurma: bağlam ve bağdaşıklık"),
("Sentence Completion", "Cümle Tamamlama", "Yan cümle ve ana cümle uyumu · zaman ve mantık bağı"),
("Translation into Turkish", "İngilizceden Türkçeye Çeviri", "Anlam eşdeğerliği · uzun isim öbekleri ve yan cümleler"),
("Translation into English", "Türkçeden İngilizceye Çeviri", "Türkçe yapıların İngilizce karşılıkları · seçenek eleme"),
("Paragraph: Main Idea", "Paragraf: Ana Fikir", "Ana fikir, başlık, yazarın amacı ve tutumu"),
("Paragraph: Inference", "Paragraf: Çıkarım", "Çıkarım, ayrıntı, kelime ve zamir göndermesi"),
("Dialogue Completion", "Diyalog Tamamlama", "Konuşma akışı ve uygun cevap"),
("Restatement", "Yakın Anlamlı Cümle", "Aynı anlamı farklı yapıyla söyleme"),
("Paragraph Completion", "Paragrafta Boşluk", "Paragrafa uygun cümleyi bulma"),
("Irrelevant Sentence", "Anlamı Bozan Cümle", "Paragrafın bütünlüğünü bozan cümle"),
("Science and Technology", "Bilim ve Teknoloji", "Alan okuması: bilim metinleri ve terimleri"),
("Health and Medicine", "Sağlık ve Tıp", "Alan okuması: tıp ve sağlık metinleri"),
("History and Civilisation", "Tarih ve Medeniyet", "Alan okuması: tarih metinleri"),
("Economics", "Ekonomi", "Alan okuması: ekonomi ve finans"),
("Society and Psychology", "Toplum ve Psikoloji", "Alan okuması: sosyoloji ve psikoloji"),
("Language and Literature", "Dil ve Edebiyat", "Alan okuması: dil, edebiyat ve kültür"),
("Environment and Nature", "Çevre ve Doğa", "Alan okuması: çevre, iklim ve doğa metinleri"),
("Politics and Law", "Siyaset ve Hukuk", "Alan okuması: siyaset, hukuk ve uluslararası ilişkiler"),
("Final Review", "C2 Tekrar", "Sık hatalar, zaman yönetimi ve son tekrar")]
H = json.load(open(P, encoding="utf-8"))
d = {u["id"]: u["dosya"] for u in H["uniteler"] if u.get("dosya")}
H["seviyeler"] = [s for s in H["seviyeler"] if s["id"] != "C2"] + [{"id": "C2", "ad": "YDS Hazırlık", "unite": 24, "aciklama": "YDS İngilizce hazırlık: soru tipleri ve stratejiler, akademik okuma parçaları ve her ünitede ÖSYM biçiminde mini deneme. +480 akademik kelime."}]
H["uniteler"] = [u for u in H["uniteler"] if u["seviye"] != "C2"]
for i, (ad, tr, konu) in enumerate(L, 1):
    u = {"id": f"c2-{i:02d}", "seviye": "C2", "no": i, "ad": ad, "konu": konu, "tr": tr}
    if u["id"] in d: u["dosya"] = d[u["id"]]
    H["uniteler"].append(u)
open(P, "w", encoding="utf-8").write(json.dumps(H, ensure_ascii=False, indent=1))
print("harita tamam")
