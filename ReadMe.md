# AWS IoT LED Publisher (Raspberry Pi)

This project reads the **LED status** from a Raspberry Pi and publishes it to **AWS IoT Core** using MQTT.

---

## Prerequisites

- Raspberry Pi with GPIO enabled
- Python **3.8+**
- An **AWS IoT Thing**, with:
  - Root CA certificate
  - Device certificate
  - Private key
  - Correct IoT policy attached

---

## Installation

Before installing dependencies, it is recommended to create and activate a virtual environment to keep your setup isolated.

### 1. Create a Virtual Environment

```bash
python -m venv venv
```

### 2. Activate the Virtual Environment
#### On Windows:
```bash
venv\Scripts\activate
```

#### On macOS/Linux:
```bash
source venv/bin/activate
```

#### 3. Upgrade pip and Install Dependencies
```bash
python -m pip install --upgrade pip
pip install AWSIoTPythonSDK RPi.GPIO
```

## Project Structure
```
project/
├─ aws_iot_led_publisher.py
├─ config.json
└─ certs/
   ├─ AmazonRootCA1.pem
   ├─ device-certificate.pem.crt
   └─ device-private.pem.key
```

## Configure

In the project root, create a directory named `certs` and place your AWS IoT device certificates in it.

Now, update the `config.json` file with correct paths:

Example
```bash
{
  "aws_endpoint": "a1abc123xyz-ats.iot.us-east-1.amazonaws.com",
  "root_ca_path": "certs/AmazonRootCA1.pem",
  "cert_path": "certs/device-certificate.pem.crt",
  "private_key_path": "certs/device-private.pem.key",
  "client_id": "RaspberryPi_LED_Device",
  "topic": "home/led/status"
}
```

To find the aws_enpoint:
1. On the AWS console, Search the **iot core** in the search bar
1. Select the **IoT Core** from the services
1. In the left navbar, click on the **Domain configurations**
1. Copy the **Domain name** and paste in the **aws_endpoint** here

<br/>

**Tip**: Add certs/ and config.json to your .gitignore file to keep sensitive data private.

## Run
```bash
python aws_iot_led_publisher.py
```

You should see “Begin publishing” and 10 messages published to the topic.
