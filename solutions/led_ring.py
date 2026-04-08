from machine import Pin
import neopixel
import time

NUM_LEDS = 50
ring = neopixel.NeoPixel(Pin(5), NUM_LEDS)

pos = 0

while True:
    ring.fill((0, 0, 0))
    ring[pos] = (0, 255, 0) # green
    ring.write()
    pos = (pos + 1) % NUM_LEDS
    time.sleep(0.005)