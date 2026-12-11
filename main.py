import os
from bisect import*
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split())
w=open('/output/'+f[:-2]+'out','w')
for _ in[0]*next(a):
 d=[]
 for _ in[0]*next(a):
  x=next(a);i=bisect_left(d,x);d[i:i+1]=x,
 w.write(f'{len(d)}\n')
