import network
import time
from machine import Pin, I2C, SoftI2C
from umqtt.simple import MQTTClient
import lcd_api
from i2c_lcd import I2cLcd

# ---------- LCD ----------
I2C_ADDR = 0x27
totalRows = 2
totalColumns = 16

i2c = SoftI2C(scl=Pin(22), sda=Pin(21), freq=10000)

lcd = I2cLcd(i2c, I2C_ADDR, totalRows, totalColumns)

lcd.putstr("Waiting data...")
# ---------- WiFi ----------
WIFI_SSID = "Wokwi-GUEST"
WIFI_PASS = ""

NAME = "Raytesnel"  # change this in your own name

wifi = network.WLAN(network.STA_IF)
wifi.active(True)

wifi.connect(WIFI_SSID, WIFI_PASS)

print("Connecting to WiFi...")

while not wifi.isconnected():
    time.sleep(0.5)
    print("...")

MQTT_CLIENT_ID = f"micropython-temp-{NAME}"
MQTT_BROKER = "broker.mqttdashboard.com"
MQTT_USER = ""
MQTT_PASSWORD = ""
MQTT_TOPIC = "qstars_workshop/temp"


def callback(topic, msg):
    data = msg.decode().split(",")
    temp = data[0]
    hum = data[1]

    print("Received:", temp, hum)

    lcd.clear()
    lcd.putstr("Temp: " + temp + "C\n")
    lcd.putstr("Hum:  " + hum + "%")


print("Connecting to MQTT server... ", end="")
client = MQTTClient(MQTT_CLIENT_ID, MQTT_BROKER, user=MQTT_USER, password=MQTT_PASSWORD)
client.set_callback(callback)

client.connect()
client.subscribe(MQTT_TOPIC)

# ---------- LOOP ----------
while True:
    client.check_msg()
    time.sleep(0.1)


