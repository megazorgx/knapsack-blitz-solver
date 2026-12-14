import os
i=os.listdir('/input')[0]
nums=list(map(int,open('/input/'+i,'rb').read().split()))
n,m=nums[0],nums[1]
ans=-1
if n==1:
    ans=0
elif m>=n-1:
    it=iter(nums[2:])
    e=[];ap=e.append
    for u,v,w in zip(it,it,it):
        if u!=v:ap(w<<32|u<<16|v)
    e.sort()
    p=list(range(n));sz=[1]*n;tot=0;need=n-1
    for x in e:
        u=x>>16&65535;v=x&65535
        a=u
        while p[a]!=a:p[a]=p[p[a]];a=p[a]
        b=v
        while p[b]!=b:p[b]=p[p[b]];b=p[b]
        if a!=b:
            if sz[a]<sz[b]:a,b=b,a
            p[b]=a;sz[a]+=sz[b];tot+=x>>32;need-=1
            if not need:break
    if not need:ans=tot
open('/output/'+i[:-2]+'out','w').write(str(ans))
