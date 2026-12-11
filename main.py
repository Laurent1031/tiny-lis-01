import os, bisect
c, = os.listdir('/input')
b=open('/output/'+c[:-2]+'out','w')
c,*o=map(int, open('/input/'+c).read().split())
while o:
 n,*o=o;a = []
 for c in o[:n]:s=bisect.bisect_left(a, c);a[s:s+1]= c,
 o=o[n:];print(len(a), file=b)