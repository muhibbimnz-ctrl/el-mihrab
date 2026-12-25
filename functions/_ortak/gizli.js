/* Geliştirme dosyaları (kurulum notları, kurallar, araçlar) depoda durur ama siteden verilmez.
   Pages deponun kökünü yayımladığı için bu yolların her biri functions/ altındaki aynı adlı dosyayla 404 döndürür.
   data/kadem/anahtar.json kapatılmaz: kadem.html ve yonetim.html şifre girişinde onu okur (gizli değildir, yalnız tuz ve tur sayısı). */
export const kapali = () => new Response('404\n', { status: 404, headers: { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff', 'X-Robots-Tag': 'noindex' } });
