"""Tests of the index completion (reindex.py): merging dolospy index serializations.

    .venv/bin/python -m unittest discover -s detection-methods/aletheia/run-aletheia/tests -v
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from aletheia_runner.reindex import merge_index  # noqa: E402


def canon(d):
    names = {i: n for n, i in d["identifiers"]}
    return {h: frozenset(names[i] for i in g) for h, g in d["index"]}


class MergeIndex(unittest.TestCase):
    def test_adds_versions_and_renumbers_in_version_order(self):
        old = {"k": 27, "w": 15, "identifiers": [["1.10.0", 1], ["1.2.0", 0]],
               "index": [[5, [0, 1]], [7, [1]]]}
        new = {"k": 27, "w": 15, "identifiers": [["1.9.0", 0]], "index": [[5, [0]], [9, [0]]]}
        m = merge_index(old, new)
        self.assertEqual(m["identifiers"], [["1.2.0", 0], ["1.9.0", 1], ["1.10.0", 2]])
        self.assertEqual(canon(m), {5: frozenset({"1.2.0", "1.9.0", "1.10.0"}), 7: frozenset({"1.10.0"}),
                                    9: frozenset({"1.9.0"})})

    def test_old_fingerprints_win_for_versions_in_both(self):
        old = {"k": 27, "w": 15, "identifiers": [["1.0.0", 0]], "index": [[1, [0]]]}
        new = {"k": 27, "w": 15, "identifiers": [["1.0.0", 0], ["2.0.0", 1]], "index": [[2, [0, 1]]]}
        m = merge_index(old, new)
        self.assertEqual(canon(m), {1: frozenset({"1.0.0"}), 2: frozenset({"2.0.0"})})

    def test_new_package_and_kw_check(self):
        new = {"k": 27, "w": 15, "identifiers": [["0.1.0", 0]], "index": [[3, [0]]]}
        self.assertEqual(canon(merge_index(None, new)), {3: frozenset({"0.1.0"})})
        with self.assertRaises(ValueError):
            merge_index({"k": 25, "w": 15, "identifiers": [], "index": []}, new)


if __name__ == "__main__":
    unittest.main()
