
from machine import Pin
import time

from sensors import read_all
from scoring import calculate_score, get_status
from recommendations import generate_recommendations
from display import LCD
from keypad import get_key

# Initialize LCD
lcd = LCD(0x27)

# LEDs
green = Pin(18, Pin.OUT)
yellow = Pin(19, Pin.OUT)
red = Pin(20, Pin.OUT)

# Switches (active LOW)
power_switch = Pin(21, Pin.IN, Pin.PULL_UP)
reset_switch = Pin(22, Pin.IN, Pin.PULL_UP)

mode = "STUDY"

def update_leds(score):
    green.off()
    yellow.off()
    red.off()

    if score >= 85:
        green.on()
    elif score >= 50:
        yellow.on()
    else:
        red.on()

def analyze_room():
    lcd.show("Scanning room...", "Please wait")
    time.sleep(2)

    data = read_all()

    score = calculate_score(
        data["light"],
        data["air"]
    )

    status = get_status(score)

    update_leds(score)

    lcd.show(
        mode + " SCORE:",
        str(score) + "/100 " + status
    )

    print("ROOM ANALYSIS")
    print("----------------")
    print("Mode:", mode)
    print("Light:", data["light"], "%")
    print("MQ-135 raw:", data["air"])
    print("Distance:", data["distance"], "cm")
    print("Score:", score)
    print("Status:", status)

    suggestions = generate_recommendations(
        data["light"],
        data["air"]
    )

    print("RECOMMENDATIONS:")

    for suggestion in suggestions:
        print("-", suggestion)

    print("----------------")

lcd.show("SmartSpace AI", "System Ready")

while True:

    if not power_switch.value():
        lcd.show("System Paused", "Switch ON")
        green.off()
        yellow.off()
        red.off()
        time.sleep_ms(300)
        continue

    if not reset_switch.value():
        mode = "STUDY"
        update_leds(0)
        lcd.show("System Reset", "Study Mode")
        time.sleep_ms(500)
        continue

    key = get_key()

    if key == "1":
        mode = "STUDY"
        lcd.show("Mode Selected", "Study Mode")

    elif key == "2":
        mode = "WORK"
        lcd.show("Mode Selected", "Work Mode")

    elif key == "3":
        analyze_room()

    elif key == "4":
        mode = "STUDY"
        update_leds(0)
        lcd.show("SmartSpace AI", "System Ready")

    time.sleep_ms(100)
