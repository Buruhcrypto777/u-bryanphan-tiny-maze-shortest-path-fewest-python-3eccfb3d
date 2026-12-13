import glob
a=[*open(f:=glob.glob('/input/*')[0])][1:]
w=open('/output/%s.out'%f[7:-3],'w')
while a:
 R,C=map(int,a[0].split());C+=1;g=''.join(a[1:1+R])+'#'*C;del a[:1+R];s,e=map(g.find,'SE');d={s:0};q=[s]
 for x in q:
  for k in-1,1,-C,C:
   if g[y:=x+k]>'#'and y not in d:d[y]=d[x]+1;q+=y,
 print(d.get(e,-1),file=w)