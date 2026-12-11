# Created and owned by Shoukhin.
import unittest
from tool import audit
def run(a,b,v):return audit(dict(first=a,last=b,received=v))
class Tests(unittest.TestCase):
    def test_bursts(self):
        r=run(0,9,[0,1,4,5,6,9]);self.assertEqual(r["missing_ranges"],[[2,3],[7,8]]);self.assertEqual(r["longest_burst"],2)
    def test_edges(self):self.assertEqual(run(0,9,[3,4])["missing_ranges"],[[0,2],[5,9]])
    def test_all_lost(self):self.assertEqual(run(5,9,[])["longest_burst"],5)
    def test_none_lost(self):self.assertEqual(run(1,3,[1,2,3])["burst_count"],0)
    def test_large(self):
        n=2**63-1;self.assertEqual(run(0,n,[0,n])["lost"],n-1)
    def test_order(self):self.assertEqual(run(0,3,[3,1]),run(0,3,[1,3]))
    def test_fraction(self):self.assertEqual(run(0,5,[0,1,2,3])["loss_fraction"],dict(numerator=1,denominator=3))
    def test_invalid(self):
        for a,b,v in ((2,1,[]),(0,2,[3]),(0,2,[1,1]),(0,2,[True]),(-1,1,[]),(0,1,None)):
            with self.assertRaises(ValueError):run(a,b,v)
