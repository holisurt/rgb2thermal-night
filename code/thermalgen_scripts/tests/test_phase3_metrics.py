import unittest
import numpy as np
from phase3.evaluate_phase3_detector import match_predictions, select_threshold, retention


class MetricTests(unittest.TestCase):
    def test_wrong_class_and_duplicate_detection_are_false_positives(self):
        gt=np.array([[0,0,10,10,1]],dtype=float)
        predictions=np.array([[0,0,10,10,.9,0],[0,0,10,10,.8,1],[0,0,10,10,.7,1]])
        matches=match_predictions(predictions,gt)
        self.assertEqual([m['gt_index'] for m in matches],[-1,0,-1])

    def test_matching_prioritizes_confidence_so_threshold_does_not_steal_a_match(self):
        gt=np.array([[0,0,10,10,0]],dtype=float)
        predictions=np.array([[0,0,9,10,.9,0],[0,0,10,10,.2,0]])
        self.assertEqual([m['gt_index'] for m in match_predictions(predictions,gt)],[0,-1])

    def test_validation_threshold_excludes_low_confidence_false_positive(self):
        # Hand-derived: t=.8 includes two TPs and no FP; below .2 adds an FP.
        rows=[{'class_id':0,'confidence':.9,'tp':True},
              {'class_id':1,'confidence':.8,'tp':True},
              {'class_id':1,'confidence':.2,'tp':False}]
        threshold,score=select_threshold(rows,[1,1])
        self.assertEqual(threshold,.8)
        self.assertEqual(score,1.)

    def test_zero_real_metric_has_undefined_retention(self):
        self.assertIsNone(retention(0.,.2))
        self.assertAlmostEqual(retention(.4,.2),50.)


if __name__=='__main__': unittest.main()
