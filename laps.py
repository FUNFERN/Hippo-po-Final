import csv



from PyQt5.QtCore import Qt, QTime
from PyQt5.QtGui import QColor
from PyQt5.QtWidgets import (QFileDialog, QHBoxLayout, QLabel, QListWidget,
                             QMessageBox, QPushButton, QVBoxLayout, QWidget)

from timer_core import format_time


def ms_to_text(ms):
    return format_time(QTime(0, 0, 0).addMSecs(ms))


class LapPanel(QWidget):
    def __init__(self):
        super().__init__()
        self.laps = []

        export_button = QPushButton("Export CSV")
        export_button.setObjectName("smallButton")
        export_button.setFocusPolicy(Qt.NoFocus)
        export_button.clicked.connect(self.export_csv)

        header = QHBoxLayout()
        header.addWidget(QLabel("Laps  (green = fastest, red = slowest)"))
        header.addStretch()
        header.addWidget(export_button)

        self.list = QListWidget()
        self.list.setFocusPolicy(Qt.NoFocus)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addLayout(header)
        layout.addWidget(self.list)
    def add_lap(self, total_ms):
            previous = self.laps[-1][1] if self.laps else 0
            split = total_ms - previous
            self.laps.append((split, total_ms))
            text = "Lap {:>2}    +{}    Total {}".format(
                len(self.laps), ms_to_text(split), ms_to_text(total_ms))
            self.list.insertItem(0, text)
            self.highlight()

    def highlight(self):
        if len(self.laps) < 2:
            return
        splits = [split for split,  _ in self.laps]
        fastest, slowest = min(splits), max(splits)
        for row in range(self.list.count()):
            split = splits[len(splits) - 1 - row]
            color = "#1f2a37"
            if split == fastest:
                color = "#15803d"
            elif split == slowest:
                color = "#dc2626"
            self.list.item(row).setForeground(QColor(color))

    def clear(self):
        self.laps = []
        self.list.clear()

    def export_csv(self):
        if not self.laps:
            QMessageBox.information(self, "Export", "No laps to export yet.")
            return
        path, _  = QFileDialog.getSaveFileName(
        self, "Save laps", "laps.csv", "CSV (*.csv)")
        if not path:
            return
        try:
            with open(path, "w", newline="", encoding="utf-8-sig") as file:
                writer = csv.writer(file)
                writer.writerow(["Lap", "Split", "Total"])
                for number, (split, total) in enumerate(self.laps, start=1):
                    writer.writerow(
                        [number, ms_to_text(split), ms_to_text(total)])
        except OSError as error:
            QMessageBox.warning(self, "Export failed", str(error))
