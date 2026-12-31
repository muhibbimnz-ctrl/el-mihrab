# on_fet, on_iht dizinleri
import sys,importlib.util,pickle
s=importlib.util.spec_from_file_location('a','/home/user/el-mihrab/tools/medreseler/kaynak/bidaye-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
kat=lambda x:' '.join(w for w in x.replace('ؤ','و').replace('ئ','ي').split() if len(w)>1)
for k in('fet','iht'):
    d={a:kat(b) for a,b in A.yukle(k).items()};pickle.dump(d,open(f'/home/user/bidaye-kaynak/on_{k}.pkl','wb'));print(k,len(d),list(d.items())[5][1][:150])
