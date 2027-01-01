import paho.mqtt.client as mqtt

# Create MQTT publisher
pub_cli = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

# Connect to MQTT broker
pub_cli.connect(host="127.0.0.1", port=5000)

# Start MQTT loop
pub_cli.loop_start()

# Accept sensor values
intensity = float(input("Enter light intensity: "))
temperature = float(input("Enter temperature: "))

# Publish LDR data
msg1 = pub_cli.publish(
    topic="sensor/ldr",
    payload=str(intensity),
    qos=1
)

msg1.wait_for_publish()

print("Published light intensity:", intensity)

# Publish LM35 data
msg2 = pub_cli.publish(
    topic="sensor/lm35",
    payload=str(temperature),
    qos=1
)

msg2.wait_for_publish()

print("Published temperature:", temperature)

# Stop MQTT loop
pub_cli.loop_stop()

# Disconnect
pub_cli.disconnect()