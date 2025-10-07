from flask import render_template, request, redirect, url_for, flash, Blueprint
from flask_login import (
    UserMixin,
    login_user,
    login_required,
    logout_user,
    current_user,
)

auth = Blueprint("auth", __name__)

users: dict[str, str] = {
    "admin": "adm123",
    "user2": "user2123",
}

class User(UserMixin):
    def __init__(self, username: str):
        self.id = username
        self.name = username

    def get_id(self): 
        return self.id


@auth.route("/", methods=["GET", "POST"])
def login(): 
    next_url = request.args.get('next')
    if request.method == "POST":
        user = request.form["user"]
        password = request.form["password"]
        if user in users and users[user] == password:
            user = User(user)
            login_user(user)
            if next_url and next_url.startswith('/'):
                return redirect(next_url)
            return redirect(url_for("auth.home"))
        flash("Credenciais inválidas!")
        return render_template("login.html", next=next_url)
    return render_template("login.html", next=next_url)


@auth.route("/logout")
@login_required
def logout(): 
    logout_user()
    return redirect(url_for("auth.login"))


@auth.route("/home")
@login_required
def home():
    from sensors import sensors_data
    from actuators import actuators_data
    return render_template(
        "home.html",
        sensors=sensors_data,
        actuators=actuators_data,
        user=current_user.id,
        users=users,
    )


@auth.route("/register_user")
@login_required
def register_user():
    return render_template("register_user.html")


@auth.route("/add_user", methods=["POST"])
@login_required
def add_user():
    user = request.form["user"]
    password = request.form["password"]
    users[user] = password
    return render_template("users.html", devices=users)


@auth.route("/list_users")
@login_required
def list_users():
    return render_template("users.html", devices=users)


@auth.route("/remove_user")
@login_required
def remove_user():  
    return render_template("remove_user.html", devices=users, current=current_user.id)


@auth.route("/del_user", methods=["POST"])
@login_required
def del_user():  
    user = request.form.get("user")
    if user == current_user.id: # pra não se apagar sem querer enquanto logado
        flash("Você não pode remover o usuário logado.")
        return redirect(url_for("auth.remove_user"))
    if user not in users:
        flash("Usuário inexistente.")
        return redirect(url_for("auth.remove_user"))
    if user == "admin":  # pra não apagar o admin
        flash("Usuário 'admin' não pode ser removido.")
        return redirect(url_for("auth.remove_user"))
    users.pop(user, None)
    flash(f"Usuário {user} removido.")
    return redirect(url_for("auth.list_users"))
