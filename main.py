import os
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
for n in os.listdir(I):
 if n.endswith('.in'):
  t=open(I+'/'+n).read().split();k=1;r=[]
  for _ in range(int(t[0])):
   R=int(t[k]);C=int(t[k+1]);k+=2;g=''.join(t[k:k+R]);k+=R;s=g.find('S');e=g.find('E');v={s};q=[s];d=0
   while q and e not in v:
    q=[m for p in q for m in(p-1,p+1,p-C,p+C)if 0<=m<len(g)and m not in v and g[m]!='#'and(m//C==p//C or m%C==p%C)];v|=set(q);d+=1
   r+=[str(d if e in v and s>=0 else -1)]
  open(O+'/'+n[:-3]+'.out','w').write('\n'.join(r)+'\n')
