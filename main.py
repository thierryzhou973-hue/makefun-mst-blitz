import glob,os,sys
f=glob.glob('/input/*')[0]
d=list(map(int,open(f,'rb').read().split()))
n,m=d[0],d[1];p=list(range(n));r=[0]*n
def find(x):
 while p[x]!=x:p[x]=p[p[x]];x=p[x]
 return x
it=iter(d[2:]);e=sorted((w,u,v) for u,v,w in zip(it,it,it))
tot=c=0
for w,u,v in e:
 a,b=find(u),find(v)
 if a!=b:
  if r[a]<r[b]:a,b=b,a
  p[b]=a;r[a]+=r[a]==r[b];tot+=w;c+=1
  if c==n-1:break
os.makedirs('/output',exist_ok=True)
open('/output/'+f.split('/')[-1][:-2]+'out','w').write(str(tot if c==n-1 else -1))
