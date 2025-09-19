
import paho.mqtt.client as mqtt
import ssl

# HiveMQ Cloud details
BROKER = "6d7a338b1e984941ba21c92f29003f6e.s1.eu.hivemq.cloud"
PORT = 8883
USERNAME = "hivemq.webclient.1758288300499"
PASSWORD = "8bIX;?Prc.:2A64BLsmS"
TOPIC = "#"


# Callback when connected
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("✅ Connected to HiveMQ Cloud!")
        client.subscribe(TOPIC)
    else:
        print("❌ Failed to connect, return code:", rc)


# Callback when a message is received
def on_message(client, userdata, msg):
    print(f"📩 {msg.topic}: {msg.payload.decode()}")


# Setup client
client = mqtt.Client()
client.username_pw_set(USERNAME, PASSWORD)

# Enable TLS/SSL
client.tls_set(tls_version=ssl.PROTOCOL_TLS)

# Assign callbacks
client.on_connect = on_connect
client.on_message = on_message

# Connect and loop
client.connect(BROKER, PORT, keepalive=60)
client.loop_forever()

