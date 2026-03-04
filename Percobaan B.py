import paho.mqtt.client as mqtt

subscribe = "test77"

def on_message(client, userdata, msg):
    data = msg.payload.decode()
    print("Pesan diterima:", data)

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_message = on_message

server = "mqtt-dashboard.com"
client.connect(server, 1883)
client.subscribe(subscribe)

print("Menunggu pesan...")
client.loop_forever()