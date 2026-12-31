"""mesarik-numara-elle.txt'deki doğrulanmış numaraları mesarik-numara.txt'ye işler (bütün kitabı yeniden aramadan)."""
import re
P='tools/medreseler/kaynak/mesarik-numara';E={l.split('|')[0].strip():l.strip() for l in open(P+'-elle.txt') if re.match('-?[0-9]',l)}
L=[E.pop(l.split('|')[0].strip(),l.rstrip('\n')) for l in open(P+'.txt')];open(P+'.txt','w').write('\n'.join(L+list(E.values()))+'\n')
