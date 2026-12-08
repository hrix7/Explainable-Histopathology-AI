import unittest,math,copy
from src.method import *
class MethodTests(unittest.TestCase):
 def test_occlusion_oracle_and_no_mutation(self):
  tile=[[[50,50,120] for _ in range(24)] for _ in range(24)];before=copy.deepcopy(tile);o=occlusion(tile);self.assertEqual(len(o),16);self.assertTrue(all(abs(r['density_score_drop']-1/16)<1e-12 for r in o));self.assertEqual(tile,before)
 def test_invalid(self):
  with self.assertRaises(ValueError):features([[[300,1,1]]*24]*24)
