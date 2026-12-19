import logging, sys
from types import TracebackType
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QMessageBox
from ui.main_window import MainWindow
from core.storage import DATA


def report(kind: type, error: BaseException, trace: TracebackType) -> None:
    """Log unexpected exceptions and explain recovery."""
    logging.error("Unexpected error", exc_info=(kind, error, trace))
    if QApplication.instance():
        QMessageBox.critical(
            None,
            "Hangman",
            "Something went wrong. Please restart Hangman and check hangman.log or the terminal.",
        )


def main() -> int:
    """Configure scaling before creating Qt widgets."""
    try:
        logging.basicConfig(filename=DATA.parent / "hangman.log", level=logging.WARNING)
    except OSError:
        logging.basicConfig(level=logging.WARNING)
    sys.excepthook = report
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps)
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    return app.exec_()


if __name__ == "__main__":
    sys.exit(main())
