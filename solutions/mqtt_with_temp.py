import network
import time
import dht
from machine import Pin
from umqtt.simple import MQTTClient

# ---------- DHT ----------
sensor = dht.DHT22(Pin(15))

# ---------- WiFi ----------
WIFI_SSID = "Wokwi-GUEST"
WIFI_PASS = ""

NAME = "Raytesnel" # change this in your own name

wifi = network.WLAN(network.STA_IF)
wifi.active(True)

wifi.connect(WIFI_SSID, WIFI_PASS)

print("Connecting to WiFi...")

while not wifi.isconnected():
    time.sleep(0.5)
    print("...")

MQTT_CLIENT_ID = f"micropython-temp-{NAME}"
MQTT_BROKER    = "broker.mqttdashboard.com"
MQTT_USER      = ""
MQTT_PASSWORD  = ""
MQTT_TOPIC     = "qstars_workshop/temp"

print("Connecting to MQTT server... ", end="")
client = MQTTClient(MQTT_CLIENT_ID, MQTT_BROKER, user=MQTT_USER, password=MQTT_PASSWORD)
client.connect()

# ---------- LOOP ----------
while True:
    sensor.measure()
    temp = sensor.temperature()
    hum = sensor.humidity()

    msg = f"{temp},{hum}"

    print("Sending:", msg)
    client.publish(MQTT_TOPIC, msg, retain=True)

    time.sleep(2)