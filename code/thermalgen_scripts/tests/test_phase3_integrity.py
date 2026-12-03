import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from phase3.integrity import verify_checkpoint, verify_generation, validate_run_signature, verify_environment


class IntegrityTests(unittest.TestCase):
    def test_arbitrary_same_architecture_weights_are_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); (root/'model.safetensors').write_bytes(b'wrong weights')
            with self.assertRaises(ValueError): verify_checkpoint(root,'registered',{'sha256':'registered'})

    def test_replaced_synthetic_file_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); (root/'synthetic_thermal/test').mkdir(parents=True)
            image=root/'synthetic_thermal/test/a.png'; image.write_bytes(b'original')
            config=root/'configs'; config.mkdir(); (config/'thermalgen_config.json').write_text('{}')
            manifests=root/'manifests'; manifests.mkdir(); (manifests/'split_manifest.json').write_text('{}')
            digest=hashlib.sha256(b'{}').hexdigest()
            data={'status':'PASS','mode':'full','count':1,'run_id':'run', 'config_sha256':digest,
                  'checkpoint_sha256':'checkpoint','records':[{'sample_id':'a','synthetic_output_path':str(image),
                  'prediction_file_sha256':hashlib.sha256(b'original').hexdigest(),
                  'split_manifest_sha256':digest,'thermalgen_config_sha256':digest,
                  'generator_checkpoint_sha256':'checkpoint','status':'PASS','actual_nfe_model_calls':20}]}
            verify_generation(root,data,[{'sample_id':'a'}],'run','checkpoint')
            image.write_bytes(b'replacement')
            with self.assertRaises(ValueError): verify_generation(root,data,[{'sample_id':'a'}],'run','checkpoint')

    def test_pilot_cannot_be_resumed_as_full_training(self):
        with self.assertRaises(ValueError):
            validate_run_signature({'mode':'pilot','seed':42},{'mode':'full','seed':42})

    def test_package_version_drift_is_rejected(self):
        with self.assertRaises(ValueError):
            verify_environment({'ultralytics':'8.3.180'},{'ultralytics':'8.4.171'})


if __name__=='__main__': unittest.main()
