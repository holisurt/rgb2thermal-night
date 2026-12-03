import json
from pathlib import Path
import tempfile
import unittest
from phase3.protocol import require_stage0_pass
from phase3.audit_flir_phase3 import sha256


class ProtocolTests(unittest.TestCase):
    def test_changed_frozen_config_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            out=Path(temp); (out/'stage0').mkdir()
            config=out/'config.json'; config.write_text('{}')
            (out/'stage0/gates.json').write_text(json.dumps({'status':'PASS','hashes':{'config.json':sha256(config)}}))
            require_stage0_pass(out)
            config.write_text('{"changed":true}')
            with self.assertRaises(ValueError): require_stage0_pass(out)

    def test_unresolved_stage0_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            out=Path(temp); (out/'stage0').mkdir()
            (out/'stage0/gates.json').write_text(json.dumps({'status':'UNRESOLVED','hashes':{}}))
            with self.assertRaises(ValueError): require_stage0_pass(out)


if __name__=='__main__': unittest.main()
