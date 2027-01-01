import mysql.connector


# Database connection
def get_connection():
    return mysql.connector.connect(
        host="127.0.0.1",
        port=3307,
        user="root",
        password="8087247873",
        database="fitness_tracker"
    )


# Add user
def add_user(name, age, city, steps, pulse, oxygen, temperature):

    con = get_connection()
    cursor = con.cursor()

    query = """
    INSERT INTO health_data
    (name, age, city, steps, pulse, oxygen, temperature)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        name, age, city, steps,
        pulse, oxygen, temperature
    )

    try:
        cursor.execute(query, values)
        con.commit()
    finally:
        cursor.close()
        con.close()


# Display all users
def get_all_users():

    con = get_connection()
    cursor = con.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM health_data")
        users = cursor.fetchall()
        return users
    finally:
        cursor.close()
        con.close()


# Display single user
def get_user(user_id):

    con = get_connection()
    cursor = con.cursor(dictionary=True)

    try:
        query = "SELECT * FROM health_data WHERE id = %s"
        cursor.execute(query, (user_id,))
        user = cursor.fetchone()
        return user
    finally:
        cursor.close()
        con.close()


# Update city
def update_city(user_id, city):

    con = get_connection()
    cursor = con.cursor()

    try:
        query = "UPDATE health_data SET city = %s WHERE id = %s"
        cursor.execute(query, (city, user_id))
        updated = cursor.rowcount
        con.commit()
        return updated
    finally:
        cursor.close()
        con.close()


# Maximum steps
def maximum_steps():

    con = get_connection()
    cursor = con.cursor(dictionary=True)

    try:
        query = "SELECT * FROM health_data ORDER BY steps DESC LIMIT 1"
        cursor.execute(query)
        user = cursor.fetchone()
        return user
    finally:
        cursor.close()
        con.close()