"""Exercise the real Qt layout without opening a desktop window."""

import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from PyQt5.QtWidgets import QApplication
from PyQt5.QtTest import QTest
from core import storage
from ui.main_window import MainWindow


class LayoutTests(unittest.TestCase):
    """Keep user data isolated from layout checks."""

    def test_board(self) -> None:
        """Check both full-sized and scrollable views after a correct guess."""
        app = QApplication.instance() or QApplication([])
        with tempfile.TemporaryDirectory() as folder, patch.object(
            storage, "DATA", Path(folder)
        ):
            storage.save("stats", dict(storage.STATS, theme="Midnight", best=80))
            window = MainWindow()
            self.assertEqual(window.s["theme"], "Slate")
            self.assertEqual(window.s["best"], 80)
            window.show()
            window.play(window.g.word[0])
            for width, height, small in [
                (1366, 680, False),
                (1920, 990, False),
                (760, 460, True),
            ]:
                window.resize(width, height)
                QTest.qWait(100)
                app.processEvents()
                scroll = window.scroll
                self.assertEqual(scroll.verticalScrollBar().maximum() > 0, small)
                self.assertEqual(scroll.horizontalScrollBar().maximum() > 0, small)
                self.assertGreaterEqual(window.figure.width(), 220)
                self.assertGreaterEqual(window.figure.height(), 220)
                self.assertGreaterEqual(window.banner.height(), 42)
                for key in window.keys.values():
                    self.assertGreaterEqual(min(key.width(), key.height()), 42)
                for action in (window.auto, window.suggest, window.hint_button):
                    self.assertGreaterEqual(action.height(), 40)
                    self.assertGreater(action.y(), window.banner.geometry().bottom())
                row = window.tiles.parentWidget()
                self.assertGreaterEqual(row.height(), 64)
                self.assertLess(row.geometry().bottom(), window.banner.y())
                for value in window.metrics:
                    self.assertGreaterEqual(
                        value.height(), value.fontMetrics().height()
                    )
                    self.assertLess(value.geometry().bottom(), row.y())
            scroll.ensureWidgetVisible(window.keys["m"])
            app.processEvents()
            self.assertTrue(
                scroll.viewport()
                .rect()
                .contains(
                    window.keys["m"].mapTo(
                        scroll.viewport(), window.keys["m"].rect().center()
                    )
                )
            )
            window.close()
            window.deleteLater()
