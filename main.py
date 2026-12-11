# main.py  -- ผู้รับผิดชอบ: คนที่ 1
import sys
from time import monotonic

from PyQt5.QtCore import Qt, QTimer, QTime
from PyQt5.QtWidgets import (QApplication, QHBoxLayout, QLabel, QPushButton,
                             QVBoxLayout, QWidget)


# ===== ของชั่วคราว: laps =====
class LapPanel(QWidget):
    def add_lap(self, ms): pass
    def clear(self): pass


# ===== ของชั่วคราว: shortcuts =====
def setup_shortcuts(window): pass


# ===== ของชั่วคราว: storage =====
def load_best(): return 0
def save_best(ms): pass


# ===== ของชั่วคราว: style =====
STYLE = ""


# ===== ของชั่วคราว: timer_core =====
def format_time(time):
    return time.toString("hh:mm:ss.zzz")[:-1]


class ElapsedCounter:
    saved = 0
    began = None

    def start(self):
        self.began = monotonic()

    def stop(self):
        self.saved = self.total_ms()
        self.began = None

    def reset(self):
        self.saved = 0
        self.began = None

    def total_ms(self):
        if self.began is None:
            return self.saved
        return self.saved + int((monotonic() - self.began) * 1000)


# ===== ของชั่วคราว: weather =====
class WeatherBar(QWidget):
    pass


# ===== โปรแกรมหลัก =====
class Stopwatch(QWidget):
    def __init__(self):
        super().__init__()
        self.counter = ElapsedCounter()
        self.time = QTime(0, 0, 0)
        self.best_ms = load_best()

        self.timer = QTimer(self)
        self.timer.setTimerType(Qt.PreciseTimer)
        self.timer.timeout.connect(self.update_display)

        self.init_ui()
        setup_shortcuts(self)

    def init_ui(self):
        self.setWindowTitle("Stopwatch")
        self.setStyleSheet(STYLE)
        self.resize(640, 640)

        self.time_label = QLabel(format_time(self.time))
        self.time_label.setObjectName("timeLabel")
        self.time_label.setAlignment(Qt.AlignCenter)

        self.best_label = QLabel()
        self.best_label.setObjectName("bestLabel")
        self.best_label.setAlignment(Qt.AlignCenter)
        self.show_best()

        self.start_button = self.make_button("Start", "startButton", self.start)
        self.stop_button = self.make_button("Stop", "stopButton", self.stop)
        self.lap_button = self.make_button("Lap", "lapButton", self.lap)
        self.reset_button = self.make_button("Reset", "resetButton", self.reset)

        buttons = QHBoxLayout()
        for button in (self.start_button, self.stop_button,
                       self.lap_button, self.reset_button):
            buttons.addWidget(button)

        hint = QLabel("Space: Start/Stop    L: Lap    R: Reset")
        hint.setObjectName("hintLabel")
        hint.setAlignment(Qt.AlignCenter)

        self.lap_panel = LapPanel()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 18, 18, 18)
        layout.setSpacing(12)
        layout.addWidget(self.time_label)
        layout.addWidget(self.best_label)
        layout.addLayout(buttons)
        layout.addWidget(hint)
        layout.addWidget(self.lap_panel, stretch=1)
        layout.addWidget(WeatherBar())

        self.update_buttons()

    def make_button(self, text, name, slot):
        button = QPushButton(text)
        button.setObjectName(name)
        button.setCursor(Qt.PointingHandCursor)
        button.setFocusPolicy(Qt.NoFocus)
        button.clicked.connect(slot)
        return button

    def start(self):
        if not self.timer.isActive():
            self.counter.start()
            self.timer.start(10)
            self.update_buttons()

    def stop(self):
        if self.timer.isActive():
            self.timer.stop()
            self.counter.stop()
            self.update_display()
            self.check_best()
            self.update_buttons()

    def toggle(self):
        if self.timer.isActive():
            self.stop()
        else:
            self.start()

    def lap(self):
        if self.timer.isActive():
            self.lap_panel.add_lap(self.counter.total_ms())

    def reset(self):
        self.check_best()
        self.timer.stop()
        self.counter.reset()
        self.lap_panel.clear()
        self.update_display()
        self.update_buttons()

    def update_display(self):
        self.time = QTime(0, 0, 0).addMSecs(self.counter.total_ms())
        self.time_label.setText(format_time(self.time))

    def check_best(self):
        total = self.counter.total_ms()
        if total > self.best_ms:
            self.best_ms = total
            save_best(total)
            self.show_best()

    def show_best(self):
        best = QTime(0, 0, 0).addMSecs(self.best_ms)
        self.best_label.setText("Longest Time: " + format_time(best))

    def update_buttons(self):
        running = self.timer.isActive()
        self.start_button.setEnabled(not running)
        self.stop_button.setEnabled(running)
        self.lap_button.setEnabled(running)

    def closeEvent(self, event):
        self.check_best()
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Stopwatch()
    window.show()
    sys.exit(app.exec_())