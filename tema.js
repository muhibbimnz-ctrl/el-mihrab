/* el-Mihrâb ortak görünüm (tema.css ile birlikte). <head> içinde, stillerden sonra eşzamanlı yüklenmeli.
   v1225: Gece Mavisi / Sabah Ferahlığı / Klasik seçimi kalktı; tek görünüm uygulamanın kendi renkleridir.
   Eski seçim kaydı (mihrab.tema, kadem.tema) okunmaz. Tema.al() her zaman 'a' döner. */
(function(){
 function uygula(){document.documentElement.dataset.tema='a';var m=document.querySelector('meta[name="theme-color"]');if(m)m.content='#F6F0E3'}
 window.Tema={al:function(){return'a'},uygula:uygula,ayarla:uygula};uygula();
})();
