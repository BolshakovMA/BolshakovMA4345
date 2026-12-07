import serial
from serial.tools import list_ports


def get_ports():
    return [port.device for port in list_ports.comports()]


class Arduino:
    def __init__(self):
        self.port = None

    def open(self, name):
        try:
            self.port = serial.Serial(name, 9600, timeout=0.1)
            return True
        except (serial.SerialException, ValueError):
            self.port = None
            return False

    def is_open(self):
        return self.port is not None and self.port.is_open

    def close(self):
        if self.port is not None:
            self.port.close()
        self.port = None

    def send_limits(self, minimum, maximum):
        try:
            self.port.write(f"LIM:{minimum},{maximum}\n".encode())
        except (serial.SerialException, AttributeError, OSError):
            self.close()

    def read_voltage(self):
        voltage = None
        try:
            while self.port.in_waiting:
                value = self.parse(self.port.readline())
                if value is not None:
                    voltage = value
        except (serial.SerialException, AttributeError, OSError):
            self.close()
        return voltage

    def parse(self, line):
        try:
            text = line.decode().strip()
            value = float(text[2:].split(",")[0])
            return value if text.startswith("V:") and 100 <= value <= 300 else None
        except ValueError:
            return None
