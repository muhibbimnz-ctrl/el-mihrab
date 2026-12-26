#!/bin/sh
# kaydet.sh "ileti": derle dışı; dalda kaydet ve gönder
cd /home/user/el-mihrab && git add -A tools data && git commit -qm "[CF-Pages-Skip] fethbab: $1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01DAGge6taZ8ou7ZKubznywr" && git push -q origin claude/sira-fethbab; git status -sb | head -1
