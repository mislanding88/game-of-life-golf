import os
n=os.listdir('/input')[0]
s=open('/input/'+n).read().split()
R,C,T=map(int,s[:3])
g=['']+s[3:]
exec("g=['']+[''.join('.#'[3in(t:=sum(('.'+r)[x:x+3].count('#')for r in g[y:][:3]),t-(g[y+1][x]=='#'))]for x in range(C))for y in range(R)];"*T)
open('/output/'+n[:-2]+'out','w').write('\n'.join(g[1:]))
