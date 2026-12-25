"""Bulûğu'l-merâm yazım kolaylığı (depo kökünden): python3 tools/medreseler/kaynak/bulug-kur.py serh/bulug1.txt
Şerh dosyasındaki kısaltmaları yerinde açar (ikinci kez çalıştırmak zarar vermez):
  p: #12        → harekeli metni kaynak/bulug.txt'den alır (12. hadis); p: #M3 → mukaddimenin 3. parçası; p: ##12 → aynısı, başına ١٢ numarası konur (konu üniteleri)
  ky: @bt 1/56 | not   → kaynağın tam adı (KAY sözlüğü)
Üniteler [°¿] işareti kalmış hadisi alırsa durur: önce kaynak/bulug.txt'de harekesine bakılır."""
import re,sys
KAY={'bt':'Mağribî, el-Bedrü’t-temâm','feth':'İbn Hacer, Fethu’l-bârî','nev':'Nevevî, Şerhu Müslim','umde':'Aynî, Umdetü’l-kārî','nasb':'Zeylaî, Nasbu’r-râye','tel':'İbn Hacer, et-Telhîsu’l-habîr',
'hid':'Mergīnânî, el-Hidâye','bin':'Aynî, el-Binâye','kad':'İbnü’l-Hümâm, Fethu’l-kadîr','bed':'Kâsânî, Bedâiu’s-sanâi‘','red':'İbn Âbidîn, Reddü’l-muhtâr',
'mug':'Hatîb eş-Şirbînî, Mugni’l-muhtâc','mec':'Nevevî, el-Mecmû‘','zah':'Karâfî, ez-Zahîre','hat':'Hattâb, Mevâhibü’l-celîl','rus':'İbn Rüşd, Bidâyetü’l-müctehid',
'kud':'İbn Kudâme, el-Mugnî','kes':'Buhûtî, Keşşâfü’l-kınâ‘','ins':'Merdâvî, el-İnsâf','ist':'İbn Abdilber, el-İstizkâr','hatt':'Hattâbî, Meâlimü’s-sünen','isa':'İbn Hacer, el-İsâbe','tak':'İbn Hacer, Takrîbü’t-Tehzîb','zur':'Zürkānî, Şerhu’l-Muvatta’',
'bm':'İbn Hacer, Bulûğu’l-merâm (Züheyrî neşri)','bmf':'İbn Hacer, Bulûğu’l-merâm (Fahl neşri)'}
if __name__=='__main__':
    M=dict(l.split('| ',1) for l in open('tools/medreseler/kaynak/bulug.txt',encoding='utf8').read().split('\n') if '| ' in l and l[0]!='#')
    f='tools/medreseler/'+sys.argv[1] if sys.argv[1].startswith('serh/') else sys.argv[1];S=[];e=0;AR=str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')
    for no,l in enumerate(open(f,encoding='utf8').read().split('\n'),1):
        m=re.match(r'p: #(M?\d+[bc]?)$',l)
        if m:
            t=M[m[1]].strip()
            if re.search('[°¿]',t):print('HAREKE BEKLİYOR',m[1],t);e=1
            l='p: '+t
        m=re.match(r'p: ##(\d+)([bc]?)$',l)
        if m:   # konu ünitesi: metnin başına hadis numarası konur
            t=M[m[1]+m[2]].strip()
            if re.search('[°¿]',t):print('HAREKE BEKLİYOR',m[1],t);e=1
            l='p: '+m[1].translate(AR)+({'b':'ب','c':'ج'}.get(m[2],''))+' - '+t
        m=re.match(r'ky: @(\w+) (\S+) \| *(.*)$',l)
        if m:l=f'ky: {KAY[m[1]]}, '+(m[2] if '/' in m[2] else 's. '+m[2])+' | '+m[3]
        assert not l.startswith('ky: @'),(no,l);S.append(l)
    if e:sys.exit(1)
    open(f,'w',encoding='utf8').write('\n'.join(S))
