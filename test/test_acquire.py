import hashlib
import tempfile
import unittest
from pathlib import Path

from scripts.sources.kpu_2024 import verify


class VerifyTest(unittest.TestCase):
    def test_accepts_the_locked_file_and_rejects_a_changed_one(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, "a.pdf")
            path.write_bytes(b"original")
            entry = {"bytes": 8, "sha256": hashlib.sha256(b"original").hexdigest()}
            verify(path, entry)
            path.write_bytes(b"changed!")
            with self.assertRaises(ValueError):
                verify(path, entry)


if __name__ == "__main__":
    unittest.main()
