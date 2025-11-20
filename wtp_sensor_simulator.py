import paho.mqtt.client as mqtt
import json, random, time

broker = "broker.hivemq.com"
port = 1883
topic = "wtp/sensor/data"

client = mqtt.Client()
client.connect(broker, port, 60)

def generate_sensor_data():
    data = {
        "pH": round(random.uniform(6.5, 8.5), 2),
        "turbidity": round(random.uniform(0, 10), 2),
        "flow": random.randint(100, 500),
        "chlorine": round(random.uniform(0.5, 3.0), 2),
        "pressure": round(random.uniform(2.0, 6.0), 2)
    }

    # 15% anomaly simulation
    if random.random() < 0.15:
        data["pH"] = round(random.uniform(6.0, 8.9), 2)
        data["turbidity"] = round(random.uniform(5, 12), 2)
        data["chlorine"] = round(random.uniform(0.2, 1.0), 2)
        data["pressure"] = round(random.uniform(2.0, 4.0), 2)

    return data

while True:
    sensor_data = generate_sensor_data()
    client.publish(topic, json.dumps(sensor_data))
    print("Published:", sensor_data)
    time.sleep(5)
