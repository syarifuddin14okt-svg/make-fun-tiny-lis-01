from bisect import*
from glob import*
f,=glob('/input/*');g=open(f.replace('in','out'),'w')
for s in[*open(f)][2::2]:
 d=[]
 for x in map(int,s.split()):p=bisect_left(d,x);d[p:p+1]=x,
 print(len(d),file=g)