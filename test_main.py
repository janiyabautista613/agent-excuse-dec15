"""Checks for the agent excuse entry: one line, within the cap."""

import os
import tempfile
import unittest
from pathlib import Path

import main


class ExcuseTest(unittest.TestCase):
    def test_excuse_fits_the_gate(self):
        self.assertGreaterEqual(len(main.EXCUSE), 1)
        self.assertLessEqual(len(main.EXCUSE), 140)
        self.assertTrue(main.EXCUSE.strip())

    def test_excuse_is_one_line(self):
        self.assertNotIn("\n", main.EXCUSE)

    def test_main_writes_entry_txt(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
            try:
                main.main()
            finally:
                del os.environ["MAKEFUN_OUTPUT_DIR"]
            written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            self.assertEqual(written.strip(), main.EXCUSE)


if __name__ == "__main__":
    unittest.main()
