import network
import time
from machine import Pin
import dht
import ujson
from umqtt.simple import MQTTClient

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

MQTT_CLIENT_ID = f"micropython-sender_{NAME}"
MQTT_BROKER    = "broker.mqttdashboard.com"
MQTT_USER      = ""
MQTT_PASSWORD  = ""
MQTT_TOPIC     = "QSTARS_MQTT"

print("Connecting to MQTT server... ", end="")
client = MQTTClient(MQTT_CLIENT_ID, MQTT_BROKER, user=MQTT_USER, password=MQTT_PASSWORD)
client.connect()

counter = 0

while True:
    msg = "hello {}".format(counter)
    client.publish(MQTT_TOPIC, msg, retain=True)

    print("sent:", msg)

    counter += 1
    time.sleep(1)