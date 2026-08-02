from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired


class AuthForm(FlaskForm):
    """
    Form for user authentication.
    """
    login = StringField("Login", [DataRequired()])
    password = PasswordField("Password", [DataRequired()])
    auth = SubmitField("Auth")


class LogoutForm(FlaskForm):
    """
    Form for user logout.
    """
    logout = SubmitField("Logout")
