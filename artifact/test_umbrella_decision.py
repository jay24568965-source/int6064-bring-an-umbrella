#!/usr/bin/env python3
"""Tests for the umbrella if/else algorithm.

These tests prove the runnable program, not only the Parsons puzzle:
yes -> bring an umbrella; no -> leave it. Distractors on the web page
are not required for the algorithm to work.
"""

from __future__ import annotations

import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))

from umbrella_decision import BRING, LEAVE, advise_umbrella, main


class AdviseUmbrellaTests(unittest.TestCase):
    def test_yes_brings_umbrella(self):
        self.assertEqual(advise_umbrella("yes"), BRING)

    def test_no_leaves_umbrella(self):
        self.assertEqual(advise_umbrella("no"), LEAVE)

    def test_yes_is_case_insensitive(self):
        for value in ("YES", "Yes", "Y", "y"):
            self.assertEqual(advise_umbrella(value), BRING, msg=repr(value))

    def test_yes_accepts_chinese(self):
        self.assertEqual(advise_umbrella("是"), BRING)
        self.assertEqual(advise_umbrella("下雨"), BRING)

    def test_strips_whitespace(self):
        self.assertEqual(advise_umbrella("  yes  "), BRING)
        self.assertEqual(advise_umbrella("  no\n"), LEAVE)

    def test_unrecognised_answers_are_treated_as_not_raining(self):
        for value in ("no", "NO", "n", "否", "不下雨", "maybe", "raining", ""):
            self.assertEqual(advise_umbrella(value), LEAVE, msg=repr(value))

    def test_both_branches_are_different(self):
        self.assertNotEqual(advise_umbrella("yes"), advise_umbrella("no"))
        self.assertIn("带上雨伞", advise_umbrella("yes"))
        self.assertIn("Bring an umbrella", advise_umbrella("yes"))
        self.assertIn("把伞留在家里", advise_umbrella("no"))
        self.assertIn("Leave the umbrella", advise_umbrella("no"))


class MainFunctionTests(unittest.TestCase):
    def test_main_yes(self):
        buf = io.StringIO()
        with patch("builtins.input", return_value="yes"), redirect_stdout(buf):
            main()
        self.assertIn("带上雨伞", buf.getvalue())

    def test_main_no(self):
        buf = io.StringIO()
        with patch("builtins.input", return_value="no"), redirect_stdout(buf):
            main()
        self.assertIn("把伞留在家里", buf.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
