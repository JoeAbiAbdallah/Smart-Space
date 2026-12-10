
from machine import Pin
import time

ROWS = [8, 9, 10, 11]
COLS = [12, 13, 14, 15]

KEYS = [
    ["1", "2", "3", "A"],
    ["4", "5", "6", "B"],
    ["7", "8", "9", "C"],
    ["*", "0", "#", "D"]
]

row_pins = [Pin(p, Pin.OUT) for p in ROWS]
col_pins = [Pin(p, Pin.IN, Pin.PULL_DOWN) for p in COLS]

def get_key():
    for row_index, row in enumerate(row_pins):
        for r in row_pins:
            r.low()

        row.high()
        time.sleep_us(100)

        for col_index, col in enumerate(col_pins):
            if col.value():
                time.sleep_ms(30)

                if col.value():
                    key = KEYS[row_index][col_index]

                    while col.value():
                        time.sleep_ms(10)

                    return key

    return None
