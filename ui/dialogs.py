from collections import Counter
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QDialog,
    QWidget,
    QLabel,
    QComboBox,
    QLineEdit,
    QFormLayout,
    QPushButton,
    QMessageBox,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView,
)
from core.storage import save, valid_words


def label(text: str, style: str = "") -> QLabel:
    """Create a plain-text label safe for user input."""
    item = QLabel(text)
    item.setTextFormat(Qt.PlainText)
    item.setObjectName(style)
    return item


class WordsDialog(QDialog):
    """Append validated entries to existing or new categories."""

    def __init__(self, parent: QWidget, words: dict) -> None:
        """Prepare an editable category selector."""
        super().__init__(parent)
        self.words = words
        self.setWindowTitle("Manage Words")
        self.setMinimumWidth(450)
        form = QFormLayout(self)
        self.category = QComboBox()
        self.category.setEditable(True)
        self.category.addItems(words)
        self.category.lineEdit().setMaxLength(24)
        self.word = QLineEdit()
        self.word.setMaxLength(16)
        self.hint = QLineEdit()
        self.hint.setMaxLength(160)
        form.addRow("Category (select or type)", self.category)
        form.addRow("Word (A–Z)", self.word)
        form.addRow("Hint", self.hint)
        button = QPushButton("Save word")
        button.setObjectName("primary")
        button.clicked.connect(self.accept)
        form.addRow(button)

    def accept(self) -> None:
        """Apply changes in memory only after a successful save."""
        k = self.category.currentText().strip()
        k = next((x for x in self.words if x.casefold() == k.casefold()), k)
        w = self.word.text().strip().lower()
        h = self.hint.text().strip()
        bank = self.words.get(k, {})
        if w in bank or not valid_words({k: {w: h}}):
            QMessageBox.warning(
                self,
                "Check entry",
                "Enter a category, a new word using A–Z, and a hint.",
            )
            return
        if not save("words", {**self.words, k: {**bank, w: h}}):
            QMessageBox.warning(
                self, "Save failed", "Check write access to the data folder."
            )
            return
        self.words.setdefault(k, {})[w] = h
        self.added = (k, w)
        super().accept()


def stats_dialog(parent: QWidget, s: dict, words: dict) -> None:
    """Show category totals and the latest completed rounds."""
    d = QDialog(parent)
    d.setWindowTitle("Stats & History")
    d.resize(590, 480)
    box = QVBoxLayout(d)
    rows = s["history"]
    played = Counter(r["category"] for r in rows)
    wins = Counter(r["category"] for r in rows if r["result"] == "Won")
    box.addWidget(
        label(
            f"{len(rows)} games    •    {sum(wins.values())/max(1,len(rows)):.0%} wins",
            "metric",
        )
    )
    box.addWidget(
        label(
            f"Best round score   {s['best']}       Best streak   {s['record']}       Current   {s['streak']}"
        )
    )
    for headers, items in [
        (
            ["Category", "Played", "Wins", "Win rate"],
            [
                (k, played[k], wins[k], f"{wins[k]/max(1,played[k]):.0%}")
                for k in dict.fromkeys([*words, *played])
            ],
        ),
        (
            ["Recent first", "Result", "Points", "Seconds"],
            [
                (r["category"], r["result"], r["points"], r["seconds"])
                for r in reversed(rows)
            ],
        ),
    ]:
        table = QTableWidget(len(items), 4)
        table.setHorizontalHeaderLabels(headers)
        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        for i, row in enumerate(items):
            for j, value in enumerate(row):
                table.setItem(i, j, QTableWidgetItem(str(value)))
        box.addWidget(table)
    d.exec_()
    d.deleteLater()
