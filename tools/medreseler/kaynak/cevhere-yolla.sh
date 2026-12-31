#!/bin/bash
# bitmiş üniteyi commit edip dala gönderir: bash cevhere-yolla.sh <ünite no>
cd "$(dirname "$0")" || exit 1
sed -i "s/1\.–[0-9]*\. ünite/1.–$1. ünite/" ../serh/DEVAM-CEVHERE.md
git add -A . ../serh ../../../data/medreseler
git commit -qm "[CF-Pages-Skip] Cevhere, İthâf, Tuhfe: $1. ünite

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01DAGge5fbBc3HQuJ7VV6NXm"
git push origin HEAD:claude/sira-cevhere 2>&1 | tail -1
