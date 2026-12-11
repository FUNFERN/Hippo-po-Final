# ตั้งเป้าหมายเวลา (เช่น 5 นาที) พอครบจะส่งสัญญาณ reached ให้หน้าต่างหลักหยุดนาฬิกา
from PyQt5.QtCore import Qt, QTime, pyqtSignal
from PyQt5.QtWidgets import (QAbstractSpinBox, QCheckBox, QHBoxLayout, QLabel, QPushButton, QSpinBox,QVBoxLayout, QWidget)

from timer_core import format_time

#DONE_STYLE = "color: #e5534b; font-size: 24px; font-weight: bold;"


class GoalBar(QWidget):
    reached = pyqtSignal()  # ส่งออกครั้งเดียวตอนเวลาครบเป้าหมาย

    def __init__(self):
        super().__init__()
        self.goal_ms = 0          # 0 = ไม่ตั้งเป้าหมาย
        self.is_reached = False

        self.check = QCheckBox("Goal")
        self.minutes = QSpinBox()
        self.minutes.setRange(0, 999)
        self.minutes.setValue(0)
        self.minutes.setSuffix(" min")
        self.seconds = QSpinBox()
        self.seconds.setRange(0, 59)
        self.seconds.setSuffix(" sec")

        # กันช่องพวกนี้แย่งคีย์ลัด Space / L / R
        # ให้คลิกพิมพ์ได้ + มีปุ่มลูกศรขึ้น-ลง + พิมพ์เสร็จคืนคีย์ลัดให้นาฬิกา
        self.check.setFocusPolicy(Qt.NoFocus)
        for spin in (self.minutes, self.seconds):
            spin.setFocusPolicy(Qt.ClickFocus)
            spin.setButtonSymbols(QAbstractSpinBox.UpDownArrows)
            spin.setAlignment(Qt.AlignCenter)
            spin.editingFinished.connect(spin.clearFocus)
        self.step_buttons = []
        self.check.toggled.connect(self.read_goal)
        self.minutes.valueChanged.connect(self.read_goal)
        self.seconds.valueChanged.connect(self.read_goal)

        row = QHBoxLayout()
        row.addStretch()
        row.addWidget(self.check)
        row.addWidget(self.minutes)
        row.addWidget(self.seconds)
        row.addStretch()

        self.label = QLabel("")
        self.label.setObjectName("goalLabel")
        self.label.setAlignment(Qt.AlignCenter)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addLayout(row)
        layout.addWidget(self.label)
        
    def make_stepper(self, spin):
        """ครอบช่องตัวเลขด้วยปุ่ม  -  และ  +  (กดค้างได้)"""
        box = QHBoxLayout()
        box.setSpacing(4)
        box.addWidget(self.step_button("-", lambda: spin.stepBy(-1)))
        box.addWidget(spin)
        box.addWidget(self.step_button("+", lambda: spin.stepBy(1)))
        return box

    def step_button(self, text, action):
        button = QPushButton(text)
        button.setObjectName("stepButton")
        button.setFocusPolicy(Qt.NoFocus)
        button.setAutoRepeat(True)
        button.clicked.connect(action)
        self.step_buttons.append(button)
        return button

    def read_goal(self):
        """อ่านค่าที่ตั้งไว้ในช่องมาเป็นมิลลิวินาที"""
        if self.check.isChecked():
            self.goal_ms = (self.minutes.value() * 60 + self.seconds.value()) * 1000
        else:
            self.goal_ms = 0
        self.is_reached = False
        self.update_time(0)

    def update_time(self, total_ms):
        """เรียกทุกครั้งที่หน้าจอเวลาอัปเดต"""
        if self.goal_ms <= 0:
            self.label.setText("")
            return
        if self.is_reached:
            self.show_done()
            return
        self.label.setStyleSheet("")
        if total_ms >= self.goal_ms:
            self.is_reached = True
            self.show_done()
            self.reached.emit()
            return
        remaining = QTime(0, 0, 0).addMSecs(self.goal_ms - total_ms)
        self.label.setText("Remaining " + format_time(remaining))

    def show_done(self):
        self.set_state("done")
        self.label.setText("Time's up!")
        
    def set_state(self, state):
        """สลับสีป้ายตามสถานะ (สีกำหนดไว้ใน style.py)"""
        self.label.setProperty("state", state)
        self.label.style().unpolish(self.label)
        self.label.style().polish(self.label)

    def reset(self):
        self.is_reached = False
        self.update_time(0)

    def set_running(self, running):
        """ล็อกช่องตั้งเวลาตอนนาฬิกากำลังเดิน"""
        for widget in (self.check, self.minutes, self.seconds):
            widget.setEnabled(not running)