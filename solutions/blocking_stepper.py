from machine import Pin, ADC
import time
ADC_MIN = 0
ADC_MAX = 4095
ADC_CENTER = 2048

MIN_DELAY = 0.0005   # fastest motor speed
MAX_EXTRA_DELAY = 0.01  # slowest additional delay

pot = ADC(Pin(34))
pot.atten(ADC.ATTN_11DB)

dir_pin = Pin(4, Pin.OUT)
step_pin = Pin(16, Pin.OUT)

while True:
    value = pot.read()
    print(value)
    # direction split
    if value < 2000:
        dir_pin.value(0)   # left
    else:
        dir_pin.value(1)   # right

    # speed control
    normalized = min(1.0, abs(value - ADC_CENTER) / ADC_CENTER)

    delay = MIN_DELAY + normalized * MAX_EXTRA_DELAY

    step_pin.value(1)
    time.sleep(delay) #< no input can be read when asleep
    step_pin.value(0)
    time.sleep(delay) #< no input can be read when asleep