"""Bir ünitenin bölümlerini değiştirir; yeni dosyada olmayan bölümler (kelime kartları, kelime alıştırmaları) kalır.
Kullanım: python3 degistir.py yeni.txt ...   (ilk satır: #N NN|Yeni ad ; ardından #G günlük cümle, #S durum, #D #D, #H, #I)"""
import sys,re,os
for yeni in sys.argv[1:]:
    Y=re.split(r'(?m)^(?=#)',open(yeni).read().strip()+'\n');Y=[y for y in Y if y.strip()]
    n,ad=Y[0][3:].strip().split('|');f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'kaynak',n+'.txt')
    B=[b for b in re.split(r'(?m)^(?=#)',open(f).read()) if b.strip()];u=B[0].strip().split('|');u[1]=ad
    har={y[1] for y in Y[1:]};assert har<=set('GSDHI'),har
    open(f,'w').write('|'.join(u)+'\n'+''.join(x for h in 'KQBGSDEHIR' for x in (Y[1:] if h in har else B) if x[1]==h))
