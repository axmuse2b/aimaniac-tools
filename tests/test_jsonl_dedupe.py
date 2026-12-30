import unittest
from aimaniac_tools.jsonl_dedupe import dedupe
class T(unittest.TestCase):
    def test_first(self):
        out,e=dedupe(['{"id":1,"v":"a"}','{"id":1,"v":"b"}','{"id":2}'],"id")
        self.assertEqual([r.get("v") for r in out],["a",None]); self.assertEqual(e,0)
    def test_last(self):
        out,_=dedupe(['{"id":1,"v":"a"}','{"id":1,"v":"b"}'],"id","last")
        self.assertEqual(out[0]["v"],"b")
    def test_missing_and_invalid(self):
        out,e=dedupe(['{"x":1}','not json','{"id":3}'],"id")
        self.assertEqual(len(out),2); self.assertEqual(e,1)
    def test_nested_key(self):
        out,e=dedupe(['{"user":{"id":1},"v":"a"}','{"user":{"id":1},"v":"b"}','{"user":{}}','{"id":1}'],"user.id")
        self.assertEqual([r.get("v") for r in out],["a",None,None]); self.assertEqual(e,0)
    def test_nested_key_last(self):
        out,_=dedupe(['{"a":{"b":[1,2]},"v":"x"}','{"a":{"b":[1,2]},"v":"y"}'],"a.b","last")
        self.assertEqual(out[0]["v"],"y")
if __name__=="__main__": unittest.main()
