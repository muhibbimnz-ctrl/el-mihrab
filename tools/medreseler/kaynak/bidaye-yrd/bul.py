import pickle,sys,re
d=pickle.load(open('/home/user/bidaye-kaynak/on_bid.pkl','rb'))
if len(sys.argv)<2:
    print(type(d),len(d)); x=list(d.items())[700] if isinstance(d,dict) else d[700]; print(str(x)[:500]);sys.exit()
it=d.items() if isinstance(d,dict) else enumerate(d)
for r in sys.argv[1:]:
    print('==',r)
    n=0
    for k,v in (d.items() if isinstance(d,dict) else enumerate(d)):
        s=v if isinstance(v,str) else str(v)
        for m in re.finditer(r,s):
            print(k,'|',s[max(0,m.start()-70):m.end()+90]);n+=1
            if n>5:break
        if n>5:break
