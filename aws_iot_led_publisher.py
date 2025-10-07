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

AWS_ENDPOINT     = cfg["aws_endpoint"]
ROOT_CA_PATH     = cfg["root_ca_path"]
CERT_PATH        = cfg["cert_path"]
PRIVATE_KEY_PATH = cfg["private_key_path"]
CLIENT_ID        = cfg["client_id"]
TOPIC            = cfg["topic"]

# Create an AWS IoT MQTT client
myAWSIoTMQTTClient = AWSIoTPyMQTT.AWSIoTMQTTClient(CLIENT_ID)
myAWSIoTMQTTClient.configureEndpoint(AWS_ENDPOINT, 8883)
myAWSIoTMQTTClient.configureCredentials(ROOT_CA_PATH, PRIVATE_KEY_PATH, CERT_PATH)

# Connect to AWS IoT Core
myAWSIoTMQTTClient.connect()
print("Begin publishing")

# Publish the JSON payload to the topic
for i in range(10):
    myAWSIoTMQTTClient.publish(TOPIC, msg, 1)
    print("Published:", msg, "to the topic", TOPIC)
    t.sleep(1)

print("publish end")

# Disconnect from AWS IoT Core
myAWSIoTMQTTClient.disconnect()

# Clean up GPIO
GPIO.cleanup()
