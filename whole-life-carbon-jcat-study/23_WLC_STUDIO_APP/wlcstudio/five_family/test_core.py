import unittest
from .core import evaluate, mask, load_registry

class TestCore(unittest.TestCase):
    def test_mask(self):
        self.assertEqual(mask([1,1,1]),1)
        self.assertEqual(mask([1,None,0]),0)
        self.assertIsNone(mask([1,None,1]))
    def test_registry(self):
        self.assertEqual(len(load_registry()["units70"]),70)
        self.assertEqual(len(load_registry()["destinations"]),21)
    def test_all_families_partial(self):
        I=lambda k:{"input":k}
        R=lambda k:{"ref":k}
        condition={"left":I("rate"),"op":"lt","right":1}
        nodes=[
            {"id":"conversion","family":"F1","expr":{"values":[2,4],"exponents":[1,-1]}},
            {"id":"production","family":"F2","expr":{"rows":[{"factors":[R("conversion"),20]}]}},
            {"id":"operation","family":"F3","expr":{"period":5,"kernels":[{"amplitude":3,"s":0,"l":10}]}},
            {"id":"state","family":"F4","expr":{"A":1,"b":2,"u0":1,"n":2}},
            {"id":"direct","family":"F5","expr":{"terms":[{"value":R("production"),"sign":1},{"value":R("state"),"sign":1}]}},
            {"id":"unknown1","family":"F2","when":[condition],"expr":{"rows":[{"factors":[2,I("rate")]}]}},
            {"id":"unknown2","family":"F1","when":[condition],"expr":{"values":[I("rate")],"exponents":[1]}},
            {"id":"excluded","family":"F2","when":[condition,{"left":0,"op":"gt","right":1}],"expr":{"rows":[{"factors":[I("unneeded")]}]}}
        ]
        plan={"nodes":nodes,"contributions":[{"node":n,"stage":"A","sign":1} for n in ("direct","operation","unknown1","unknown2","excluded")]}
        r=evaluate(plan,{})
        self.assertEqual(r["calculated_total"],30)
        self.assertIsNone(r["total"])
        self.assertEqual(r["missing_inputs"],{"rate":["unknown1","unknown2"]})
        self.assertEqual(r["units"]["excluded"]["status"],"excluded")
        self.assertEqual(evaluate(plan,{"rate":0.5})["total"],31.5)
    def test_guard_false_not_zero(self):
        plan={"nodes":[{"id":"a","family":"F1","guards":[{"left":-1,"op":"ge","right":0}],"expr":{"values":[1],"exponents":[1]}}],"contributions":[{"node":"a","stage":"A","sign":1}]}
        r=evaluate(plan,{})
        self.assertIsNone(r["total"])
        self.assertEqual(r["units"]["a"]["status"],"invalid")
    def test_transfer(self):
        plan={"nodes":[{"id":"share","family":"F1","expr":{"values":[4],"exponents":[1]}}],"contributions":[{"node":"share","stage":"B2","sign":1},{"node":"share","stage":"B6","sign":-1}]}
        self.assertEqual(evaluate(plan,{})["total"],0)
if __name__ == "__main__":
    unittest.main()
