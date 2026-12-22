import tempfile
import unittest
from pathlib import Path
from tools.install_overlay import stage

class OverlayTests(unittest.TestCase):
    def test_stage(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "source"
            (source / "scripts").mkdir(parents=True)
            (source / "scripts" / "pod_campaign.script").write_text("-- test")
            dest = root / "overlay"
            stage(source, dest)
            self.assertTrue((dest / "gamedata/scripts/pod_campaign.script").is_file())
            with self.assertRaises(FileExistsError):
                stage(source, dest)
    def test_missing_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaises(ValueError):
                stage(root / "source", root / "overlay")
