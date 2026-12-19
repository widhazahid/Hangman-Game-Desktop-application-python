GREEN = "#34D399"
RED = "#F87171"
LIGHT = "#C4B5FD"


def theme(name: str) -> str:
    """Return the shared palette and control states."""
    css = """
 QWidget {color:#FFFFFF;font:14px "Segoe UI","DejaVu Sans"; }
 QMainWindow,QDialog,QMessageBox {background:#17152A}
 QFrame#card {background:#272344;border:1px solid #413966;border-radius:18px}
 QLabel {background:transparent}
 QLabel#brand {font-size:30px;font-weight:bold;letter-spacing:2px}
 QLabel#caption {color:#C4B5FD;font-weight:bold;font-size:12px;letter-spacing:1px}
 QLabel#metric {font-size:22px;font-weight:bold}
 QLabel#tile {background:#393360;border-radius:9px;border-bottom:3px solid #9672FF;font-size:21px;font-weight:bold}
 QPushButton,QComboBox,QLineEdit {background:#393360;border:1px solid #51487A;border-radius:9px;padding:8px 11px;font-weight:bold}
 QComboBox,QLineEdit,QTableWidget,QAbstractItemView,QHeaderView::section {background:#201D38;color:white;selection-background-color:#7C3AED}
 QHeaderView::section {padding:7px;border:none}
 QPushButton#primary {background:#7C3AED;border-color:#9662FA}
 QPushButton#ai {color:#34D399;border-color:#34D399}
 QPushButton#key {padding:4px;font-size:17px}
 QPushButton#suggested {background:#34D399;color:#17152A;border:2px solid white;font-size:17px;padding:3px}
 QPushButton:hover,QPushButton#primary:hover,QPushButton#key:hover,QPushButton#ai:hover {background:#63519F;border-color:#C4B5FD}
 QPushButton:pressed,QPushButton#key:pressed,QPushButton#primary:pressed {background:#482699}
 QPushButton:disabled,QCheckBox:disabled {color:#958BB7;background:transparent}
 QPushButton#hit:disabled,QPushButton#miss:disabled {background:#194746;color:#34D399;border-color:#34D399;padding:4px;font-weight:bold}
 QPushButton#miss:disabled {background:#482D44;color:#F87171;border-color:#86455B}
 QCheckBox {spacing:6px}
 QCheckBox::indicator {width:15px;height:15px;background:#17152A;border:1px solid #8177A6;border-radius:5px}
 QCheckBox::indicator:checked {background:#34D399;border:3px solid #393360;width:11px;height:11px}
 """
    return (
        css
        if name == "Plum"
        else css.replace("#17152A", "#091525")
        .replace("#272344", "#142741")
        .replace("#393360", "#233C59")
    )
