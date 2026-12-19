from pathlib import Path
import json,sys,csv
p=Path('results')
sys.path.insert(0,'benchmark')
from grade import grade
keys=json.load(open('benchmark/keys.json'))
qs={x['id']:x for x in json.load(open('benchmark/prompts.json'))}
rows=[];summary=[]
def save(f,data):
 if data:
  with f.open('w') as h:
   w=csv.DictWriter(h,fieldnames=data[0]);w.writeheader();w.writerows(data)
for m in ['helium','luna','nano','vai']:
 rs=[]
 for r in map(json.loads,(p/(m+'.jsonl')).read_text().splitlines()):
  k=r['id'];a=keys[k[1:]];q=qs[k]
  assert r['budget']==16384
  r['cost']=r.pop('usd',0)
  d=grade(a,r)
  r.update(d);r.update(model=m,expected=a,topic=q['topic'],vnd=(r['output_tokens']*3.55+r['input_tokens']*1.8)/1000 if m=='vai' else 0)
  rows.append(r);rs.append(r)
 assert len(rs)==len(qs) and {x['id'] for x in rs}==set(qs)
 for s in ['S','R','T','']:
  sub=[r for r in rs if r['id'].startswith(s)]
  totals={x:round(sum(r[x] for r in sub),8) for x in ('exact','hits','slots','capped','blank','valid','detected','false_empty_set','output_tokens','input_tokens','cost','vnd')}
  summary.append(dict(model=m,budget=16384,style=s or 'all',n=len(sub),**totals))
 print(m,16384,len(rs),totals['exact'],totals['capped'],totals['blank'],totals['cost'],totals['vnd'],rs[0]['served'])
save(p/'scores.csv',rows);save(p/'summary.csv',summary)
import html
by={m:{r['id']:r for r in rows if r['model']==m} for m in ['helium','luna','nano','vai']}
common=set.intersection(*(set(d) for d in by.values()))
matched=[]
for m,d in by.items():
 sub=[d[k] for k in sorted(common)]
 matched.append(dict(model=m,n=len(sub),**{x:sum(r[x] for r in sub) for x in ['exact','hits','slots','detected','infeasible','capped','blank','reasoning_only_cap','output_tokens']}))
save(p/'matched.csv',matched)
page='''<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Giỗ Đầu 12 • 16K</title><style>body{background:#181715;color:#eee6d2;font:16px/1.5 system-ui;max-width:920px;margin:auto;padding:4vw}h1,summary,b{color:#eacc82}summary{cursor:pointer}details{border-top:1px solid #736852;padding:14px 0}article{white-space:pre-wrap}td,th{text-align:left;padding:6px}code{overflow-wrap:anywhere}</style><h1>Giỗ Đầu 12 · Khó + Chat</h1><p>16,384 tokens · S standard / R regional / T texting</p>'''
def table(title,data):
 return '<h2>'+title+'</h2><table><tr><th>Model</th><th>Exact</th><th>Slots</th><th>Blanks</th></tr>'+''.join(f"<tr><td>{r['model']}</td><td>{r['exact']}/{r['n']}</td><td>{r['hits']}/{r['slots']}</td><td>{r['blank']}</td></tr>" for r in data)+'</table>'
page+=table(f'{len(common)} shared prompts',matched)
page+='<p>Exact requires the whole array. Slots count individual answers on solvable questions. A blank scores zero. An empty array claims the scenario has no solution.</p>'
page+='<h2>Exact matches by version</h2><table><tr><th>Model</th><th>Standard</th><th>Regional</th><th>Texting</th></tr>'
names={'luna':'GPT-6 Luna','helium':'Gemini Helium','nano':'Mistral 5 Nano','vai':'VAI-1.3.3'}
for m,d in by.items():
 page+='<tr><td>'+names[m]+'</td>'
 for style in 'SRT':
  sub=[d[k] for k in common if k.startswith(style)]
  page+=f"<td>{sum(x['exact'] for x in sub)}/{len(sub)}</td>"
 page+='</tr>'
page+='</table><h2>Questions and answers</h2>'
for k,q in qs.items():
 page+=f"<details><summary>{k} · {q['topic']} · {q['region']}</summary><article>{html.escape(q['prompt'])}</article><p>Key <code>{keys[k[1:]]}</code></p>"
 for m,d in by.items():
  r=d.get(k)
  page+=f'<p><b>{m}</b> '
  if r:page+=('✓' if r['exact'] else '✗')+' <code>'+html.escape(r['answer'] or '(blank)')+'</code> · '+str(r['output_tokens'])+' tokens · '+r['finish']
  else:page+='unrun'
  page+='</p>'
 page+='</details>'
(p/'index.html').write_text(page)
