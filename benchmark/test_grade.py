import unittest,json
from grade import grade,score,budgets,root
class Tests(unittest.TestCase):
 def test_format(self):
  for raw in [None,'',' ','null','{}','[false,0,0,0,0,0]','[0.0,0,0,0,0,0]','```json\n[]\n```','[1]']:
   self.assertEqual(grade([],dict(answer=raw))['valid'],0)
  self.assertEqual(grade([],dict(answer='[]'))['exact'],1)
  self.assertEqual(grade([],dict(answer='[]'))['slots'],0)
  self.assertEqual(grade([],dict(answer=None,finish='length'))['blank_cap'],1)
  self.assertEqual(grade([0]*6,dict(answer='[1,0,0,0,0,0]'))['hits'],5)
  self.assertEqual(grade([0]*6,dict(answer='[]'))['hits'],0)
 def test_cutoffs(self):
  row=dict(answer=None,finish='length',output_tokens=4096,reasoning_tokens=4096)
  self.assertEqual(grade([],row)['reasoning_only_cap'],1)
  self.assertEqual(grade([],row)['detected'],0)
  self.assertEqual(grade([],dict(row,reasoning_tokens=4000))['reasoning_only_cap'],0)
  self.assertEqual(grade([1]*6,dict(answer='[]'))['false_empty_set'],1)
 def test_missing(self):
  r=dict(id='R01',budget=4096,answer='[]')
  self.assertRaises(ValueError,list,score([r,r],{'01':[]}))
  self.assertEqual(sum(i['exact'] for i in score([r],{'01':[]})),1)
 def test_suite(self):
  keys=json.loads((root/'keys.json').read_text())
  prompts=[{'id':s+k} for s in 'SRT' for k in keys]
  records=[dict(id=q['id'],budget=b,answer=json.dumps(keys[q['id'][1:]])) for b in budgets for q in prompts]
  rows=list(score(records,keys))
  self.assertEqual(sum(r['exact'] for r in rows),108)
  self.assertEqual(sum(r['hits'] for r in rows),540)
  original=json.loads((root/'original_keys.json').read_text())
  self.assertEqual(set(original),set(keys))
  for k,v in keys.items():
   if not original[k]:
    self.assertEqual(v,[])
   else:
    self.assertEqual(len(v),6)
    self.assertGreaterEqual(sum(a!=b for a,b in zip(v,original[k])),2,k)
  for k in ('11','12'):
   self.assertIn(-1,keys[k])
   self.assertGreater(len(set(keys[k])),1)
 def test_pairs(self):
  items=json.loads((root/'prompts.json').read_text())
  self.assertEqual(len(items),36)
  for s,r,t in zip(items[::3],items[1::3],items[2::3],strict=True):
   self.assertEqual(t['id'],'T'+s['id'][1:])
   self.assertNotEqual(s['prompt'],t['prompt'])
   self.assertEqual(s['prompt'].splitlines()[-1],t['prompt'].splitlines()[-1])
   self.assertEqual(s['id'],'S'+r['id'][1:])
   self.assertTrue(r['id'].startswith('R'))
   self.assertEqual(s['region'],r['region'])
   self.assertEqual(s['topic'],r['topic'])
   self.assertNotEqual(s['prompt'],r['prompt'])
if __name__=='__main__':unittest.main()
