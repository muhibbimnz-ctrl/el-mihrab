# Task brief for a reader (the two readings of a finished share)

The translation of your share of al-Nasafī's Madārik al-tanzīl into Turkish is written but has not been read back. You are its first independent reader. Repo: /home/user/el-mihrab; every shell call needs `export KAY=/tmp/claude-0/s/415226837750/scratchpad/kay`.

Read `tools/medreseler/kaynak/nesefi/YAZIM.md` completely first (binding specification), then `terimler.txt` and `tools/medreseler/serh/SERH-DILI.md`.

1. First reading: put every Arabic line (metin file) next to its Turkish line (unite file) and compare sentence by sentence. Look for: dropped or added sentences, wrong pronoun or subject, inverted ruling or negation, wrong attribution of a view, misread word, wrong sûre/verse number, wrong grammar statement, wrong reader (kārî). Also check the vocalisation of Arabic words written in the Turkish.
2. Check every izah (`k:`) line against the page it cites (`nesefi-ara.py "kod|s c/s"`): does the page really say this? Remove or correct what it does not support.
3. Second reading: only the Turkish, from start to end, as an ordinary reader. Fix unclear or clumsy sentences, inconsistent terms, spelling. The `{…}` pieces read one after another must form a correct, fluent meal of the verse.

Correct the files directly (small exact edits). Where the Arabic text itself is corrupt, fix it with yama.py and add a line to the notes file. Do not restyle what is already right. Finish with `kur.py` on the units: 0 errors. Do not spawn other agents, do not run kur.py without an argument, do not touch other shares, the site files or data/, and do not commit or push.

Report briefly: what you read (which of the three steps over all units), the mistakes that mattered (verse: wrong → right), open questions for a scholar.
