import os
from bisect import*
n=os.listdir('/input')[0]
d=iter(map(int,open('/input/'+n).read().split()))
o=[]
for _ in range(next(d)):
 a=[]
 for _ in range(next(d)):
  j=bisect_left(a,x:=next(d));a[j:j+1]=x,
 o+=[len(a)]
print(*o,sep='\n',file=open('/output/'+n[:-2]+'out','w'))
