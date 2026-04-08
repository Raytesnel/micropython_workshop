import network
import time
from machine import Pin
import dht
import ujson
from umqtt.simple import MQTTClient

NAME = "Raytesnel" # change this in your own name


WIFI_SSID = "Wokwi-GUEST"
WIFI_PASS = ""

wifi = network.WLAN(network.STA_IF)
wifi.active(True)

wifi.connect(WIFI_SSID, WIFI_PASS)

print("Connecting to WiFi...")

while not wifi.isconnected():
    time.sleep(0.5)
    print("...")

MQTT_CLIENT_ID = f"micropython-{NAME}"
MQTT_BROKER    = "broker.mqttdashboard.com"
MQTT_USER      = ""
MQTT_PASSWORD  = ""
MQTT_TOPIC     = "QSTARS_MQTT"

def callback(topic, msg):
    print("Received:")
    print("topic:", topic)
    print("msg:", msg.decode())

print("Connecting to MQTT server... ", end="")
client = MQTTClient(MQTT_CLIENT_ID, MQTT_BROKER, user=MQTT_USER, password=MQTT_PASSWORD)
client.set_callback(callback)
client.connect()
client.subscribe(MQTT_TOPIC)
print("Listening on topic:", MQTT_TOPIC)

while True:
    client.check_msg()
    time.sleep(0.1)