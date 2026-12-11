from PyQt5.QtCore import QElapsedTimer


def format_time(time):
    hundredths = time.msec() // 10
    return "{:02}:{:02}:{:02}.{:02}".format(
        time.hour(), time.minute(), time.second(), hundredths)


class ElapsedCounter:
    def init(self):
        self.clock = QElapsedTimer()
        self.saved_ms = 0
        self.running = False

    def start(self):
        if not self.running:
            self.clock.start()
            self.running = True

    def stop(self):
        if self.running:
            self.saved_ms += self.clock.elapsed()
            self.running = False

    def reset(self):
        self.saved_ms = 0
        self.running = False

    def total_ms(self):
        if self.running:
            return self.saved_ms + self.clock.elapsed()
        return self.saved_ms
