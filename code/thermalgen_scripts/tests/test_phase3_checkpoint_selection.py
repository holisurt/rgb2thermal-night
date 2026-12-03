"""Older Ultralytics fitness mixes AP50 into selection; enforce registered AP50:95."""
import os
from pathlib import Path
import unittest
import numpy as np

os.environ['YOLO_CONFIG_DIR']=str(Path(__file__).resolve().parents[1]/'results_phase3/ultralytics_settings')
os.environ['MPLCONFIGDIR']=str(Path(__file__).resolve().parents[1]/'results_phase3/matplotlib_cache')
from phase3.train_detector_phase3 import configure_map_only_fitness


class SelectionTests(unittest.TestCase):
    def test_selection_uses_only_map50_95_despite_high_map50(self):
        from ultralytics.utils.metrics import Metric
        metric=Metric()
        metric.all_ap=np.array([[.9,.1,.1,.1,.1,.1,.1,.1,.1,.1]])
        metric.p=np.array([.8]); metric.r=np.array([.7])
        configure_map_only_fitness()
        self.assertAlmostEqual(metric.fitness(),.18)


if __name__=='__main__': unittest.main()
