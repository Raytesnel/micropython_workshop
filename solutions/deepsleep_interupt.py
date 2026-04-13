from machine import Pin, deepsleep, reset_cause, DEEPSLEEP_RESET
import esp32
import time

led = Pin(2, Pin.OUT)
button = Pin(4, Pin.IN, Pin.IN)

if reset_cause() == DEEPSLEEP_RESET:
    print("Woke from deep sleep")
    led.value(1)
    time.sleep(1)
    led.value(0)
else:
    print("Normal boot")

while button.value() == 0:
    print("Release button before sleep")
    time.sleep(0.1)

esp32.wake_on_ext0(pin=button, level=esp32.WAKEUP_ANY_HIGH)

print("Going to sleep...")
time.sleep(1)

deepsleep()