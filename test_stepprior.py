"""Synthetic fixtures for offline testing. No system performance is measured."""
import unittest
from stepprior import bench_predictions, coverage_scores, reference_hits

class Fixture:
    def rows(self, table, split=None):
        if table == 'probe_keys':
            return [dict(probe_id='p',kind='paraphrase',source_id='x'),
                    dict(probe_id='q',kind='composition',problem_source_id='x',method_source_id='y')]
        if table == 'role_coverage':
            return [dict(probe_id='q',assigned_role='problem'),dict(probe_id='q',assigned_role='method')]
        return [dict(pair_id='a',strict=True,label='partial_overlap'),
                dict(pair_id='b',strict=True,label='not_covering'),
                dict(pair_id='c',strict=True,label='full_disclosure')]

class UnitChecks(unittest.TestCase):
    def test_blank_not_zero(self):
        r=bench_predictions(Fixture(), Fixture().rows('dispute_keys'))
        self.assertIsNone(r['joint'])
        self.assertEqual(r['macro_f1'],1)
    def test_missing(self):
        with self.assertRaises(ValueError):bench_predictions(Fixture(),[])
    def test_duplicate(self):
        original=Fixture().rows('dispute_keys')
        with self.assertRaises(ValueError):bench_predictions(Fixture(),original+original)
    def test_matched(self):
        a=[dict(probe_id='p',source_id='x',full=True),dict(probe_id='q',source_id='x',full=False)]
        self.assertEqual(coverage_scores(Fixture(),a)['matched'],1)
        a[1]['full']=None
        self.assertEqual(coverage_scores(Fixture(),a)['matched'],0)
    def test_cumulative_hits(self):
        a=[dict(probe_id='q',role=role,reference_ids=['b'],ranked_ids=['a','b'])for role in ('problem','method')]
        self.assertEqual(reference_hits(Fixture(),a),{'n':2,'hit1':0,'hit3':1})
if __name__=='__main__':unittest.main()
