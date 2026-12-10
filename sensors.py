
from machine import Pin, ADC, time_pulse_us
import time

# Sensor connections
ldr = ADC(Pin(26))
mq135 = ADC(Pin(27))

trig = Pin(16, Pin.OUT)
echo = Pin(17, Pin.IN)

def read_light():
    raw = ldr.read_u16()

    # Convert raw ADC reading into percentage.
    return round(raw * 100 / 65535)

def read_air():
    raw = mq135.read_u16()

    # Relative sensor reading, NOT certified AQI.
    return raw

def read_distance():
    trig.low()
    time.sleep_us(2)
    trig.high()
    time.sleep_us(10)
    trig.low()

    try:
        duration = time_pulse_us(echo, 1, 30000)
        distance = (duration * 0.0343) / 2
        return round(distance, 1)
    except OSError:
        return -1

def read_all():
    return {
        "light": read_light(),
        "air": read_air(),
        "distance": read_distance()
    }
