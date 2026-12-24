"""Amended district tables and hand-transcribed scan pages. Invented figures."""
import json
import tempfile
import unittest
from pathlib import Path

from scripts.build_dpr_2024 import apply_amendment
from scripts.sources.candidate_annex import Block
from scripts.sources.transcription import load


def block(district, party, total):
    return Block(district, party, total, [], total)


class AmendmentTest(unittest.TestCase):
    original = [block("A I", 1, 10), block("A I", 2, 20), block("B I", 1, 30)]

    def test_an_amended_district_replaces_the_original_one_whole(self):
        result = apply_amendment(self.original, [block("A I", 1, 11), block("A I", 2, 19)])
        self.assertEqual(sorted((b.district, b.party_number, b.total) for b in result),
                         [("A I", 1, 11), ("A I", 2, 19), ("B I", 1, 30)])

    def test_a_partial_amended_district_is_refused(self):
        with self.assertRaises(ValueError):
            apply_amendment(self.original, [block("A I", 1, 11)])


class TranscriptionTest(unittest.TestCase):
    def write(self, folder, digest):
        path = Path(folder, "t.json")
        path.write_text(json.dumps({"a.pdf": {"sha256": digest, "blocks": [
            {"district": "A I", "party": 1, "page": 3, "partyOnly": 5,
             "candidates": [[1, "CALON", 2]], "total": 7}]}}), encoding="utf-8")
        return path

    def test_reads_blocks_for_the_locked_file(self):
        with tempfile.TemporaryDirectory() as folder:
            (found,) = load(self.write(folder, "abc"), {"a.pdf": "abc"})["a.pdf"]
            self.assertEqual((found.party_only, found.candidates[0].votes, found.total), (5, 2, 7))

    def test_refuses_a_transcription_of_a_different_file(self):
        with tempfile.TemporaryDirectory() as folder, self.assertRaises(ValueError):
            load(self.write(folder, "abc"), {"a.pdf": "def"})

    def test_no_file_means_no_transcriptions(self):
        self.assertEqual(load(Path("does-not-exist.json"), {}), {})


if __name__ == "__main__":
    unittest.main()
