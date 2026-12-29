"""İşârâtü'l-merâm kaynakları, archive.org'dan: KAY=<klasör> python3 isarat-indir.py  ($KAY/pdf/<anahtar>.pdf; .bok olanlar $KAY/<anahtar>.txt olur, isarat-ara.py okur)
.bok sayfa numarası basılı sayfadır; çevrim: '# metin PageVccPsss'. Gerekir: unar, mdbtools."""
import subprocess,json,os,csv,re,urllib.parse
from concurrent.futures import ThreadPoolExecutor
csv.field_size_limit(10**9)
K=os.environ.get('KAY','/home/claude/kay')+'/';os.makedirs(K+'pdf',exist_ok=True);os.makedirs(K+'rar',exist_ok=True)
L={'teb':('20200116_20200116_1138','تبصرة'),'usb':('usul_ad-din_li_al-baghdadi',''),'msr':('al-musamira_sharh_al-musaira_202002',''),'tms':('at-tamhid_fi_usul_ad_din',''),'vsr':('wasiya_al-imam_abu_hanifa_202002',''),'mek':('manaqib_abi_hanifa_202606',''),'ker':('manaqib_abi_hanifa_20260620',''),'alm':('hanafi_20150711_0546',''),'bdy':('20191207_20191207_0951',''),'fkk':('sharh_al-fiqh_al-akbar',''),'bhr':('24092023190932',''),'mvp':('ShrhMawaqif5','')}
def al(t):
    k,(i,_)=t;d=json.loads(subprocess.run(['curl','-sS','-m','60','https://archive.org/metadata/'+i],capture_output=True,text=True).stdout);o=[]
    for x in d['files']:
        n=x['name']
        if n.endswith('_text.pdf') or n[-4:] not in('.pdf','.rar') or 'ط دار الفتح' in n:continue
        m=re.search(r'_(\d+)\.pdf$',n);f=K+('rar/' if n[-4:]=='.rar' else 'pdf/')+k+(('-'+m[1]) if m else '')+n[-4:]
        if not(os.path.exists(f) and os.path.getsize(f)==int(x['size'])):
            r=subprocess.run(['curl','-sSf','--retry','2','-m','500','-o',f,f"https://{d['d1']}{d['dir']}/{urllib.parse.quote(n)}"],capture_output=True,text=True)
            if r.returncode:print(k,n,r.stderr[-200:])
        o.append(f)
    for f in o:
        if f[-4:]=='.rar':
            b=K+'rar/'+k+'_bok';subprocess.run(['unar','-q','-f','-o',b,f]);q=subprocess.run(['find',b,'-name','*.bok'],capture_output=True,text=True).stdout.strip().split('\n')[0]
            T=subprocess.run(['mdb-tables','-1',q],capture_output=True,text=True).stdout.split();t=[x for x in T if re.fullmatch(r'b\d+',x)][0]
            open(K+k+'.csv','wb').write(subprocess.run(['mdb-export',q,t],capture_output=True).stdout);S=[]
            for r in csv.DictReader(open(K+k+'.csv',encoding='utf8')):
                S.append('# '+r['nass'].replace('\u200d','').replace('\r','').replace('\n','\n# ')+' PageV%02dP%03d'%(int(r.get('part') or 1) if str(r.get('part') or 1).isdigit() else 0,int(r['page']) if r['page'].isdigit() else 0))
            open(K+k+'.txt','w',encoding='utf8').write('#META#Header#End#\n'+'\n'.join(S)+'\n')
    return k,[(os.path.basename(f),os.path.getsize(f)//1000) for f in o if os.path.exists(f)]
if __name__=='__main__':
    with ThreadPoolExecutor(8) as E:
        for r in E.map(al,L.items()):print(*r,flush=True)
