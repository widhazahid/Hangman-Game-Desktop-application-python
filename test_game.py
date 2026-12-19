"""Run with python -m unittest from the project directory."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from core import storage
from core.game_engine import HangmanEngine, LEVELS


class GameTests(unittest.TestCase):
    """Protect gameplay and recovery invariants."""

    def test_bags(self) -> None:
        """Play two complete shuffled cycles in every category."""
        g = HangmanEngine(storage.WORDS)
        for k, bank in g.words.items():
            last = ""
            for _ in range(2):
                seen = set()
                for _ in bank:
                    g.start(k, "Medium")
                    self.assertNotEqual(g.word, last)
                    seen.add(g.word)
                    last = g.word
                self.assertEqual(seen, set(bank))

    def test_hint(self) -> None:
        """Spend the final attempt once at every difficulty."""
        for level, n in LEVELS.items():
            g = HangmanEngine({"Test": {"a": "first"}})
            g.start("Test", level)
            for c in "bcdefgh"[: n - 1]:
                g.guess(c)
            self.assertEqual(g.left, 1)
            g.hint()
            g.hint()
            self.assertFalse(g.guess("a"))
            self.assertEqual((g.result, g.left), ("Lost", 0))

    def test_ai(self) -> None:
        """Reject mismatched repetitions and previously missed letters."""
        g = HangmanEngine(
            {"Test": dict.fromkeys(["abba", "abaa", "axxa", "buzz", "acca"], "test")}
        )
        g.start("Test", "Easy")
        g.word = "abba"
        g.guess("A")
        self.assertFalse(g.guess("a"))
        self.assertFalse(g.guess("!"))
        self.assertEqual(g.pattern, "a__a")
        g.guess("x")
        self.assertEqual(g.suggest(), (2, [("b", 0.5), ("c", 0.5)]))
        g.guess("b")
        self.assertEqual((g.score, g.streak), (70, 1))
        g.start("Test", "Hard")
        g.word = "abba"
        g.guess("b")
        g.guess("a")
        self.assertEqual((g.points, g.streak), (80, 2))

    def test_recovery(self) -> None:
        """Regenerate missing, malformed and structurally invalid files."""
        with TemporaryDirectory() as folder, patch.object(
            storage, "DATA", Path(folder)
        ):
            for name in ["words", "stats"]:
                expected = storage.load(name)
                for bad in ["{", "[]", '{"history":null}']:
                    (Path(folder) / (name + ".json")).write_text(bad)
                    self.assertEqual(storage.load(name), expected)
                    self.assertEqual(storage.load(name), expected)
