#!/usr/bin/env bash
# Cloudflare Pages yayın klasörünü (dist/) kurar: depodaki geliştirme dosyaları yayına girmez.
# Pages ayarı (bir kez): Build command = bash tools/yayin.sh · Build output directory = dist   (functions/ kökte kalır, Pages oradan okur)
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf dist && mkdir dist
git ls-files -z | grep -zvE '^(tools|functions|android|\.github)/|^[^/]*\.md$|^(firestore\.rules|wrangler\.toml|\.gitignore|\.nojekyll)$' | xargs -0 cp -l --parents -t dist
node tools/medreseler/parcala.mjs dist
rm -f dist/medrese-ana-veri.js && node tools/medrese/ana-veri.mjs dist
for f in index.html sw.js _headers data/kadem/anahtar.json .well-known/assetlinks.json data/medreseler/serh/bulug/_l.json; do test -f "dist/$f" || { echo "eksik: $f"; exit 1; }; done
for f in tools functions android .github README.md HESAP-KURULUM.md firestore.rules wrangler.toml; do test ! -e "dist/$f" || { echo "yayına girmemeli: $f"; exit 1; }; done
n=$(find dist -type f | wc -l); test "$n" -lt 19000 || { echo "dosya sayısı sınıra yaklaştı: $n (Pages sınırı 20000)"; exit 1; }
echo "dist hazır: $(find dist -type f | wc -l) dosya"
