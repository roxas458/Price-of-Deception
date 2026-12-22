import struct
import unittest
from tools.inspect_spawn import inspect
from tools.register_profiles import register

class SpawnToolsTests(unittest.TestCase):
    def test_chunks(self):
        self.assertEqual(inspect(struct.pack("<II", 0, 3) + b"abc"), [(0, 3, False)])
    def test_truncated(self):
        with self.assertRaises(ValueError):
            inspect(struct.pack("<II", 0, 4) + b"a")
    def test_profiles(self):
        original = b"[profiles]\r\nfiles = stock ; comment\r\nspecific_characters_files = stock_specific\r\n"
        result = register(original)
        self.assertIn(b"stock, pod_character_profiles ; comment", result)
        self.assertIn(b"stock_specific, pod_specific_characters", result)
        self.assertEqual(register(result), result)
