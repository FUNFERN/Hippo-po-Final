# shortcuts.py  -- ผู้รับผิดชอบ: คนที่ 2
# คีย์ลัดด้วย QShortcut
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QKeySequence
from PyQt5.QtWidgets import QShortcut


def setup_shortcuts(window):
    bindings = {
        Qt.Key_Space: window.toggle,  # สลับ Start / Stop
        Qt.Key_L: window.lap,
        Qt.Key_R: window.reset,
    }
    for key, action in bindings.items():
        shortcut = QShortcut(QKeySequence(key), window)
        shortcut.setAutoRepeat(False)  # กดค้างไม่ให้ทำงานรัว ๆ
        shortcut.activated.connect(action)