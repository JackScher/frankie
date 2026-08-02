from flask_wtf import FlaskForm
from wtforms import StringField, EmailField, PasswordField, SubmitField, BooleanField
from wtforms.validators import DataRequired, EqualTo, Email


class RegisterForm(FlaskForm):
    """
    Form for user registration.
    """

    username = StringField("Username", [DataRequired()])
    first_name = StringField("First name")
    last_name = StringField("Last name")
    email = EmailField("Email", [DataRequired(), Email()])
    password = PasswordField("Password", [DataRequired()])
    password_confirmation = PasswordField("Confirm password", validators=[DataRequired(), EqualTo("password", message="Passwords must match.")])
    is_2fa_enabled = BooleanField("Two factor authentication enabled")
    is_notifications_enabled = BooleanField("Notifications enabled")

    # otp_secret
    # reset_password_token

    auth = SubmitField("Register")
