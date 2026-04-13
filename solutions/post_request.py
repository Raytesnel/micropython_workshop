import network
import urequests
import time

URL = "http://webhook.site/d25b4c7a-4ed4-4d52-9e2e-c2e25383ee22?no-redirect=1"
NAME = "Raytesnel" # change this in your own name

# Connect to WiFi
print("Connecting to WiFi", end="")
sta_if = network.WLAN(network.STA_IF)
sta_if.active(True)
sta_if.connect('Wokwi-GUEST', '')
while not sta_if.isconnected():
  print(".", end="")
  time.sleep(0.25)
print("Connected!")

# Send HTTPS request
try:
    response = urequests.post(URL,data=f"hello from {NAME}")
except Exception as e:
    print("error:", e)
else:
    print("status:", response.status_code)
    print("message:", response.text)
    response.close()