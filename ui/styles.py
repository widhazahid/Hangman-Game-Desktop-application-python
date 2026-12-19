"""Shared high-contrast colors and Qt widget rules."""

from pathlib import Path

GREEN = "#10B981"
RED = "#EF4444"
LIGHT = "#7DD3FC"


def theme(name: str) -> str:
    """Use slate by default, with a darker cyan alternative."""
    css = """
    QWidget { color:#F8FAFC; font:14px "Segoe UI","DejaVu Sans"; }
    QMainWindow, QDialog, QMessageBox, QScrollArea, QWidget#board,
    QStatusBar, QAbstractItemView, QLineEdit, QComboBox {
        background:#0F172A;
    }
    QFrame#card {background:#1E293B; border:1px solid #334155; border-radius:12px;}
    QLabel {background:transparent;}
    QLabel#brand {font-size:26px; font-weight:bold; letter-spacing:2px;}
    QLabel#caption {color:#94A3B8; font-size:12px; font-weight:bold; letter-spacing:1px;}
    QLabel#metric {font-size:22px; font-weight:bold;}
    QLabel#metric[combo="true"] {color:#F59E0B;}
    QLabel#tile {background:#334155; border-radius:10px; border-bottom:3px solid #0EA5E9;
        font-size:22px; font-weight:bold;}
    QPushButton, QComboBox, QLineEdit {
        border:1px solid #475569; border-radius:8px; padding:7px 11px; font-weight:bold;
    }
    QPushButton {background:#334155;}
    QPushButton:hover {background:#475569;}
    QPushButton:pressed {background:#172033;}
    QPushButton#primary, QPushButton#suggested {background:#0EA5E9; color:#071423; border-color:#38BDF8;}
    QPushButton#primary:hover, QPushButton#suggested:hover {background:#0284C7; color:white;}
    QPushButton#primary:pressed, QPushButton#suggested:pressed {background:#075985; color:white;}
    QPushButton#ai {background:#065F46; color:#ECFDF5; border-color:#10B981;}
    QPushButton#ai:hover {background:#047857;}
    QPushButton#ai:pressed {background:#064E3B;}
    QPushButton#hint {background:#F59E0B; color:#0F172A; border-color:#FBBF24;}
    QPushButton#hint:hover {background:#FBBF24;}
    QPushButton#hint:pressed {background:#D97706;}
    QPushButton[keycap="true"] {font-size:17px; padding:3px;}
    QPushButton:focus, QComboBox:focus, QLineEdit:focus {border-color:#7DD3FC;}
    QPushButton:disabled, QPushButton#ai:disabled, QPushButton#hint:disabled,
    QComboBox:disabled {background:#253349; color:#94A3B8; border-color:#334155;}
    QPushButton#hit:disabled {background:#064E3B; color:#ECFDF5; border-color:#10B981;}
    QPushButton#miss:disabled {background:#522333; color:#FECACA; border-color:#EF4444;}
    QComboBox {background:#1E293B; padding-right:28px;}
    QComboBox:hover {border-color:#38BDF8;}
    QComboBox::drop-down {width:24px; border:none;}
    QComboBox::down-arrow {width:14px; height:10px; image:url("CHEVRON_PATH");}
    QAbstractItemView {selection-background-color:#0369A1; selection-color:white; border:1px solid #475569;}
    QComboBox QAbstractItemView::item {min-height:30px; padding:3px 8px;}
    QHeaderView::section {background:#334155; padding:7px; border:none;}
    QCheckBox {spacing:6px; padding:3px;}
    QCheckBox::indicator {width:16px; height:16px; background:#1E293B;
        border:1px solid #94A3B8; border-radius:5px;}
    QCheckBox::indicator:checked {background:#10B981; border:3px solid #334155; width:12px; height:12px;}
    QCheckBox::indicator:hover, QCheckBox::indicator:focus {border-color:#38BDF8;}
    QCheckBox::indicator:pressed {background:#0284C7;}
    QCheckBox:disabled {color:#94A3B8;}
    QCheckBox::indicator:disabled {border-color:#475569; background:#1E293B;}
    QCheckBox::indicator:checked:disabled {background:#64748B;}
    QScrollBar {background:#0F172A; border:none; margin:0;}
    QScrollBar:vertical {width:12px;}
    QScrollBar:horizontal {height:12px;}
    QScrollBar::handle {background:#475569; border-radius:6px; min-height:32px; min-width:32px;}
    QScrollBar::handle:hover {background:#0EA5E9;}
    QScrollBar::add-line, QScrollBar::sub-line {width:0; height:0;}
    QScrollBar::add-page, QScrollBar::sub-page {background:transparent;}
    """
    css = css.replace(
        "CHEVRON_PATH", Path(__file__).with_name("chevron.svg").resolve().as_posix()
    )
    if name == "Ocean":
        return css.replace("#0F172A", "#071B25").replace("#1E293B", "#12303C")
    return css
