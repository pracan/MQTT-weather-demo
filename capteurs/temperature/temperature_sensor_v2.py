import random
import time
import json
import sys
import os
import csv
from paho.mqtt import client as mqtt

# Configuration MQTT
broker = "mqtt5-broker"
port = 1883
topic = "weather/temperature"
client_id = os.getenv("MQTT_CLIENT_ID", f"python-mqtt-temperature-{random.randint(0, 1000)}")
password = os.getenv("MQTT_PASSWORD", "")
ready = False

# Variable globale pour suivre l'état de la lecture du CSV
csv_filename = "temperature_data.csv"
csv_reader = None
csv_file = None
nonsense_mode = False

def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("✅ Connecté au broker MQTT (API v2)")
        sys.stdout.flush()
        global ready
        ready = True
    else:
        print(f"❌ Connexion refusée avec reason_code={reason_code}")
        sys.stdout.flush()
        sys.exit(2)

def connect_mqtt():
    try:
        client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id)
        client.on_connect = on_connect
        client.username_pw_set(client_id, password)
        client.connect(broker, port, 60)
        return client
    except Exception as e:
        print(f"❌ Impossible de se connecter au broker MQTT {broker}:{port} : {e}")
        sys.stdout.flush()
        sys.exit(1)

def read_csv():
    """
    Lit le fichier CSV et retourne les valeurs de température une par une.
    Si la fin du fichier est atteinte, retourne None.
    """
    global csv_filename, csv_reader, csv_file, nonsense_mode

    if csv_file is None:
        csv_file = open(csv_filename, mode='r')
        csv_reader = csv.DictReader(csv_file)
        # next(csv_reader) Saute l'en-tête si nécessaire (déjà sauté par DictReader)

    try:
        row = next(csv_reader)
        temperature = float(row['T'])
        return temperature
    except StopIteration:
        csv_file.close()
        nonsense_mode = True
        return "nonsense"
    except Exception as e:
        print(f"Erreur lors de la lecture du CSV : {e}")
        sys.stdout.flush()
        return None

def read_temperature():
    global nonsense_mode

    if nonsense_mode is False:
        temperature = read_csv()
        if temperature == "nonsense" :
            nonsense_warning_payload = json.dumps({
                    "warning": "EOF reached",
                    "info": "Now producing random data"
                })
            return nonsense_warning_payload
        else :
            payload = json.dumps({
                "sensor": "temperature",
                "value": temperature,
                "unit": "°C"
            })
    else :
        payload = json.dumps({
            "sensor":"temperature",
            "value": round(random.uniform(15.0, 35.0), 2),
            "unit":"°C"
        })
    return payload

if __name__ == "__main__":
    client = connect_mqtt()

    client.loop_start()

    while True:
        if ready == True :
            payload = read_temperature()
            rc = client.publish(topic, payload).rc
            print("📤 Publié:", payload if rc == 0 else f"Erreur rc={rc}")
            sys.stdout.flush()
        time.sleep(5)

    client.loop_stop()
