# Q2. Create a Python Flask server to perform CRUD operations
# on the table created earlier.
#
# Table fields:
# Sensor ID
# Moisture level
# Date and Time
#
# Retrieve and display all records where moisture
# level is below a threshold value.


from flask import Flask, request

from database import execute_query, execute_select_query


# Create Flask server
srv = Flask(__name__)


# Homepage
@srv.get('/')
def homepage():
    return "IoT Application - Sensor Readings"


# Create -- POST
@srv.post('/adddevice')
def add_device():

    sensor_id = request.form.get('sensor_id')
    moisture_level = request.form.get('moisture_level')

    query = f"""INSERT INTO reading
        (sensor_id, moisture_level, date_time)
        VALUES (
        '{sensor_id}',
        '{moisture_level}',
        NOW());"""

    execute_query(query)

    return f"New reading with sensor_id {sensor_id} is added successfully !!!"


# Retrieve -- GET
@srv.get('/getdevices')
def get_devices():

    query = "SELECT * FROM reading;"

    devices = execute_select_query(query)

    return f"List of Sensor Readings : {devices}"


# Update -- PUT
@srv.put('/updatedevice')
def update_device():

    sensor_id = request.form.get('sensor_id')
    moisture_level = request.form.get('moisture_level')

    query = f"""UPDATE reading
        SET moisture_level = '{moisture_level}'
        WHERE sensor_id = '{sensor_id}';"""

    execute_query(query)

    return f"Sensor reading with sensor_id {sensor_id} is updated successfully !!!"


# Delete -- DELETE
@srv.delete('/deletedevice')
def delete_device():

    sensor_id = request.form.get('sensor_id')

    query = f"""DELETE FROM reading
        WHERE sensor_id = '{sensor_id}';"""

    execute_query(query)

    return f"Reading with sensor_id {sensor_id} is deleted successfully !!!"


# Display records below threshold -- GET
@srv.get('/belowthreshold')
def below_threshold():

    threshold = request.args.get('threshold')

    if threshold is None:
        return "Please provide a threshold value", 400

    try:
        threshold = float(threshold)

    except ValueError:
        return "Threshold must be a number", 400

    query = f"""SELECT * FROM reading
        WHERE moisture_level < {threshold};"""

    records = execute_select_query(query)

    return f"Sensor readings below threshold {threshold} : {records}"


# Run Flask server
if __name__ == '__main__':
    srv.run(host='0.0.0.0', port=4000, debug=True)