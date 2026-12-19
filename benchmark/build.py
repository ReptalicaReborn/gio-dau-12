"""Build standalone prompts. Never include the key in the model input."""
from pathlib import Path
import json,runpy
from texting import chat
root=Path(__file__).resolve().parent
regions=['Bắc Bộ','Huế','Nam Bộ','Nghệ An','Quảng Nam','Miền Tây','Nghệ An','Bắc Bộ','Huế','Nam Bộ','Miền Tây','Quảng Nam']
topics=['kinship','lunar','finance','testimony','counterfactual','semantics']
instruction='Chỉ xuất một mảng JSON, không giải thích. Ghi sáu số nguyên theo thứ tự hỏi. Đại lượng không xác định duy nhất ghi -1. Số cách thì ghi đúng số đếm. Quy ước cho toàn bài: tập nghiệm gốc rỗng mã hóa là []. Không dùng công cụ hay nguồn ngoài.'
def dump(name,obj):
 (root/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def build():
 questions=[];keys={}
 for i in range(1,4):
  p=root/f'part{i}.py'
  m=runpy.run_path(str(p)); a=m['solve'](); q=m['items']
  assert set(q)==set(a)=={f'{j:02}' for j in range(4*i-3,4*i+1)}
  dump(f'standard{i}.json',q)
  for k,v in a.items():
   assert type(v)==list and len(v)==(0 if k in ('06','08') else 6) and all(type(x)==int for x in v)
  keys.update(a)
  regional=root/f'regional{i}.json'
  if not regional.exists(): continue
  local=json.loads(regional.read_text())
  assert set(local)==set(q)
  for k in sorted(q):
   idx=int(k)-1
   for style,t in [('S',q[k]),('R',local[k]),('T',chat(k,q[k]))]:
    assert isinstance(t,str) and len(t)>100
    questions.append(dict(id=style+k,topic=topics[idx//2],region=regions[idx],prompt=t.strip()+'\n\n'+instruction))
 if len(keys)==12:
  dump('keys.json',keys)
 if len(questions)==36:
  dump('prompts.json',questions)
  print('Verified',len(questions),'prompts',keys)
 else:
  (root/'prompts.json').unlink(missing_ok=True)
  print('Verified 12 keys. Regional versions ready:', len(questions)//3)
if __name__=='__main__':build()
