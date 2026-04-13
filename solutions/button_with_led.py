from machine import Pin
import time

led = Pin(2, Pin.OUT)
button = Pin(4, Pin.IN, Pin.PULL_UP)

state = False

while True:
    if button.value() == 0:
        print()
        state = not state
        led.value(state)
        time.sleep(2)