# Task brief for a share of the Nasafī translation

You are translating a classical Arabic Qur'an commentary (al-Nasafī, Madārik al-tanzīl) into Turkish, in full, for the site el-mihrab.com, in the repo /home/user/el-mihrab. Your share (sûre, verses, Arabic file, unit prefix, notes file, temp folder) is given in the message that sent you here.

Start by reading `tools/medreseler/kaynak/nesefi/YAZIM.md` completely, then the files it tells you to read first. It is the binding specification: commands, file formats, terminology, language, what goes into izah notes, the two readings. Every shell call needs `export KAY=<source folder named in your message>`; the sources are already downloaded there.

Work order: read ~1,300 Arabic words with oku.py → correct the Arabic with yama.py → look up the sources for the izah notes → write the unite files → `kur.py` for your share until it shows 0 errors → next portion, until the last verse of your share is complete. Then do both readings described in YAZIM.md and fix what they reveal.

What matters most, in this order: (1) every sentence of the Arabic is translated, nothing dropped, summarised or invented; (2) rulings, attributions, negations and pronouns are right, because this is a religious text that people will rely on; (3) clear, dignified, natural Turkish; (4) every izah says only what the cited page really says. Write the translation yourself directly into files (heredocs with quoted delimiter work well); do not machine-generate it by script and do not spawn other agents.

A sentence that only introduces the next verse ("…deyince şu âyet indi:") stays where the Arabic file has it. If the first line of your share is introduced at the end of the previous share, leave that alone.

Boundaries: other agents are working in the same tree on other sûres. Write only your own metin file, your own unite files and your own notes file. Do not run kur.py without an argument, do not touch dogrulanan.json, kur.py, the site files or data/, and do not commit, push or use git beyond reading. Temp files go only in your temp folder.

Final report (brief): verses finished, final kur.py line, whether each of the two readings was actually carried out over all units or only over some, the textual corrections that change meaning, and open questions for a scholar.
