# Created and owned by Shoukhin.
import unittest
from tool import merge
def h(counts,total,bounds=None,unit="ms"):
    return {"unit":unit,"bounds":[10,20,50] if bounds is None else bounds,"counts":counts,"total":total}
class Tests(unittest.TestCase):
    def test_merge(self):
        r=merge([h([4,8,9],10),h([2,4,5],5)],[50,90,99])
        self.assertEqual(r["counts"],[6,12,14])
        self.assertEqual(r["total"],15)
        self.assertEqual(r["overflow"],1)
        self.assertEqual(r["percentiles"][0],{"percentile":50,"rank":8,"lower":10,"lower_inclusive":False,"upper":20})
    def test_first(self):
        p=merge([h([1,1,1],1)],[100])["percentiles"][0]
        self.assertTrue(p["lower_inclusive"]);self.assertEqual(p["lower"],0)
    def test_overflow(self):
        self.assertIsNone(merge([h([0,1,2],3)],[100])["percentiles"][0]["upper"])
    def test_empty(self):
        self.assertIsNone(merge([h([0,0,0],0)],[50])["percentiles"][0]["rank"])
    def test_compatible(self):
        with self.assertRaises(ValueError):merge([h([1,1,1],1),h([1,1,1],1,unit="bytes")],[50])
        with self.assertRaises(ValueError):merge([h([1,1,1],1),h([1,1,1],1,[10,21,50])],[50])
    def test_bad_counts(self):
        for item in (h([1,0,1],1),h([1,2,3],2),h([True,2,3],3),h([1,2,3],3,[10,10,50]),h([1],1)):
            with self.assertRaises(ValueError):merge([item],[50])
    def test_bad_percentiles(self):
        for p in ([0],[101],[True],[50,50],None):
            with self.assertRaises(ValueError):merge([h([1,1,1],1)],p)
    def test_large_integer(self):
        n=10**25
        p=merge([h([n,n,n],2*n)],[50])["percentiles"][0]
        self.assertEqual(p["rank"],n)
        self.assertEqual(p["upper"],10)
