#!/bin/bash
# On iki tek kitabın PDF'i (depo kökünden): bash tools/medreseler/tek/pdf.sh [kitap…]
B() { [ -n "$S" ] && [[ " $S " != *" $1 "* ]] && return; python3 tools/medreseler/pdf_serh.py "$1" "$2" "$3" "$4"; }
S="$*"
B emsile "Emsile" "الأمثلة" "Müellifi kesin bilinmiyor"
B bina "Binâü’l-ef‘âl" "بناء الأفعال" "Müellifi kesin bilinmiyor"
B maksud "Maksûd" "المقصود" "İmâm-ı Âzam’a nisbet edilir (tartışmalı)"
B izzi "İzzî (Tasrîfü’l-İzzî)" "التصريف العزي" "İzzeddîn ez-Zencânî"
B avamil "Avâmil-i Cürcânî" "العوامل المائة" "Abdülkâhir el-Cürcânî (ö. 471/1078)"
B birgivi "Avâmil-i Birgivî" "العوامل للبركوي" "İmam Birgivî (ö. 981/1573)"
B izhar "İzhâru’l-esrâr" "إظهار الأسرار" "İmam Birgivî (ö. 981/1573)"
B zuruf "Zurûf" "الظروف" "Molla Yûnus el-Erkatînî"
B kavirab "Kavâidü’l-i‘râb" "الإعراب عن قواعد الإعراب" "İbn Hişâm el-Ensârî (ö. 761/1360)"
B acur "Âcurrûmiyye" "الآجرومية" "İbn Âcurrûm es-Sanhâcî (ö. 723/1323)"
B katr "Katru’n-nedâ" "قطر الندى وبل الصدى" "İbn Hişâm el-Ensârî (ö. 761/1360)"
B kafiye "el-Kâfiye" "الكافية" "İbnü’l-Hâcib (ö. 646/1249)"
