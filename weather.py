import json
from urllib.parse import urlencode
from urllib.request import urlopen

from PyQt5.QtCore import Qt, QThread, pyqtSignal
from PyQt5.QtWidgets import (QComboBox, QHBoxLayout, QLabel, QPushButton,
                             QWidget)

CITIES = {
    "Bangkok": (13.7563, 100.5018),
    "Chiang Mai": (18.7883, 98.9853),
    "Khon Kaen": (16.4322, 102.8236),
    "Phuket": (7.8804, 98.3923),
    "Hat Yai": (7.0084, 100.4747),
}


def describe(code):
    """แปลงรหัสสภาพอากาศ (WMO) เป็นข้อความ"""
    if code == 0:
        return "Clear"
    if code <= 3:
        return "Cloudy"
    if code in (45, 48):
        return "Fog"
    if code >= 95:
        return "Thunderstorm"
    if 71 <= code <= 77 or code in (85, 86):
        return "Snow"
    return "Rain"


class WeatherWorker(QThread):
    """ดึงข้อมูลในอีกเธรด หน้าจอและนาฬิกาจึงไม่ค้าง"""
    done = pyqtSignal(str)

    def __init__(self, city, parent=None):
        super().__init__(parent)
        self.city = city

    def run(self):
        latitude, longitude = CITIES[self.city]
        query = urlencode({
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,weather_code",
        })
        try:
            url = "https://api.open-meteo.com/v1/forecast?" + query
            with urlopen(url, timeout=8) as response:
                now = json.load(response)["current"]
            self.done.emit("{}  {}°C  Humidity {}%".format(
                describe(now["weather_code"]),
                now["temperature_2m"],
                now["relative_humidity_2m"]))
        except (OSError, ValueError, KeyError):
            self.done.emit("Cannot load weather (check internet)")


class WeatherBar(QWidget):
    def __init__(self):
        super().__init__()
        self.worker = None

        self.city_box = QComboBox()
        self.city_box.addItems(list(CITIES))
        self.city_box.setFocusPolicy(Qt.NoFocus)

        self.button = QPushButton("Check Weather")
        self.button.setObjectName("smallButton")
        self.button.setFocusPolicy(Qt.NoFocus)
        self.button.clicked.connect(self.check)

        self.result = QLabel("")

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.city_box)
        layout.addWidget(self.button)
        layout.addWidget(self.result, stretch=1)

    def check(self):
        self.button.setEnabled(False)
        self.result.setText("Loading...")
        self.worker = WeatherWorker(self.city_box.currentText(), self)
        self.worker.done.connect(self.show_result)
        self.worker.start()

    def show_result(self, text):
        self.result.setText(text)
        self.button.setEnabled(True)
