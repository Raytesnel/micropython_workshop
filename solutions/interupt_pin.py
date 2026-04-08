"""
small interupt with no debounce. 
normally interupts will update flags that are used in the mainloop where you can handle debounce.
"""

from machine import Pin
import time 

led = Pin(2, Pin.OUT)
button = Pin(4, Pin.IN, Pin.PULL_UP)

def toggle(pin):
    print("interupt normal script!")
    led.value(not led.value())

button.irq(trigger=Pin.IRQ_FALLING, handler=toggle)

while True:
    print("Wololo")
    time.sleep(5)


# if flag is used but this is only nice if you have time to waiton the for loop:


# import time

# led = Pin(2, Pin.OUT)
# button = Pin(4, Pin.IN, Pin.PULL_UP)

# pressed = False

# def irq_handler(pin):
#     global pressed
#     pressed = True

# button.irq(trigger=Pin.IRQ_FALLING, handler=irq_handler)

# while True:
#     if pressed:
#         print("interrupt handled in main loop")
#         led.value(not led.value())
#         pressed = False

#     print("Wololo")
#     time.sleep(5)