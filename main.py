from glob import*
n,=glob('/input/*');f=open('/output/'+n[7:-2]+'out','w')
a=iter(open(n).read().split())
I=lambda:int(next(a))
for _ in[0]*I():
 R,w=I(),I()+1;g='#'*w+'#'.join(map(next,[a]*R))+'#'*w;d={g.index('S'):0};q=[*d]
 for x in q:
  for y in x-1,x+1,x-w,x+w:
   if g[y]!='#'and y not in d:d[y]=d[x]+1;q+=y,
 print(d.get(g.index('E'),-1),file=f)
