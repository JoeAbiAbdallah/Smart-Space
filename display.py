
from machine import Pin, I2C
import time

class LCD:
    def __init__(self, address=0x27):
        self.i2c = I2C(
            0,
            sda=Pin(0),
            scl=Pin(1),
            freq=100000
        )

        self.address = address
        self.backlight = 0x08

        time.sleep_ms(50)
        self.write4(0x30)
        time.sleep_ms(5)
        self.write4(0x30)
        time.sleep_ms(1)
        self.write4(0x30)
        self.write4(0x20)

        self.command(0x28)
        self.command(0x0C)
        self.command(0x06)
        self.command(0x01)
        time.sleep_ms(5)

    def expander(self, data):
        self.i2c.writeto(
            self.address,
            bytes([data | self.backlight])
        )

    def pulse(self, data):
        self.expander(data | 0x04)
        time.sleep_us(500)
        self.expander(data & ~0x04)
        time.sleep_us(500)

    def write4(self, value):
        self.expander(value)
        self.pulse(value)

    def send(self, value, mode):
        high = value & 0xF0
        low = (value << 4) & 0xF0

        self.write4(high | mode)
        self.write4(low | mode)

    def command(self, value):
        self.send(value, 0)

    def character(self, value):
        self.send(value, 1)

    def clear(self):
        self.command(0x01)
        time.sleep_ms(2)

    def move_to(self, row, column):
        positions = [0x80, 0xC0]
        self.command(positions[row] + column)

    def putstr(self, text):
        for char in text[:16]:
            self.character(ord(char))

    def show(self, line1, line2):
        self.clear()
        self.move_to(0, 0)
        self.putstr(line1)
        self.move_to(1, 0)
        self.putstr(line2)
