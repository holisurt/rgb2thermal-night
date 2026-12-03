"""Protect split grouping and shared annotation geometry."""
import unittest
from phase3.prepare_yolo_flir import grouped_validation, yolo_labels


class PrepareTests(unittest.TestCase):
    def test_grouped_validation_hits_target_without_splitting_groups(self):
        groups = {0: ['a','b'], 1:['c','d','e'], 2:['f','g','h','i']}
        selected = grouped_validation(groups, 5, 42)
        self.assertEqual(len(selected), 5)
        for values in groups.values():
            self.assertIn(len(set(values)&selected), [0,len(values)])
        self.assertEqual(selected, grouped_validation(groups, 5, 42))

    def test_shared_resize_preserves_normalized_box_coordinates(self):
        labels = [{'class_name':'car','xyxy':[160,128,480,384]}]
        self.assertEqual(yolo_labels(labels, {'car':1}), '1 0.50000000 0.50000000 0.50000000 0.50000000\n')


if __name__ == '__main__':
    unittest.main()
