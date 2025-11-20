import paho.mqtt.client as mqtt
import json, requests
from digital_twin.twin_model import DigitalTwinModel

broker = "broker.hivemq.com"
topic = "wtp/sensor/data"

# ThingSpeak API Key
THINGSPEAK_KEY = "H7GSLDE3D04PB5T8"

# Telegram Details
BOT_TOKEN = "8281712132:AAG5XKpBouX3rA-JCcVAI-CkEMGahc5MtLs"
CHAT_ID = "6442719373"

twin = DigitalTwinModel()

def send_telegram(msg):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

def upload_thingspeak(d, tes, state_code):
    url = f"https://api.thingspeak.com/update?api_key={THINGSPEAK_KEY}"
    url += f"&field1={d['pH']}&field2={d['turbidity']}&field3={d['flow']}"
    url += f"&field4={d['chlorine']}&field5={d['pressure']}"
    url += f"&field6={tes}&field7={state_code}"
    requests.get(url)

def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())
    twin.update_state(data)

    alerts = []

    if data["pH"] < 6.8: alerts.append("pH LOW")
    if data["pH"] > 7.8: alerts.append("pH HIGH")
    if data["turbidity"] > 5: alerts.append("HIGH TURBIDITY")
    if data["chlorine"] < 1.0: alerts.append("LOW CHLORINE")
    if data["pressure"] < 3.0: alerts.append("LOW PRESSURE")

    tes = twin.calculate_tes(data)
    suggestion = twin.chemical_recommendation(data)

    state_code = 0 if not alerts else 1

    print(f"Data: {data}, TES: {tes}, Alerts: {alerts}, Suggest: {suggestion}")

    upload_thingspeak(data, tes, state_code)

    if alerts:
        send_telegram(f"ALERT! {alerts}\nTES: {tes}\nSuggestion: {suggestion}")

client = mqtt.Client()
client.on_message = on_message
client.connect(broker, 1883, 60)
client.subscribe(topic)
client.loop_forever()
