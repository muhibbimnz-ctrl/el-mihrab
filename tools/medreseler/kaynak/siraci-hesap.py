#!/usr/bin/env python3
"""es-Sirâcî'nin özel hesapları (zevi'l-erhâm, hünsâ, haml, mefkūd, mukāseme, münâsaha) baştan hesaplanır ve kitabın verdiğiyle karşılaştırılır.
Kişi: (yollar, adet). Yol: kuşakların cinsiyeti, 'K' kız/kadın, 'E' oğul/erkek; son harf kişinin kendisi. Birden çok yol = birden çok cihet."""
from fractions import Fraction as F
from math import lcm
H=0
def bak(ad,bul,kit):
    global H
    if bul!=kit:H+=1;print('HATA',ad,bul,'kitap',kit)
    else:print('tutuyor:',ad,kit)
W={'E':2,'K':1}
def yusuf(P,top=F(1)):          # kişiler ve yönleri sayılır
    w=[len(y)*n*W[y[0][-1]] for y,n in P];return [top*x/sum(w) for x in w]
def muhammed(P,top=F(1)):       # sıfat asıldan, sayı fer'den
    R=[F(0)]*len(P)
    def bol(L,pay,k):
        if not L:return
        uz=len(L[0][1])
        if k==uz-1:
            w=[W[y[k]]*n for _,y,n in L]
            for (i,_,_),x in zip(L,w):R[i]+=pay*x/sum(w)
            return
        if len({y[k] for _,y,_ in L})==1:return bol(L,pay,k+1)
        t=sum(W[y[k]]*n for _,y,n in L)
        for c in 'EK':
            G=[q for q in L if q[1][k]==c];bol(G,pay*sum(W[c]*n for _,_,n in G)/t,k+1)
    bol([(i,y,n) for i,(Y,n) in enumerate(P) for y in Y],top,0);return R
def sayi(R,P=None):
    d=lcm(*[(r/(P[i][1] if P else 1)).denominator for i,r in enumerate(R)]);return d,[int(r*d) for r in R]
# 1. sınıf: on iki kişi (Karaçi s. 77, Cürcânî s. 175–178)
B=['KKKKKKKKKEEE','KKKKKKKKKKKK','KKKKKKEEEKKE','KKKEEEKKEKKK','KKEKEKKKKKEK','KEKEKKEKKKKK']
P=[([''.join(b[i] for b in B)],1) for i in range(12)]
bak('on iki kişi, Muhammed',sayi(muhammed(P)),(60,[1,2,3,4,6,2,6,3,9,4,8,12]));bak('on iki kişi, Ebû Yûsuf',sayi(yusuf(P)),(15,[1,2,1,2,1,1,2,1,1,1,1,1]))
P=[(['KE'],1),(['KK'],1)];bak('kızın oğlu ve kızı',(sayi(yusuf(P)),sayi(muhammed(P))),((3,[2,1]),(3,[2,1])))
P=[(['KEK'],1),(['KKE'],1)];bak('kızın oğlunun kızı ve kızının oğlu',(sayi(yusuf(P)),sayi(muhammed(P))),((3,[1,2]),(3,[2,1])))
P=[(['KKKE'],2),(['KKEK'],1),(['KEKK'],2)];bak('iki oğul, kız, iki kız',(sayi(yusuf(P),P),sayi(muhammed(P),P)),((7,[4,1,2]),(28,[6,6,16])))
P=[(['KKK','KEK'],2),(['KKE'],1)];bak('iki yönlü iki kız ve oğul',(sayi(yusuf(P)),sayi(muhammed(P),P)),((3,[2,1]),(28,[22,6])))
# 3. sınıf
E=[('ana bir kardeş kızı',F(1,3)*F(1,3)),('ana bir kız kardeş oğlu',F(1,3)*F(1,3)),('ana bir kız kardeş kızı',F(1,3)*F(1,3)),('öz erkek kardeş kızı',F(2,3)*F(1,2)),('öz kız kardeş oğlu',F(1,3)*F(2,3)),('öz kız kardeş kızı',F(1,3)*F(1,3))]
bak('dağınık kardeş çocukları, Muhammed',sayi([x for _,x in E]),(9,[1,1,1,3,2,1]));bak('aynısı, Ebû Yûsuf (öz kardeş çocukları)',sayi(yusuf([(['EK'],1),(['KE'],1),(['KK'],1)])),(4,[1,2,1]))
# 4. sınıfın çocukları (Cürcânî s. 200–204)
A=[(['KKE'],2),(['KEK','EKK'],2)];N=[(['KKK'],2),(['KEE','EKE'],2)]
bak('hala-teyze torunları, Ebû Yûsuf',sayi([F(2,3)*x for x in yusuf(A)]+[F(1,3)*x for x in yusuf(N)],A+N),(30,[10,10,2,8]))
# Aynı misalde Muhammed'e göre usul 36'da 4, 20, 2, 10 verir; Abdülhamîd neşri s. 203'te 6, 18, 2, 10 basılıdır (iki halanın 12 sehmi 2'ye 1 bölünmeliyken yarı yarıya bölünmüş). Misal metnin değil şerhindir; ünitelere alınmadı.
bak('hala-teyze torunları, Muhammed (usulün verdiği)',sayi([F(2,3)*x for x in muhammed(A)]+[F(1,3)*x for x in muhammed(N)],A+N),(36,[4,20,2,10]))
# mukāseme
bak('dede, öz ve iki baba bir kız kardeş',sayi([F(2,5),F(1,2),F(1,20),F(1,20)]),(20,[8,10,1,1]))
bak('ekderiyye',sayi([F(3,9),F(2,9),F(4,9)*F(2,3),F(4,9)*F(1,3)]),(27,[9,6,8,4]))
# münâsaha
k,z,a=F(4,16),F(9,16),F(3,16);e,an,ba=k/4,k/4,k/2;bu=a+z/6;o,kz=z/3,z/6;L=[e,ba,an,o,o,kz,bu/2,bu/4,bu/4]
bak('münâsaha',sayi(L),(128,[8,16,8,24,24,12,18,9,9]))
# hünsâ: oğul, kız, hünsâ
bak('hünsâ, Ebû Yûsuf: kişi payının yarıları',sayi([F(1)/(1+F(1,2)+F(3,4)),F(1,2)/(1+F(1,2)+F(3,4)),F(3,4)/(1+F(1,2)+F(3,4))]),(9,[4,2,3]))
bak('hünsâ, Muhammed: iki meselenin yarısı',sayi([(F(2,5)+F(2,4))/2,(F(1,5)+F(1,4))/2,(F(2,5)+F(1,4))/2]),(40,[18,9,13]))
# haml: kız, ana, baba, eş, ana karnındaki çocuk
er=dict(es=F(1,8),ana=F(1,6),baba=F(1,6));kal=1-sum(er.values());kzE=kal/3;dis=dict(es=F(3,27),ana=F(4,27),baba=F(4,27));kzK=F(16,27)/2
t=lcm(24,27);bak('haml ortak payda',t,216);bak('haml: erkek farz edilince eş/ana/baba',[int(x*t) for x in er.values()],[27,36,36]);bak('haml: kız farz edilince',[int(x*t) for x in dis.values()],[24,32,32])
bak('haml: dört oğul farz edilince kıza',kal/9*t,F(13));bak('haml: bekletilen',t-24-32-32-13,115);bak('haml ölü doğarsa',(F(1,2)*t-13,t-F(1,2)*t-27-36-36),(F(95),F(9)))
# mefkūd (Cürcânî s. 222): koca, iki öz kız kardeş, kayıp öz erkek kardeş
hay=[F(1,2),F(1,8),F(1,8),F(1,4)];olu=[F(3,7),F(2,7),F(2,7)];m=lcm(8,7)
bak('mefkūd',(m,int(min(hay[0],olu[0])*m),int(min(hay[1],olu[1])*m),m-24-7-7),(56,24,7,18))
print('hata',H)
