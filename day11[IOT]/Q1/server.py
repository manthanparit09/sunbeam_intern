# using Flask class from flask module
from flask import Flask, request

from database import execute_query, execute_select_query

# create a server of Flask
srv = Flask(__name__)


@srv.get('/')
def homepage():
    return "IoT Application - Sensor Readings"


# Create -- POST
@srv.post('/adddevice')
def add_device():
    id = request.form.get('id')
    temperature = request.form.get('temperature')
    humidity = request.form.get('humidity')

    query = f"""insert into sensor_readings
        (id, temperature, humidity, timestamp)
        values (
        '{id}',
        '{temperature}',
        '{humidity}',
        NOW());"""

    execute_query(query)

    return f"New sensor reading with id {id} is added successfully !!!"


# Retrieve -- GET
@srv.get('/getdevices')
def get_devices():
    query = "select * from sensor_readings;"

    devices = execute_select_query(query)

    return f"List of Sensor Readings : {devices}"


# Update -- PUT
@srv.put('/updatedevice')
def update_device():
    id = request.form.get('id')
    temperature = request.form.get('temperature')
    humidity = request.form.get('humidity')

    query = f"""update sensor_readings
        SET temperature = '{temperature}',
            humidity = '{humidity}'
        where id = '{id}';"""

    execute_query(query)

    return f"Sensor reading with id {id} is updated successfully !!!"


# Delete -- DELETE
@srv.delete('/deletedevice')
def delete_device():
    id = request.form.get('id')

    query = f"delete from sensor_readings where id = '{id}';"

    execute_query(query)

    return f"Sensor reading with id {id} is deleted successfully !!!"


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

    query = f"""select * from sensor_readings
        where temperature < {threshold};"""

    records = execute_select_query(query)

    return f"Sensor readings below threshold {threshold} : {records}"


# run server continuously
if __name__ == '__main__':
    srv.run(host='0.0.0.0', port=4000, debug=True)