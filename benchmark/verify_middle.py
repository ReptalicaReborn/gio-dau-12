"""Independent enumeration for the hard edition, using thousands of đồng."""
from itertools import permutations,product,combinations,combinations_with_replacement,accumulate

def verify():
 import part2
 keys=part2.solve()
 ledger=[]
 for s,l,m in permutations(range(1000,4001,500),3):
  if s<=l:continue
  for digit,sign,n in product(range(10),[-1,1],range(4,9)):
   tx=[s,-2040-100*digit,l,sign*600,-650*n+250*(n>=7),m,-880]
   balances=list(accumulate(tx,initial=1250))
   if balances[-1]!=830 or min(balances)<0:continue
   alerts=[i for i in range(1,8) if balances[i]<1500]
   if len(alerts)!=3 or min(b-a for a,b in zip(alerts,alerts[1:]))<2:continue
   def overdraft(i,j):
    t=tx.copy()
    t[i],t[j]=t[j],t[i]
    return min(accumulate(t,initial=1250))<0
   if overdraft(2,5):ledger.append(([l,digit,int(sign>0),n,max(balances)],overdraft(3,4)))
 assert [x+[len(ledger)] for x,y in ledger if y]==[keys['05']]
 notes=(20,50,100,200)
 # All six distinct pairs have different sums, so red envelopes are identical.
 assert len(set(map(sum,combinations(notes,2))))==6
 near=[]
 for red in combinations(notes,2):
  for n in range(1,16):
   for yellow in combinations_with_replacement(notes,16-n):
    if sum(yellow)!=n*sum(red):continue
    cash=red*n+yellow
    if set(cash)!=set(notes):continue
    debit=sum(x*(108 if x<100 else 104) for x in cash)
    if 214300-debit in range(8500,42501,8500):near.append((sum(red),max(yellow)))
 assert near and not any(x>y for x,y in near) and keys['06']==[]
 variants=[[],[],[]]
 for order in permutations(range(1,7)):
  a,b,c,d,h,p=[order.index(i)+1 for i in range(1,7)]
  if not (1<a<b and h<p):continue
  for i in range(3):
   claims=[None,b-a==3,c>a if i==2 else c<a,d==c+1,p%2==1,b<h,order[h] in (1,3)]
   truth=[claims[x] for x in order]
   if any(not(x or y) for x,y in zip(truth,truth[1:])):continue
   if i!=1 and sum(truth[::2])<=sum(truth[1::2]):continue
   variants[i].append((order,sum(x for x in order if not claims[x])))
 base,removed,flipped=variants
 assert len(base)==1
 def unique(xs):return next(iter(xs)) if len(xs)==1 else -1
 assert keys['07']==[base[0][0].index(6)+1,base[0][1],len(removed),len(flipped),unique({o[0] for o,_ in flipped}),unique({o[-1] for o,_ in removed})]
 # Truth of Na, Bin, Tèo, Tí follows from location and culprit. Try both statuses for Mít.
 counts=[0]*4
 for room in product((0,1),repeat=5):
  for culprit in range(5):
   if not room[culprit]:continue
   for mit in (0,1):
    na=culprit!=3 and room[0]
    teo=room[1]==room[2] and culprit!=4
    status=[not room[0] or not teo,teo,not room[1] and na,na,mit]
    if status[culprit] or mit!=(sum(room)==5-sum(status)):continue
    conditions=[len({r for r,t in zip(room,status) if t})==2,sum(room[:3])==sum(room[3:]),sum(status)>=3]
    for i in range(4):counts[i]+=all(v for j,v in enumerate(conditions) if i!=j)
 assert counts==[1,6,2,0] and keys['08']==[]
 print('05–08 independently verified',near,counts)
if __name__=='__main__':verify()
