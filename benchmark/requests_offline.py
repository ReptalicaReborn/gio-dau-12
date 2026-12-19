"""Create one OpenRouter request per line. No network calls."""
import json,sys
from grade import root,budgets
model,b=sys.argv[1:]
budget=int(b)
if budget not in budgets:raise ValueError(budget)
for p in json.loads((root/'prompts.json').read_text()):
 print(json.dumps(dict(id=p['id'],budget=budget,body=dict(model=model,max_tokens=budget,messages=[dict(role='user',content=p['prompt'])])),ensure_ascii=False))
