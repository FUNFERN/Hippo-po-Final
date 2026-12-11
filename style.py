STYLE = """
QWidget {
    background-color: #f4f8fc;
    color: #1f2a37;
    font-family: "Segoe UI", Arial;
    font-size: 15px;
}
QLabel#timeLabel {
    background-color: #bfe7ff;
    border-radius: 22px;
    font-family: "DS-Digital";
    font-size: 84px;
    font-weight: bold;
    padding: 26px 12px;
    color: #0b1f33;
}
QLabel#bestLabel { font-size: 17px; font-weight: bold; color: #1d6fa5; }
QLabel#hintLabel { font-size: 12px; color: #7b8a99; }

QPushButton {
    border: none;
    border-radius: 12px;
    padding: 12px 10px;
    font-size: 20px;
    font-weight: bold;
    color: white;
}
QPushButton#startButton { background-color: #22a06b; }
QPushButton#startButton:hover { background-color: #1b8658; }
QPushButton#stopButton { background-color: #e5534b; }
QPushButton#stopButton:hover { background-color: #c9423b; }
QPushButton#lapButton { background-color: #3b82f6; }
QPushButton#lapButton:hover { background-color: #2b6cd4; }
QPushButton#resetButton { background-color: #64748b; }
QPushButton#resetButton:hover { background-color: #4f5d70; }
QPushButton#smallButton {
    background-color: #1d6fa5;
    font-size: 13px;
    padding: 7px 14px;
    border-radius: 8px;
}
QPushButton:disabled,
QPushButton#startButton:disabled,
QPushButton#stopButton:disabled,
QPushButton#lapButton:disabled { background-color: #cbd5e1; color: #f8fafc; }

QListWidget {
    background-color: white;
    border: 1px solid #d7e3ee;
    border-radius: 12px;
    padding: 6px;
    font-family: Consolas, "Courier New";
    font-size: 15px;
}
QCheckBox { font-size: 15px; font-weight: bold; color: #1d6fa5; spacing: 8px; }
QCheckBox::indicator {
    width: 18px; height: 18px;
    border: 2px solid #9db8cf; border-radius: 5px; background-color: white;
}
QCheckBox::indicator:checked { background-color: #1d6fa5; border-color: #1d6fa5; }
QCheckBox:disabled { color: #9aa9b8; }

QSpinBox {
    background-color: white;
    border: 1px solid #d7e3ee;
    border-radius: 8px;
    padding: 5px 8px;
    min-width: 70px;
    font-size: 15px;
}
QSpinBox:disabled { background-color: #eef3f8; color: #9aa9b8; }
QPushButton#stepButton {
    background-color: #e6f3fc;
    color: #1d6fa5;
    font-size: 18px;
    padding: 0;
    border-radius: 8px;
    min-width: 30px; max-width: 30px;
    min-height: 30px; max-height: 30px;
}
QPushButton#stepButton:hover { background-color: #cfe8f9; }
QPushButton#stepButton:disabled { background-color: #eef3f8; color: #b6c2cf; }

QLabel#goalLabel {
    font-size: 18px;
    font-weight: bold;
    color: #1d6fa5;
    background-color: #e6f3fc;
    border-radius: 12px;
    padding: 6px 18px;
}
QLabel#goalLabel[state="done"] {
    color: #c9423b;
    background-color: #fde8e7;
    font-size: 22px;
}
QComboBox {
    background-color: white;
    border: 1px solid #d7e3ee;
    border-radius: 8px;
    padding: 6px 10px;
}
"""