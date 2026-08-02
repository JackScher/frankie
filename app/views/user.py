from flask import Blueprint, request, render_template, redirect, url_for, flash
from flask_login import login_user
from sqlalchemy.exc import IntegrityError

from app.forms import RegisterForm
from app.logging import log
from models import User
from app.schemas import CreateUserDTO
from database import db


user_blueprint = Blueprint("user", __name__)


@user_blueprint.route("/", methods=["GET", "POST"])
def register():
    form: RegisterForm = RegisterForm()

    if request.method == "GET":
        log(log.INFO, "Start registering.")
        return render_template("users/register.html", form=form)

    if not form.validate():
        log(log.WARNING, "Validation error: [%s]", form.errors)
        flash("Please correct the errors below.", "warning")
        return render_template("users/register.html", form=form)
    
    data = CreateUserDTO.model_validate(form.data)
    user = User(**data.model_dump(exclude={"password", "password_confirmation"}))
    user.password = data.password
    db.session.add(user)

    try:
        db.session.commit()
    except IntegrityError as e:
        db.session.rollback()
        log(log.ERROR, "Username or email already exists: [%s]", e)
        flash("Registration failed. Please verify your information.", "danger")
        return render_template("users/register.html", form=form)
    
    log(log.INFO, "User %s created successfully.", user.username)
    flash("User created successfully.", "success")

    login_user(user)
    return redirect(url_for("components.index"))
