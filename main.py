from glob import*
f=glob('/input/*')[0];t=open(f).read().split();o=[];i=1
for _ in[0]*int(t[0]):
 R,C=map(int,t[i:i+2]);g='#'.join(t[i+2:i+R+2]);i+=R+2;d={g.find('S'):0};q=[*d];W=C+1
 for x in q:
  for y in x-1,x+1,x-W,x+W:
   if len(g)>y>=0!=g[y]!='#'and y not in d:d[y]=d[x]+1;q+=y,
 o+=str(d.get(g.find('E'),-1)),
open('/output/'+f[7:-3]+'.out','w').write('\n'.join(o))
