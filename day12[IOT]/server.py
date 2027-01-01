from flask import Flask, render_template, request, redirect, url_for
from database import (
    add_user,
    get_all_users,
    get_user,
    update_city,
    maximum_steps
)
import paho.mqtt.publish as publish


app = Flask(__name__)


# MQTT status publishing
def publish_status(method, status):
    try:
        publish.single(
            topic="health/status",
            payload=f"{method}: {status}",
            hostname="localhost",
            port=1883
        )
    except Exception as e:
        print("MQTT Error:", e)


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Add user
@app.route("/add", methods=["GET", "POST"])
def add():

    if request.method == "POST":
        try:
            name = request.form["name"].strip()
            age = int(request.form["age"])
            city = request.form["city"].strip()
            steps = int(request.form["steps"])
            pulse = int(request.form["pulse"])
            oxygen = float(request.form["oxygen"])
            temperature = float(request.form["temperature"])

            if not name or not city:
                raise ValueError("Name and city cannot be empty")

            if age <= 0 or steps < 0 or pulse <= 0:
                raise ValueError("Invalid age, steps, or pulse")

            if not (0 <= oxygen <= 100):
                raise ValueError("Oxygen must be between 0 and 100")

            add_user(
                name,
                age,
                city,
                steps,
                pulse,
                oxygen,
                temperature
            )

            publish_status("add", "success")

            return redirect(url_for("all_users"))

        except ValueError as e:
            publish_status("add", "failure")
            return f"Invalid input: {e}", 400

        except Exception as e:
            print("Add Error:", e)
            publish_status("add", "failure")
            return "Unable to add user", 500

    return render_template("add.html")


# Display all users
@app.route("/all")
def all_users():

    try:
        users = get_all_users()

        publish_status("all", "success")

        return render_template("all.html", users=users)

    except Exception as e:
        print("All Users Error:", e)
        publish_status("all", "failure")

        return "Unable to display users", 500


# Display single user
@app.route("/info", methods=["GET", "POST"])
def info():

    if request.method == "POST":
        try:
            user_id = int(request.form["id"])

            if user_id <= 0:
                raise ValueError("User ID must be positive")

            user = get_user(user_id)

            if user is None:
                publish_status("info", "failure")
                return "User not found", 404

            publish_status("info", "success")

            return render_template("info.html", user=user)

        except ValueError as e:
            publish_status("info", "failure")
            return f"Invalid input: {e}", 400

        except Exception as e:
            print("Info Error:", e)
            publish_status("info", "failure")
            return "Unable to display user information", 500

    return render_template("info.html", user=None)


# Update city
@app.route("/update", methods=["GET", "POST"])
def update():

    if request.method == "POST":
        try:
            user_id = int(request.form["id"])
            city = request.form["city"].strip()

            if user_id <= 0 or not city:
                raise ValueError("Invalid user ID or city")

            updated = update_city(user_id, city)

            if updated == 0:
                publish_status("update", "failure")
                return "User not found or city unchanged", 404

            publish_status("update", "success")

            return redirect(url_for("all_users"))

        except ValueError as e:
            publish_status("update", "failure")
            return f"Invalid input: {e}", 400

        except Exception as e:
            print("Update Error:", e)
            publish_status("update", "failure")
            return "Unable to update city", 500

    return render_template("update.html")


# Display user with maximum steps
@app.route("/steps")
def steps():

    try:
        user = maximum_steps()

        if user is None:
            publish_status("steps", "failure")
        else:
            publish_status("steps", "success")

        return render_template("steps.html", user=user)

    except Exception as e:
        print("Steps Error:", e)
        publish_status("steps", "failure")

        return "Unable to display maximum steps", 500


# Run Flask server
if __name__ == "__main__":
    app.run(debug=True)