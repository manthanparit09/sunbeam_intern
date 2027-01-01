import paho.mqtt.client as mqtt
import mysql.connector

# Connect to MySQL
db = mysql.connector.connect(
    host="127.0.0.1",
    port=3307,
    user="root",
    password="8087247873",
    database="smart_home"
)

cursor = db.cursor()

# Store received sensor values
intensity = None
temperature = None


# Callback function
def on_message(client, userdata, message):

    global intensity, temperature

    data = message.payload.decode("utf-8")

    print("Received message:", data)
    print("Topic:", message.topic)

    try:
        if message.topic == "sensor/ldr":
            intensity = float(data)

        elif message.topic == "sensor/lm35":
            temperature = float(data)

        # Insert when both values are received
        if intensity is not None and temperature is not None:

            sql = """
            INSERT INTO sensor_readings
            (intensity, temperature)
            VALUES (%s, %s)
            """

            values = (intensity, temperature)

            cursor.execute(sql, values)

            db.commit()

            print("Data inserted into MySQL successfully")

            # Reset values
            intensity = None
            temperature = None

    except (ValueError, mysql.connector.Error) as e:
        print("Error:", e)


# Create subscriber
sub_cli = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

# Register callback
sub_cli.on_message = on_message

# Connect to broker
sub_cli.connect(host="127.0.0.1", port=5000)

# Subscribe to topics
sub_cli.subscribe(topic="sensor/ldr", qos=1)
sub_cli.subscribe(topic="sensor/lm35", qos=1)

print("Waiting for sensor data...")

try:
    sub_cli.loop_forever()

except KeyboardInterrupt:
    print("Subscriber stopped")

finally:
    sub_cli.disconnect()
    cursor.close()
    db.close()