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

last_step_time = 0
step_state = 0

while True:
    value = pot.read()
    print(value)
    # direction
    if value < 2000:
        dir_pin.value(0)
    else:
        dir_pin.value(1)

    # speed mapping
    normalized = min(1.0, abs(value - ADC_CENTER) / ADC_CENTER)

    delay = MIN_DELAY + normalized * MAX_EXTRA_DELAY

    now = time.ticks_us()

    if time.ticks_diff(now, last_step_time) > int(delay * 1_000_000):
        step_pin.value(1)
        time.sleep_us(2)   # tiny pulse (important for A4988)
        step_pin.value(0)

        last_step_time = now


# or really no time sleeps 

# from machine import Pin, ADC, Timer
# import time 
# pot = ADC(Pin(34))
# pot.atten(ADC.ATTN_11DB)

# dir_pin = Pin(4, Pin.OUT)
# step_pin = Pin(16, Pin.OUT)

# direction = 0
# speed_us = 2000

# last_step_time = 0

# def read_pot(timer):
#     global direction, speed_us

#     value = pot.read()

#     direction = 1 if value > 2048 else 0
#     dir_pin.value(direction)

#     normalized = min(1.0, abs(value - 2048) / 2048)
#     speed_us = int(500 + normalized * 5000)


# def step_tick(timer):
#     global last_step_time, speed_us

#     now = time.ticks_us()

#     # skip if not enough time passed
#     if time.ticks_diff(now, last_step_time) < speed_us:
#         return

#     last_step_time = now

#     step_pin.value(1)
#     step_pin.value(0)


# Timer(0).init(period=50, mode=Timer.PERIODIC, callback=read_pot)
# Timer(1).init(period=1, mode=Timer.PERIODIC, callback=step_tick)