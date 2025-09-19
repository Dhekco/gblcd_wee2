import paho.mqtt.client as mqtt

# Define the MQTT settings
broker = "cf9616c7b34e4c18b11684805e031719.s1.eu.hivemq.cloud"
port = 8883
username = "hivemq.webclient.1758291568270"
password = "4>:QiBHM@pel5.07hYWr"
topic = "chatroom/#"

# Callback function when a message is received
def on_message(client, userdata, message):
    msg = message.payload.decode()
    sender = message.topic.split('/')[-1]
    print(f"\n{sender}: {msg}")

# Set up the MQTT client
client = mqtt.Client()
client.on_message = on_message
client.username_pw_set(username, password)
client.tls_set()  # Enable TLS

client.connect(broker, port)
client.subscribe(topic)
client.loop_start()

try:
    name = input("Enter your name: ")
    print("You can now start chatting. Press Ctrl+C to exit.")
    while True:
        message = input("> ")
        if message.strip():
            client.publish(f"chatroom/{name}", message)
except KeyboardInterrupt:
    print("\nExiting chat...")
finally:
    client.loop_stop()
    client.disconnect()
