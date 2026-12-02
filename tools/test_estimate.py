import copy
import json
import unittest
from pathlib import Path
from estimate import calculate

class EstimateTest(unittest.TestCase):
    def setUp(self):
        self.data=json.loads((Path(__file__).resolve().parents[1]/'examples/estimates.json').read_text(encoding='utf-8'))
    def test_totals(self):
        t=calculate(self.data)['totals']
        self.assertEqual(t['total']['none']['hours'],[21,39,61])
        self.assertAlmostEqual(t['total']['recent']['hours'][1],30.75)
        self.assertEqual(t['correction']['none']['hours'][1],34)
    def test_duplicate(self):
        x=copy.deepcopy(self.data); x['lots'][1]['findings']=x['lots'][0]['findings']
        with self.assertRaises(ValueError): calculate(x)
    def test_cycle(self):
        x=copy.deepcopy(self.data); x['lots'][0]['depends_on']=['L-02']; x['lots'][1]['depends_on']=['L-01']
        with self.assertRaises(ValueError): calculate(x)
    def test_protected(self):
        self.data['lots'][0]['factors']={'recent':{'review':[.5,.5,.5]}}
        with self.assertRaises(ValueError): calculate(self.data)
    def test_unordered(self):
        self.data['lots'][0]['phases']['tests']=[3,2,1]
        with self.assertRaises(ValueError): calculate(self.data)
    def test_negative_saving(self):
        self.data['lots'][0]['factors']={'recent':{'implementation':[2,3,4]}}
        self.assertLess(calculate(self.data)['lots'][0]['scenarios']['recent']['likely_saving_percent'],0)

if __name__=='__main__': unittest.main()
