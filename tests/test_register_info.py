import unittest
from tools.register_info import register

class RegistrationTests(unittest.TestCase):
    def test_registration(self):
        data = b"[info_portions]\r\nfiles = info_a ; comment\r\n[other]\r\nfiles = other\r\n"
        result = register(data)
        self.assertIn(b"files = info_a, pod_info, pod_campaign_info ; comment", result)
        self.assertIn(b"[other]\r\nfiles = other", result)
        self.assertEqual(register(result), result)
    def test_missing(self):
        with self.assertRaises(ValueError):
            register(b"[other]\nfiles = other\n")
    def test_empty(self):
        self.assertEqual(register(b"[info_portions]\nfiles = \n"), b"[info_portions]\nfiles = pod_info, pod_campaign_info\n")

if __name__ == "__main__":
    unittest.main()
