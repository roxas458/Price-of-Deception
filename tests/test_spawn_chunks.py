import struct
import unittest
from tools.spawn_chunks import decode, encode

class SpawnChunkTests(unittest.TestCase):
    def test_roundtrip(self):
        data = struct.pack("<II", 0, 0) + struct.pack("<II", 0x80000001, 3) + b"abc"
        chunks = decode(data)
        self.assertTrue(chunks[1].compressed)
        self.assertEqual(encode(chunks), data)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            decode(b"abc")
