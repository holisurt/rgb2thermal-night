"""Integrity gates: catch invalid labels and training/test contamination."""
import unittest
from pathlib import Path
import tempfile
import xml.etree.ElementTree as ET

from phase3.audit_flir_phase3 import parse_annotation, validate_splits


class AuditTests(unittest.TestCase):
    def annotation(self, box):
        root = ET.fromstring('<Annotation><size><width>640</width><height>512</height></size>'
                             '<object><name>car</name><bndbox>' +
                             ''.join(f'<{k}>{v}</{k}>' for k, v in zip(
                                 ['xmin', 'ymin', 'xmax', 'ymax'], box)) +
                             '</bndbox></object></Annotation>')
        return root

    def test_one_pixel_overflow_is_repaired_and_logged(self):
        labels, repairs = parse_annotation(self.annotation([0, 145, 641, 401]), 'sample')
        self.assertEqual(labels, [{'class_name': 'car', 'xyxy': [0., 145., 640., 401.]}])
        self.assertEqual(repairs[0]['original_xyxy'], [0., 145., 641., 401.])

    def test_large_overflow_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_annotation(self.annotation([0, 145, 700, 401]), 'sample')

    def test_zero_area_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_annotation(self.annotation([10, 10, 10, 20]), 'sample')

    def test_split_overlap_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_splits(['a', 'b'], ['b', 'c'])

    def test_duplicate_sample_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_splits(['a', 'a'], ['c'])


if __name__ == '__main__':
    unittest.main()
