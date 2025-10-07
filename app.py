from flask import Flask, redirect, url_for, request, flash
from flask_login import LoginManager

from login import auth, User, users  # type: ignore
from sensors import sensors_bp, sensors_data  # type: ignore
from actuators import actuators_bp, actuators_data  # type: ignore

app = Flask(__name__)
app.secret_key = "supersecretkey3000"  # chave super duper mega ultra blaster secreta

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "auth.login"

@login_manager.unauthorized_handler
def unauthorized(): # garante que só user logado acesse as pages
    flash("Faça login para acessar esta página.")
    next_url = request.full_path or request.path
    if next_url and next_url.startswith('/'):
        return redirect(url_for("auth.login", next=next_url))
    return redirect(url_for("auth.login"))

app.register_blueprint(auth)
app.register_blueprint(sensors_bp)
app.register_blueprint(actuators_bp)

@login_manager.user_loader
def load_user(user_id): 
    return User(user_id)

@app.context_processor
def inject_globals():  
    return {
        "total_sensors": len(sensors_data),
        "total_actuators": len(actuators_data),
        "total_users": len(users),
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)