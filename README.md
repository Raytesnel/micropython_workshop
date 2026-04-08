# MicroPython

A workshop about MicroPython with the use of ESP32 boards.

Since not everyone has access to a physical ESP32, we start with simulation to lower the barrier and focus on software first. Later, everything can be transferred to real hardware.
for the simulation we use[wokwi](https://wokwi.com/esp32).

# Setup
You can go directly to [wokwi-esp32](https://wokwi.com/projects/new/micropython-esp32).
there we have our `main.py` and `diagram.json` 
`main.py` will be run if saved, `diagram.json` is our hardware connections


# Hello World
Let’s start with a simple exercise to get the simulation working.
(1) get access to the REPL on the device, and (2) let a LED blink.
before we start, update the `diagram.json` with the `led.json` content from this repo and restart the simulation.

### MicroPython REPL
One of the nicest features in micropython is the Python REPL on the microcontroller.
in wokwi the REPL appears in the serial monitor as `>>>`.

Try this in the REPL:
```python
from machine import Pin

led_pin = Pin(2, Pin.OUT)

led_pin.value(1)  # LED on
led_pin.value(0)  # LED off
```
you should see blinking the led on the device if everything works.

### Most used key combinations

- CTRL-C → Stop current program
- CTRL-D → Restart (boot.py + main.py)
- CTRL-A → Raw REPL (used for uploading files)


# Basics of micropython
The REPL is nice for debugging, but for writing a program we need to use the `boot.py` and `main.py`. 
boot.py is not always used, and some setup code like connecting to wifi/mqtt is writen there. after the `boot.py` is finished, 
micropython is calling automaticly `main.py` if `main.py` is finished the `REPL` is opened again. (ctrl-D for restarting the loop again).
next assignments should be written in the `main.py` and by restarting the simulator you would see the results.
normally we will upload the `main.py` to the device and needed files and use the repl to watch or debug. but due to simulation we need to run the simulation and then upload the file to simulation 
in Wokwi this is done when refreshing the simulation, after `main.py` is done it returns to the REPL

### Assigment_1 (output)
Use the snippet from the led blinking and update this to let te blink in a looping effect:
Start slow (1 s between blinks), then speed it up (0.05 s), like a “charging effect”

### Assigment_2 (PWM)
Pulse Width Modulation this is simulated a variable voltage by turning on and off fast enough. 
This is mostly used in leds and motors.
Update `Assigment_1` and make your LED “breathe” like a tiny robot heart. 

### Assigment_3 (Input)
Pin.PULL_UP / PULL_DOWN more info for that
update the `diagram.json` with the `button.json` to get a button inside the simulation 
Update previous snippet but instead of starting immediately the blinking, we wait on the button press.
When button is pressed the light should start blinking.
Blinking stops or restarts when button is pressed again.

### Assignment_4 (ADC)
Analog-to-Digital Converter is used in alot of sensors. most sensors will give as signal a range between 0-3.3 volts.
update the `diagram.json` with the `potential_meter.json` to get a potentiometer inside the simulation
update the script to map the potentiometer input with the intensity of the led (PWM)

### Assigment_6 (sleep cycles)
deepsleep is one of the reasons you could choose for a microcontroller. This deepsleep is like turning everything everything off except the rtc (for counting).
by this we can put the device (off) to save battery and turn it on in the morning to update some sensors.
Simulate a “night mode”: the device sleeps and wakes up periodically, Turning off for 10 sec and then when waking up print `"hello world"` and go back to sleep again.

### Assigment_5 (Interrupts)
update the `diagram.json` with the `button.json` to get a button inside the simulation
let device sleep like above but now without wake-up time, wake up when button pressed.

### Assigment_6 (Timers)
update the `diagram.json` with the `stepper_motor.json` to get a dc motor inside the simulation
Most sensors etc needing some delays or waits before you get response, you give them a signal to do (like turning a motor) and want to wait 5 sec.
the normal python `sleep(5)` will take the whole micropython hostage. try to keep the loop non blocking(ish)

### Assigment_7 (modules)
Even though Wokwi runs `main.py`, you can structure like this:
`main.py`
`led.py`
like normal you can import it as
```python
# main.py
from led import blink

blink()
```
let's structure the stepper motor of asssignment 6 in its own module.

# Communication

### WiFi
...
### MQTT
to listen or send messages to the simulated device
got to [hivemq](https://www.hivemq.com/demos/websocket-client/) and send a message to the topic (
### Communication Protocols)
#### UART -> Serial pipe between two devices  (tx/rx)
```python 
from machine import UART

uart = UART(1, baudrate=9600, tx=17, rx=16)

uart.write("Hello UART\n")

while True:
    if uart.any():
        print(uart.read())
```
#### IC2 -> many devices share same 2 wires
```python
from machine import I2C, Pin

i2c = I2C(0, scl=Pin(22), sda=Pin(21))

devices = i2c.scan()

print("I2C devices found:", devices)
```
#### SPI -> More Wire More Speed
```python 
from machine import SPI, Pin

spi = SPI(
    1,
    baudrate=1000000,
    polarity=0,
    phase=0,
    sck=Pin(18),
    mosi=Pin(23),
    miso=Pin(19)
)

print("SPI initialized:", spi)
```

# Projects

## LedStrip
we have 50 rgb led ring `ws2812` you can send a message to the ledring and let them make a full circle. 
when you finish that, you can see there is 1 empty pin on the led ring, you can couple them to any other `ws2812` output of ring 1 -> input of ring 2. 
so can you make longer and complicated designs. you can use the lib `neopixel` from adafruit. In essence this lib will create the message you send trough the pipeline, 
what every led is doing, it takes the first tuple (r,g,b) and execute it, after that it passes the rest of the message to the next pixel. 
This led is getting 1 led shorter message till message is empty. therefore you can couple more ledstrips to 1. 
### extra:
- add more rings / individual `ws2812` or strips to the simulation.
- add mqtt to device and control the led-ring colors via mqtt

## Display Temp
we gonna make 2 devices, 1 with a dht22 sensor for reading out temp and humidity
and 1 for displaying the temp on a display.



## Other libraries

- More used MQTT library, but bigger [MQTT lib github](https://github.com/peterhinch/micropython-mqtt/tree/master/mqtt_as)
- Importing Mip Packages [MicroPython pip library](https://github.com/micropython/micropython-lib)
