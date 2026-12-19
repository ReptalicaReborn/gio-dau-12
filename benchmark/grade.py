"""Offline scoring. JSONL records: id, budget, answer (raw string), finish, optionally reasoning_tokens and output_tokens."""
import json,csv,sys
from pathlib import Path
from collections import defaultdict
root=Path(__file__).resolve().parent
budgets=(4096,16384,65536)
def grade(key,row):
 raw=row.get('answer')
 try: a=json.loads(raw) if type(raw)==str else None
 except ValueError: a=None
 valid=type(a)==list and len(a) in (0,6) and all(type(x)==int for x in a)
 cap=row.get('finish') in ('length','MAX_TOKENS','max_tokens','max_output_tokens')
 empty=raw is None or type(raw)==str and not raw.strip()
 hit=int(valid and a==key)
 slots=[int(valid and len(a)==6 and x==a[j]) for j,x in enumerate(key)]
 reason=row.get('reasoning_tokens')
 output=row.get('output_tokens')
 only=cap and empty and type(reason)==type(output)==int and reason==output and reason>0
 return dict(infeasible=int(not key),detected=int(not key and hit),false_empty_set=int(bool(key) and valid and a==[]),reasoning_only_cap=int(only),exact=hit,valid=int(valid),capped=int(cap),blank=int(empty),blank_cap=int(empty and cap),reasoning_tokens=row.get('reasoning_tokens',''),output_tokens=row.get('output_tokens',''),hits=sum(slots),slots=len(slots),**{f'q{j+1}':slots[j] if key else '' for j in range(6)})
def score(records,keys):
 groups=defaultdict(dict)
 for r in records:
  k=r['id'];b=r['budget']
  if b not in budgets or k not in {s+i for i in keys for s in 'SRT'} or k in groups[b]:raise ValueError((b,k))
  groups[b][k]=r
 for b,rs in sorted(groups.items()):
  for i,key in sorted(keys.items()):
   for s in 'SRT':
    k=s+i
    yield dict(budget=b,id=k,present=int(k in rs),**grade(key,rs.get(k,{})))
if __name__=='__main__':
 rows=list(score(map(json.loads,open(sys.argv[1])),json.loads((root/'keys.json').read_text())))
 if not rows:sys.exit('No records')
 w=csv.DictWriter(sys.stdout,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 for b in budgets:
  for s in ['S','R','T','']:
   sub=[r for r in rows if r['budget']==b and r['id'].startswith(s)]
   if not sub:continue
   print(b,s or 'all',{k:sum(r[k] for r in sub) for k in ['present','exact','hits','slots','capped','blank_cap','reasoning_only_cap','infeasible','detected','false_empty_set']},file=sys.stderr)
