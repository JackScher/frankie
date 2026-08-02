from flask import Blueprint, render_template
from flask_login import login_required
from app.logging import log
from app.forms import LogoutForm

components_blueprint = Blueprint("components", __name__)


@components_blueprint.route("/", methods=["GET"])
@login_required
def index():
    log(log.INFO, "Main page")
    form: LogoutForm = LogoutForm()
    return render_template("components/main.html", form=form)
