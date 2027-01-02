#!/bin/bash
# derle + kısa rapor + commit: der.sh "ileti"
cd "$(dirname "$0")"; O=$(bash makamat-kur.sh --sayfa 2>&1); N=$(ls makamat-unite/[0-9]*.txt | grep -v /0 | sed 's/.*\///;s/.txt//' | sort -n | tail -1)
echo "$O" | grep -vE "DİPNOTSUZ [1-8].txt|uzun parça [1-8] "; 
if [ -n "$1" ] && echo "$O" | grep -q "hata 0"; then cd ../../..; git add tools/medreseler; git commit -qm "[CF-Pages-Skip] Makāmât: $1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01DAGge49gp9gRtVmwK9DS6T"; git push -q 2>&1 | grep -v remote; fi
