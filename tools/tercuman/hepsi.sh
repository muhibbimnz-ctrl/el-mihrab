#!/usr/bin/env bash
# Tercüman verisini baştan kurar. Kullanım: bash tools/tercuman/hepsi.sh /yol/tatoeba-challenge
# (git clone --depth 1 https://github.com/Helsinki-NLP/tatoeba-challenge). Sonra tercuman.js > SURUM ve sw.js sürümü artırılır.
set -euo pipefail; cd "$(dirname "$0")/../.."
python3 tools/tercuman/derle.py; python3 tools/tercuman/ek.py "$1"; [ "${2:-}" = sozluk ] && python3 tools/tercuman/sozluge_ver.py; node tools/tercuman/arsiv.mjs
