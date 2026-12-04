#!/usr/bin/env python3
"""Structural checks for the self-contained Parsons page."""

from __future__ import annotations

import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

HTML = Path(__file__).resolve().parent / "parsons-umbrella.html"

VOID = {
    "meta", "link", "img", "input", "br", "hr", "source", "area",
    "col", "embed", "param", "track", "wbr",
}


class StackParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[str] = []
        self.errors: list[str] = []
        self.ids: set[str] = set()

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if "id" in attr:
            self.ids.add(attr["id"])
        if tag not in VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in self.stack:
            while self.stack and self.stack[-1] != tag:
                self.errors.append(f"unclosed {self.stack[-1]} before </{tag}>")
                self.stack.pop()
            if self.stack and self.stack[-1] == tag:
                self.stack.pop()
        else:
            self.errors.append(f"end without start {tag}")


class ParsonsPageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = HTML.read_text(encoding="utf-8")

    def test_file_exists_and_is_html(self):
        self.assertTrue(HTML.exists())
        self.assertIn("<!DOCTYPE html>", self.text)
        self.assertIn("<html", self.text)

    def test_well_formed(self):
        parser = StackParser()
        parser.feed(self.text)
        self.assertEqual(parser.errors, [])
        self.assertEqual(parser.stack, [])
        for needed in ("btn-check", "btn-yes", "btn-no", "btn-en", "btn-hans", "btn-hant", "bank", "program", "selftest-results"):
            self.assertIn(needed, parser.ids, msg=needed)

    def test_contains_if_else_and_both_outputs(self):
        self.assertIn('if raining == "yes":', self.text)
        self.assertIn("else:", self.text)
        self.assertIn("带上雨伞", self.text)
        self.assertIn("把伞留在家里", self.text)
        self.assertIn('if raining == "no":', self.text)  # distractor
        self.assertIn("今天一定要带伞", self.text)  # distractor
        self.assertIn("Bring an umbrella.", self.text)
        self.assertIn("Leave the umbrella.", self.text)

    def test_english_is_the_default_and_chinese_stays_available(self):
        self.assertIn('<html lang="en"', self.text)
        self.assertIn('lang: "en"', self.text)
        self.assertIn('id="btn-en" aria-pressed="true"', self.text)
        self.assertIn('id="btn-hans" aria-pressed="false"', self.text)
        self.assertIn('id="btn-hant" aria-pressed="false"', self.text)
        self.assertRegex(self.text, r'<h1 id="title">Should I Bring an Umbrella\?</h1>')
        self.assertIn("帶上雨傘", self.text)
        self.assertIn("把傘留在家裡", self.text)

    def test_self_contained_no_paid_apis(self):
        self.assertNotIn("fetch(", self.text)
        self.assertNotIn("XMLHttpRequest", self.text)
        self.assertNotIn("api.openai", self.text)
        self.assertNotIn("googleapis", self.text)
        # The only http(s) URL should be the inline SVG namespace, not a network call.
        urls = re.findall(r"https?://[^\s\"<>]+", self.text)
        self.assertTrue(urls)
        self.assertTrue(all("www.w3.org/2000/svg" in u for u in urls), msg=urls)

    def test_not_water_rocket_or_palindrome_topic(self):
        lower = self.text.lower()
        self.assertNotIn("rocket", lower)
        self.assertNotIn("水火箭", self.text)
        self.assertNotIn("palindrome", lower)
        self.assertNotIn("回文", self.text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
