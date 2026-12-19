from PyQt5.QtCore import Qt, QVariantAnimation, QRectF
from PyQt5.QtGui import QPainter, QPen, QColor, QPaintEvent
from PyQt5.QtWidgets import QWidget


class HangmanWidget(QWidget):
    """Draw a scalable figure with eight progressively revealed details."""

    def __init__(self) -> None:
        """Keep animation state independent of layout changes."""
        super().__init__()
        self.progress = 0.0
        self.motion = QVariantAnimation(self)
        self.motion.setDuration(350)
        self.motion.valueChanged.connect(self.frame)

    def frame(self, value: float) -> None:
        """Repaint at a fractional body part."""
        self.progress = value
        self.update()

    def reveal(self, misses: int, limit: int) -> None:
        """Map each difficulty to the full drawing."""
        target = 8.0 * misses / limit
        if self.motion.state() and self.motion.endValue() == target:
            return
        self.motion.stop()
        if not misses:
            self.frame(0.0)
        elif target != self.progress:
            self.motion.setStartValue(self.progress)
            self.motion.setEndValue(target)
            self.motion.start()

    def paintEvent(self, event: QPaintEvent) -> None:
        """Center a fixed coordinate space and fade in each segment."""
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        scale = min(self.width() / 240, self.height() / 235)
        p.translate(self.width() / 2, self.height() / 2)
        p.scale(scale, scale)
        p.translate(-120, -117)
        p.setPen(Qt.NoPen)
        p.setBrush(QColor("#332D58"))
        p.drawEllipse(21, 16, 198, 198)
        p.setBrush(Qt.NoBrush)
        p.setPen(QPen(QColor("#A78BFA"), 7, Qt.SolidLine, Qt.RoundCap))
        for line in [
            (24, 217, 207, 217),
            (55, 217, 55, 19),
            (55, 19, 151, 19),
            (55, 59, 95, 19),
            (151, 19, 151, 48),
        ]:
            p.drawLine(*line)
        p.setPen(QPen(QColor("#FFF8FF"), 5, Qt.SolidLine, Qt.RoundCap))
        p.setOpacity(min(1.0, self.progress))
        p.drawEllipse(QRectF(128, 48, 46, 46))
        for i, line in enumerate(
            [
                (151, 94, 151, 151),
                (151, 108, 122, 136),
                (151, 108, 180, 136),
                (151, 151, 124, 193),
                (151, 151, 178, 193),
                (143, 68, 143, 70),
                (159, 68, 159, 70),
            ],
            1,
        ):
            p.setOpacity(max(0.0, min(1.0, self.progress - i)))
            p.drawLine(*line)
