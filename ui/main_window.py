from functools import partial
from string import ascii_lowercase
from time import monotonic
from typing import Callable
from PyQt5.QtCore import Qt, QTimer, QVariantAnimation
from PyQt5.QtGui import QColor, QKeyEvent
from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QScrollArea,
    QScroller,
    QWidget,
    QFrame,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QPushButton,
    QCheckBox,
    QComboBox,
    QLabel,
    QGraphicsDropShadowEffect,
    QMessageBox,
    QDialog,
    QLayout,
    QSizePolicy,
)
from core.game_engine import HangmanEngine, LEVELS
from core.storage import load, save
from ui.dialogs import label, WordsDialog, stats_dialog
from ui.hangman_widget import HangmanWidget
from ui.styles import theme, RED, GREEN, LIGHT


def button(text: str, slot: Callable, style: str = "") -> QPushButton:
    """Bind a click without forwarding the check state."""
    b = QPushButton(text)
    b.setObjectName(style)
    b.clicked.connect(lambda: slot())
    return b


def card(layout: QLayout, stretch: int = 0) -> QVBoxLayout:
    """Add a padded surface with a soft shadow."""
    frame = QFrame()
    frame.setObjectName("card")
    shadow = QGraphicsDropShadowEffect(frame)
    shadow.setBlurRadius(22)
    shadow.setOffset(0, 5)
    shadow.setColor(QColor(0, 0, 0, 65))
    frame.setGraphicsEffect(shadow)
    layout.addWidget(frame, stretch)
    box = QVBoxLayout(frame)
    box.setContentsMargins(14, 12, 14, 12)
    box.setSpacing(10)
    return box


def clock(seconds: int) -> str:
    """Format seconds as a stopwatch."""
    return f"{seconds//60:02}:{seconds%60:02}"


class Selector(QComboBox):
    """Let game shortcuts pass through closed selectors."""

    def keyPressEvent(self, event: QKeyEvent) -> None:
        """Keep arrow navigation and pass letters to the board."""
        if Qt.Key_A <= event.key() <= Qt.Key_Z or event.key() in (
            Qt.Key_Return,
            Qt.Key_Enter,
        ):
            event.ignore()
        else:
            super().keyPressEvent(event)


class MainWindow(QMainWindow):
    """Coordinate the game, persistent preferences and visible controls."""

    def __init__(self) -> None:
        """Build the controls once and start the first round."""
        super().__init__()
        self.setWindowTitle("Hangman")
        screen = QApplication.primaryScreen().availableGeometry()
        self.resize(min(1120, screen.width() - 40), min(760, screen.height() - 64))
        self.s = load("stats")
        self.g = HangmanEngine(load("words"), self.s["streak"])
        self.setStyleSheet(theme(self.s["theme"]))
        self.root = QWidget()
        self.root.setObjectName("board")
        self.scroll = QScrollArea()
        self.scroll.setFrameShape(QFrame.NoFrame)
        self.scroll.setWidgetResizable(True)
        self.scroll.setWidget(self.root)
        self.scroll.verticalScrollBar().setSingleStep(16)
        self.scroll.horizontalScrollBar().setSingleStep(16)
        QScroller.grabGesture(self.scroll.viewport(), QScroller.TouchGesture)
        self.setCentralWidget(self.scroll)
        box = QVBoxLayout(self.root)
        box.setContentsMargins(16, 10, 16, 10)
        box.setSpacing(10)
        box.setSizeConstraint(QLayout.SetMinAndMaxSize)
        top = QHBoxLayout()
        box.addLayout(top)
        top.addWidget(label("HANGMAN", "brand"))
        top.addStretch()
        top.addWidget(button("Manage Words", self.manage))
        top.addWidget(
            button("Stats && History", lambda: stats_dialog(self, self.s, self.g.words))
        )
        self.palette_box = Selector()
        self.palette_box.addItems(["Slate", "Ocean"])
        self.palette_box.setCurrentText(self.s["theme"])
        self.palette_box.currentTextChanged.connect(self.preferences)
        top.addWidget(self.palette_box)
        controls = QHBoxLayout()
        box.addLayout(controls)
        self.category = Selector()
        self.level = Selector()
        for name, combo, values in [
            ("category", self.category, self.g.words),
            ("difficulty", self.level, LEVELS),
        ]:
            controls.addWidget(label(name.upper(), "caption"))
            combo.addItems(list(values))
            combo.setCurrentText(self.s[name])
            combo.setMinimumWidth(145 if name == "category" else 120)
            combo.setSizeAdjustPolicy(QComboBox.AdjustToContents)
            combo.activated.connect(self.change)
            controls.addWidget(combo)
        controls.addStretch()
        self.options = {}
        for name, title in [
            ("sound", "Sound"),
            ("timer", "Timer"),
            ("challenge", "Hard 60s"),
        ]:
            check = QCheckBox(title)
            check.setChecked(self.s[name])
            check.clicked.connect(
                self.change if name == "challenge" else self.preferences
            )
            controls.addWidget(check)
            self.options[name] = check
        controls.addWidget(button("New Game", self.change, "primary"))
        middle = QHBoxLayout()
        middle.setSpacing(12)
        box.addLayout(middle, 1)
        left = card(middle, 3)
        self.attempts = label("", "caption")
        left.addWidget(self.attempts)
        self.figure = HangmanWidget()
        left.addWidget(self.figure, 1)
        self.meter = QHBoxLayout()
        left.addLayout(self.meter)
        right = card(middle, 7)
        metrics = QHBoxLayout()
        right.addLayout(metrics)
        self.metrics = []
        for title in ["SCORE", "COMBO", "STREAK", "BEST STREAK", "TIME"]:
            col = QVBoxLayout()
            metrics.addLayout(col, 1)
            col.setSpacing(2)
            caption = label(title, "caption")
            caption.setMinimumHeight(18)
            caption.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Minimum)
            col.addWidget(caption)
            self.metrics.append(label("", "metric"))
            value = self.metrics[-1]
            value.setMinimumHeight(28)
            value.setProperty("combo", title == "COMBO")
            value.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Minimum)
            col.addWidget(value)
        right.addStretch()
        row = QWidget()
        row.setMinimumHeight(64)
        row.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
        self.tiles = QHBoxLayout(row)
        self.tiles.setContentsMargins(0, 0, 0, 0)
        self.tiles.setAlignment(Qt.AlignCenter)
        self.tiles.setSpacing(5)
        right.addWidget(row)
        self.clue = label("")
        self.clue.setAlignment(Qt.AlignCenter)
        self.clue.setWordWrap(True)
        right.addWidget(self.clue)
        right.addStretch()
        self.banner = label("")
        self.banner.setMinimumHeight(42)
        self.banner.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
        self.banner.setAlignment(Qt.AlignCenter)
        right.addWidget(self.banner)
        self.fade = QVariantAnimation(self)
        self.fade.setDuration(320)
        self.fade.valueChanged.connect(self.tint)
        self.explanation = label("")
        self.explanation.setAlignment(Qt.AlignCenter)
        right.addWidget(self.explanation)
        actions = QHBoxLayout()
        right.addLayout(actions)
        self.hint_button = button("Hint   −1   (H)", self.hint, "hint")
        self.suggest = button("Suggest", partial(self.ai, False))
        self.auto = button("AI Guess", partial(self.ai, True), "ai")
        for b in (self.hint_button, self.suggest, self.auto):
            b.setMinimumHeight(40)
            b.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
            actions.addWidget(b)
        keyboard = card(box)
        info = QHBoxLayout()
        keyboard.addLayout(info)
        self.used = label("", "caption")
        info.addWidget(self.used)
        info.addStretch()
        info.addWidget(label("Shift+H guesses H   •   Enter replays after a round"))
        grid = QGridLayout()
        grid.setSpacing(8)
        keyboard.addLayout(grid)
        self.keys = {}
        for i, row in enumerate(["qwertyuiop", "asdfghjkl", "zxcvbnm"]):
            for j, c in enumerate(row):
                b = button(c.upper(), partial(self.play, c), "key")
                b.setMinimumSize(42, 42)
                b.setProperty("keycap", True)
                b.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
                grid.addWidget(b, i, 10 - len(row) + 2 * j, 1, 2)
                self.keys[c] = b
        for i in range(20):
            grid.setColumnStretch(i, 1)
        self.summary_timer = QTimer(self)
        self.summary_timer.setSingleShot(True)
        self.summary_timer.timeout.connect(lambda: self.summary())
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.start()
        self.timer.start(200)

    def preferences(self) -> None:
        """Save toggles and refresh the palette."""
        self.s.update({k: v.isChecked() for k, v in self.options.items()})
        self.s.update(
            theme=self.palette_box.currentText(),
            category=self.category.currentText(),
            difficulty=self.level.currentText(),
        )
        if self.styleSheet() != theme(self.s["theme"]):
            self.setStyleSheet(theme(self.s["theme"]))
        if not save("stats", self.s):
            self.statusBar().showMessage(
                "Stats could not be saved. Check data folder permissions."
            )
        else:
            self.statusBar().clearMessage()

    def change(self) -> None:
        """Confirm before discarding any ongoing progress."""
        g = self.g
        if (
            not g.result
            and (g.used or g.hinted or self.timed)
            and QMessageBox.question(
                self,
                "Restart round?",
                "Discard this round and its points? Completed games stay saved.",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No,
            )
            != QMessageBox.Yes
        ):
            self.category.setCurrentText(g.category)
            self.level.setCurrentText(g.difficulty)
            self.options["challenge"].setChecked(self.s["challenge"])
            return
        self.preferences()
        self.start()

    def start(self) -> None:
        """Rebuild the variable-length tile and attempt rows."""
        g = self.g
        self.recorded = False
        self.summary_timer.stop()
        g.start(self.category.currentText(), self.level.currentText())
        self.options["challenge"].setEnabled(g.difficulty == "Hard")
        self.timed = g.difficulty == "Hard" and self.s["challenge"]
        self.started = monotonic()
        self.highlight = ""
        for layout, count in [(self.tiles, len(g.word)), (self.meter, g.limit)]:
            while layout.count():
                layout.takeAt(0).widget().deleteLater()
            for _ in range(count):
                tile = label("", "tile")
                tile.setAlignment(Qt.AlignCenter)
                if layout == self.tiles:
                    tile.setMinimumSize(28, 64)
                else:
                    tile.setFixedHeight(8)
                tile.setMaximumWidth(52)
                tile.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
                layout.addWidget(tile)
        self.explanation.setText("Suggest highlights a key. AI Guess plays it.")
        self.feedback("Pick a letter to begin", LIGHT)
        self.refresh()
        self.setFocus()

    def tick(self) -> None:
        """Use monotonic time so delayed timer events cannot extend play."""
        if self.g.result:
            return
        self.elapsed = int(monotonic() - self.started)
        self.metrics[-1].setText(
            clock(max(0, 60 - self.elapsed))
            if self.timed
            else clock(self.elapsed) if self.s["timer"] else "—"
        )
        if self.timed and self.elapsed >= 60 and not QApplication.activeModalWidget():
            self.g.finish(False)
            self.refresh()

    def ready(self) -> bool:
        """Check expiry before accepting an action."""
        g = self.g
        if g.result:
            return False
        stamp = self.started
        self.tick()
        return stamp == self.started and not g.result

    def play(self, c: str, automatic: bool = False) -> None:
        """Apply keyboard, mouse or solver input."""
        g = self.g
        if not self.ready() or not g.guess(c):
            return
        self.highlight = ""
        if not automatic:
            self.explanation.clear()
        hit = c in g.word
        self.feedback(
            c.upper()
            + (
                "   •   Correct!   +" + str(10 * min(3, g.combo))
                if hit
                else "   •   Miss   −1 attempt"
            ),
            GREEN if hit else RED,
        )
        self.refresh()

    def ai(self, submit: bool) -> None:
        """Explain the best three coverage percentages before a move."""
        if not self.ready():
            return
        n, rank = self.g.suggest()
        if not rank:
            return
        self.highlight = rank[0][0]
        self.explanation.setText(
            f"{n} matching word(s)   •   "
            + "     ".join(f"{c.upper()} {p:.0%}" for c, p in rank)
        )
        if submit:
            self.play(self.highlight, True)
        else:
            self.refresh()

    def hint(self) -> None:
        """Show the clue even when it ends the game."""
        if not self.ready() or self.g.hinted:
            return
        self.g.hint()
        self.feedback("Hint revealed   •   −1 attempt", LIGHT)
        self.refresh()

    def tint(self, color: QColor) -> None:
        """Blend the banner background toward the new feedback color."""
        self.banner.setStyleSheet(
            f"background:rgba({color.red()},{color.green()},{color.blue()},34);color:#F8FAFC;border:1px solid {color.name()};border-radius:10px;padding:5px;font-weight:bold"
        )

    def feedback(self, message: str, color: str) -> None:
        """Animate a message and optionally play the platform alert."""
        self.banner.setText(message)
        previous = self.fade.currentValue() or QColor(LIGHT)
        self.fade.stop()
        self.fade.setStartValue(previous)
        self.fade.setEndValue(QColor(color))
        self.fade.start()
        if self.s["sound"] and color != LIGHT:
            try:
                QApplication.beep()
            except RuntimeError:
                pass

    def refresh(self) -> None:
        """Render state and record a newly finished round."""
        g = self.g
        if g.result:
            if self.recorded:
                return
            self.recorded = True
            self.s["history"].append(
                dict(
                    category=g.category,
                    result=g.result,
                    points=g.points,
                    seconds=self.elapsed,
                )
            )
            self.s.update(
                best=max(self.s["best"], g.points),
                streak=g.streak,
                record=max(g.streak, self.s["record"]),
            )
            self.preferences()
            self.feedback(
                "You won!" if g.result == "Won" else "Game over",
                GREEN if g.result == "Won" else RED,
            )
        else:
            self.tick()
            if g.result:
                return
        for item, value in zip(
            self.metrics,
            [
                g.score + (0 if g.result else g.points),
                f"×{min(3,g.combo)}",
                g.streak,
                self.s["record"],
            ],
        ):
            item.setText(str(value))
        self.attempts.setText(f"ATTEMPTS LEFT     {g.left} / {g.limit}")
        self.figure.reveal(g.limit - g.left, g.limit)
        for i in range(g.limit):
            color = GREEN if i < g.left else "#475569"
            self.meter.itemAt(i).widget().setStyleSheet(
                f"background:{color};border:none;border-radius:4px"
            )
        for i, c in enumerate(g.word if g.result else g.pattern):
            self.tiles.itemAt(i).widget().setText(c.upper())
        self.clue.setText(g.clue if g.hinted else "")
        self.clue.setVisible(g.hinted)
        self.used.setText("USED    " + (" ".join(g.used).upper() or "—"))
        for c, b in self.keys.items():
            style = (
                ("hit" if c in g.word else "miss")
                if c in g.used
                else "suggested" if c == self.highlight and not g.result else "key"
            )
            b.setObjectName(style)
            b.setEnabled(not g.result and c not in g.used)
            b.style().unpolish(b)
            b.style().polish(b)
        self.hint_button.setEnabled(not g.result and not g.hinted)
        for b in [self.suggest, self.auto]:
            b.setEnabled(bool(g.suggest()[1]))
        if g.result:
            self.summary_timer.start(360)

    def summary(self) -> None:
        """Offer replay or leave the revealed board available."""
        g = self.g
        if not g.result:
            return
        if QApplication.activeModalWidget():
            self.summary_timer.start(200)
            return
        d = QDialog(self)
        d.setWindowTitle("Round summary")
        d.setFixedWidth(410)
        layout = QVBoxLayout(d)
        layout.setContentsMargins(26, 26, 26, 26)
        layout.setSpacing(16)
        layout.addWidget(
            label("YOU WON" if g.result == "Won" else "GAME OVER", "caption")
        )
        layout.addWidget(label(g.word.upper(), "metric"))
        clue = label(g.clue)
        clue.setWordWrap(True)
        layout.addWidget(clue)
        layout.addWidget(
            label(
                f"{g.points} points     •     {clock(self.elapsed)}     •     Streak {g.streak}"
            )
        )
        replay = button("Play Again", d.accept, "primary")
        replay.setDefault(True)
        layout.addWidget(replay)
        if d.exec_():
            self.start()
        d.deleteLater()

    def manage(self) -> None:
        """Make new categories selectable without interrupting play."""
        d = WordsDialog(self, self.g.words)
        if d.exec_():
            k, w = d.added
            if self.category.findText(k) < 0:
                self.category.addItem(k)
            if self.g.bags.get(k):
                self.g.bags[k].insert(0, w)
            self.statusBar().showMessage("Word saved to " + k, 3000)
        d.deleteLater()

    def keyPressEvent(self, event: QKeyEvent) -> None:
        """Reserve plain H for a clue and Shift+H for a letter."""
        if event.isAutoRepeat():
            return
        key = event.key()
        if self.g.result:
            if key in (Qt.Key_Return, Qt.Key_Enter):
                self.start()
        elif key == Qt.Key_H and not event.modifiers() & Qt.ShiftModifier:
            self.hint()
        elif Qt.Key_A <= key <= Qt.Key_Z:
            self.play(ascii_lowercase[key - Qt.Key_A])
        else:
            super().keyPressEvent(event)
