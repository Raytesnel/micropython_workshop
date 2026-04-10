from machine import Pin, PWM, ADC
import time

led = PWM(Pin(2), freq=1000)
pot = ADC(Pin(34))
pot.atten(ADC.ATTN_11DB)

while True:
    value = pot.read()
    duty = int(value / 4)
    led.duty(duty)
    print("ADC:", value, "PWM:", duty)
    time.sleep(0.05)