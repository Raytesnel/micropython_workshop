from machine import Pin
import time

led = Pin(2, Pin.OUT)

while True:
    print("turning led on")
    led.value(True)
    time.sleep(0.3)
    print("turning led off")
    led.value(False)
    time.sleep(0.3)