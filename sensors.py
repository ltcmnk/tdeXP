from flask import render_template, request, Blueprint
from flask_login import login_required

sensors_bp = Blueprint("sensors", __name__)

sensors_data: dict[str, str] = {}

@sensors_bp.route("/register_sensor")
@login_required
def register_sensor(): 
    return render_template("register_sensor.html")


@sensors_bp.route("/add_sensor", methods=["POST"])
@login_required
def add_sensor(): 
    sensor_name = request.form["sensor"]
    sensor_value = request.form["value"]
    sensors_data[sensor_name] = sensor_value
    return render_template("sensors.html", devices=sensors_data)


@sensors_bp.route("/remove_sensor")
@login_required
def remove_sensor(): 
    return render_template("remove_sensor.html", devices=sensors_data)


@sensors_bp.route("/del_sensor", methods=["POST"])
@login_required
def del_sensor(): 
    sensor_name = request.form["sensor"]
    sensors_data.pop(sensor_name, None)
    return render_template("sensors.html", devices=sensors_data)


@sensors_bp.route("/sensors")
@login_required
def list_sensors():
    return render_template("sensors.html", devices=sensors_data)
