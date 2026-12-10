import os,bisect
b=bisect.bisect_left
f=os.listdir('/input')[0]
a=[*map(int,open('/input/'+f).read().split())]
p=1;r=[]
while p<len(a):
 d=[];n=a[p];p+=1
 for x in a[p:p+n]:
  j=b(d,x);d[j:j+1]=x,
 p+=n;r+=[len(d)]
open('/output/'+f[:-2]+'out','w').write('\n'.join(map(str,r))+'\n')
