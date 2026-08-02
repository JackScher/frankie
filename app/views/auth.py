from flask import Blueprint, request, session, render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required

from app.forms import AuthForm
from app.logging import log
from models import User


auth_blueprint = Blueprint("auth", __name__)


@auth_blueprint.route("/", methods=["GET", "POST"])
def login():
    form: AuthForm = AuthForm(request.form)
    if request.method == "GET":
        log(log.INFO, "Start logging.")
        return render_template("auth/login.html", form=form)

    if not form.validate():
        log(log.ERROR, "Validation error. User: [%s]", form.login.data)
        flash("Please correct the errors below.", "warning")
        return render_template("auth/login.html", form=form)
    
    user: User = User.authenticate(form.login.data, form.password.data)
    if not user:
        log(log.ERROR, "No user with such credentials: [%s]", form.login.data)
        flash("No user was found.", "danger")
        return render_template("auth/login.html", form=form)
    login_user(user)

    log(log.INFO, "Login successful. User: [%s]", form.login.data)
    flash("Login successful.", "success")
    return redirect(url_for("components.index"))


@auth_blueprint.route("/logout", methods=["POST"])
@login_required
def logout():
    log(log.INFO, "Start logging out.")

    logout_user()
    session.clear()

    log(log.INFO, "Logout successful.")
    flash("You have been logged out.", "success")
    return redirect(url_for("auth.login"))


@auth_blueprint.route("2_fa_setup", methods=["GET", "POST"])
def two_fa_setup():
    """
    Two factor setup function. Implement if needed.
    """
    pass


@auth_blueprint.route("2_fa_auth", methods=["GET", "POST"])
def two_fa_auth():
    """
    Two factor authentication function. Implement if needed.
    """
    pass
