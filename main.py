import os
from bisect import*
e=os.environ
i=e.get('MAKEFUN_INPUT_DIR','/input')
o=e.get('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(i)[0]
d=map(int,open(i+'/'+f).read().split())
r=[]
for _ in range(next(d)):
 s=[]
 for _ in range(next(d)):
  j=bisect_left(s,x:=next(d));s[j:j+1]=x,
 r+=str(len(s)),
open(o+'/'+f[:-2]+'out','w').write('\n'.join(r))
