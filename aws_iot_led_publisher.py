import time as t
import json
import AWSIoTPythonSDK.MQTTLib as AWSIoTPyMQTT
import RPi.GPIO as GPIO

# Define GPIO pin for the LED
LED_PIN = 3

# Set up GPIO
GPIO.setmode(GPIO.BOARD)
GPIO.setup(LED_PIN, GPIO.OUT)
GPIO.output(LED_PIN, GPIO.LOW)

# Read the status of the LED
if GPIO.input(LED_PIN):
    led_status = 1
else:
    led_status = 0

# Create a JSON payload
payload = {"led_status": led_status}

# Convert the payload to JSON string
msg = json.dumps(payload)

with open("config.json") as f:
    cfg = json.load(f)

endpoint, root_ca_path, cert_path, private_key_path, client_id, topic = cfg.values()

# Create an AWS IoT MQTT client
myAWSIoTMQTTClient = AWSIoTPyMQTT.AWSIoTMQTTClient(client_id)
myAWSIoTMQTTClient.configureEndpoint(endpoint, 8883)
myAWSIoTMQTTClient.configureCredentials(root_ca_path, private_key_path, cert_path)

# Connect to AWS IoT Core
myAWSIoTMQTTClient.connect()
print("Begin publishing")

# Publish the JSON payload to the topic
for i in range(10):
    myAWSIoTMQTTClient.publish("test/testing", msg, 1)
    print("Published:", msg, "to the topic test/testing")
    t.sleep(1)

print("publish end")

# Disconnect from AWS IoT Core
myAWSIoTMQTTClient.disconnect()

# Clean up GPIO
GPIO.cleanup()
