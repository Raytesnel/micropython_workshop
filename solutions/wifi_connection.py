import network
import time

WIFI_SSID = "Wokwi-GUEST"
WIFI_PASS = ""

wifi = network.WLAN(network.STA_IF)
wifi.active(True)

wifi.connect(WIFI_SSID, WIFI_PASS)

print("Connecting to WiFi...")

while not wifi.isconnected():
    time.sleep(0.5)
    print("...")

print("Connected!")
print("IP address:", wifi.ifconfig()[0])