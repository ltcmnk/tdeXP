from flask import render_template, request, Blueprint
from flask_login import login_required

actuators_bp = Blueprint("actuators", __name__)

actuators_data: dict[str, str] = {}

@actuators_bp.route("/register_actuator")
@login_required
def register_actuator():
    return render_template("register_actuator.html")


@actuators_bp.route("/add_actuator", methods=["POST"])
@login_required
def add_actuator():  
    actuator_name = request.form["actuator"]
    actuator_state = request.form["state"]
    actuators_data[actuator_name] = actuator_state
    return render_template("actuators.html", devices=actuators_data)


@actuators_bp.route("/remove_actuator")
@login_required
def remove_actuator():
    return render_template("remove_actuator.html", devices=actuators_data)


@actuators_bp.route("/del_actuator", methods=["POST"])
@login_required
def del_actuator():
    actuator_name = request.form["actuator"]
    actuators_data.pop(actuator_name, None)
    return render_template("actuators.html", devices=actuators_data)


@actuators_bp.route("/actuators")
@login_required
def list_actuators():
    return render_template("actuators.html", devices=actuators_data)
