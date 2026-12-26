import os
import json,collections,re,sys
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from sec import norm
S=json.load(open('sec.json')); TAM=json.load(open('tam.json'))
KAT=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../data/sesli/katalog.json')))['kitaplar']
varU=set(p['u'] for k in KAT if k.get('kay')=='ih' for p in k['p'])
def bayt(s):
    m=re.search(r'([\d.]+)\s*(KB|MB|GB)',s or '',re.I)
    return round(float(m.group(1))*{'KB':1024,'MB':1048576,'GB':1073741824}[m.group(2).upper()]) if m else 0
SERH=re.compile(r'^\s*(شرح|التقريرات|التعليق|تعليق|حواشي|حاشية|دروس|درس|مقامات|منارات|أسهل طريقة|دورة|مجالس|تقريب|توضيح|فوائد)')
def donustur(x):
    at=TAM.get(str(x['id'])) or x['a']
    mp3=sorted([a for a in at if re.search('mp3',a[2] or '',re.I)],key=lambda a:a[0] or 0)
    pdf=[a for a in at if re.search('pdf',a[2] or '',re.I)]
    if not mp3: return None
    return dict(id=x['id'],t=(x['t'] or '').strip(),d=(x['d'] or '').strip(),ya=[y[0] for y in x['y'] if y[0] and y[1]=='author'],yh=[y[0] for y in x['y'] if y[0]],
        tip=x['tip'],cat=x['cat'],o={'exceptional':4,'critical':3,'high':2,'normal':1}.get(x['o'],0),z=x['z'] or 0,
        p=[dict(d=(a[3] or '').strip(),u=a[4],s=bayt(a[1])) for a in mp3],pdf=dict(u=pdf[0][4],s=bayt(pdf[0][1])) if pdf else None)
K=[k for k in (donustur(x) for x in S) if k]
print('kayıt',len(K),'bölüm',sum(len(k['p']) for k in K))
json.dump(K,open('k0.json','w'),ensure_ascii=False)
if __name__=='__main__':
    SERI=re.compile(r'^(.*?\S)\s*\[\s*(\d+)(?:\s*-\s*\d+)?\s*\]\s*(.*)$')
    g=collections.defaultdict(list)
    for k in K:
        m=SERI.match(k['t'])
        if m: g[m.group(1)].append(k)
    for b,L in sorted(g.items(),key=lambda e:-len(e[1])):
        print(len(L),b,'|',collections.Counter(tuple(k['ya'][:2]) for k in L).most_common(3), '| var:',sum(1 for k in L if any(p['u'] in varU for p in k['p'])))
    # tek tek sure tefsirleri vb. kümeler
    def kalip(t): 
        t=norm(t); t=re.sub(r'\[[^\]]*\]','[]',t); t=re.sub(r'سوره \S+( \S+)?','سوره #',t); t=re.sub(r'\d+','#',t); return t[:40]
    c=collections.defaultdict(list)
    for k in K:
        if not SERI.match(k['t']): c[(kalip(k['t']),tuple(k['ya'][:1]))].append(k)
    print('---- kalıplar')
    for b,L in sorted(c.items(),key=lambda e:-len(e[1]))[:40]:
        if len(L)>2: print(len(L),b,[k['t'][:40] for k in L[:3]])
    print('en büyükler',sorted([(len(k['p']),k['t'][:50]) for k in K],reverse=True)[:25])
