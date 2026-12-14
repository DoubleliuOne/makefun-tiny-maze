from os import chdir,listdir
chdir('/input');f=listdir()[0];i=iter(open(f).read().split('\n'));o=[]
for _ in range(int(next(i))):
 r,c=map(int,next(i).split());g='\n'.join(next(i)for _ in range(r));w=c+1;n=len(g)
 s={g.index('S')};e=g.index('E');v={*s};d=0
 while s and e not in s:
  d+=1;s={x+t for x in s for t in(1,-1,w,-w)if 0<=x+t<n and g[x+t]>'#'}-v;v|=s
 o+=str(d if e in s else-1),
open('/output/'+f[:-2]+'out','w').write('\n'.join(o))
