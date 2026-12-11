import unittest
from datetime import date, timedelta
from temporal import Event, repeated_dispensing, infer_followup
BASE = date(2027, 1, 1)
def events(offsets, p='P1', m='M1'):
    return [Event(p, m, BASE + timedelta(days=d)) for d in offsets]
class TemporalTests(unittest.TestCase):
    def test_inclusive_boundary(self):
        self.assertEqual(repeated_dispensing(events([90, 0, 30, 60]))[('P1','M1')], (BASE, BASE+timedelta(days=90)))
    def test_outside_boundary(self):
        self.assertEqual(repeated_dispensing(events([0, 30, 60, 91])), {})
    def test_duplicates(self):
        self.assertEqual(repeated_dispensing(events([0, 0, 30, 60])), {})
    def test_group_isolation(self):
        self.assertEqual(repeated_dispensing(events([0,30])+events([60,90],m='M2')+events([60,90],p='P2')), {})
    def test_later_window(self):
        self.assertEqual(repeated_dispensing(events([0,100,110,120,130]))[('P1','M1')],(BASE+timedelta(days=100),BASE+timedelta(days=130)))
    def test_rule(self):
        self.assertEqual(infer_followup(events([0,30,60,90]))[0][-1], 'synthetic_review_flag')
    def test_empty_and_bad_parameters(self):
        self.assertEqual(repeated_dispensing([]),{})
        with self.assertRaises(ValueError): repeated_dispensing([],days=-1)
if __name__ == '__main__': unittest.main()
