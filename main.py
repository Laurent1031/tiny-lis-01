from bisect import*
from glob import*
f=glob('/input/*')[0];a=map(int,open(f).read().split());next(a);o=[]
for n in a:
 t=[]
 while n:n-=1;x=next(a);i=bisect_left(t,x);t[i:i+1]=x,
 o+=str(len(t)),
open('/output/'+f[7:-2]+'out','w').write('\n'.join(o))
