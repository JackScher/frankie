from sqlalchemy import String, Boolean, select, or_, func
from flask_login import UserMixin, AnonymousUserMixin
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.ext.hybrid import hybrid_property
from werkzeug.security import generate_password_hash, check_password_hash

from database import db
from enums import UserRole
from .mixins import CommonFieldsMixin


class User(db.Model, CommonFieldsMixin, UserMixin):
    """
    User model including all necessary user data.
    """
    __tablename__ = "users"

    username: Mapped[str] = mapped_column(String(128), nullable=False, unique=True, doc="Unique username used for authentication.")
    first_name: Mapped[str] = mapped_column(String(128), nullable=True, doc="User's first name.")
    last_name: Mapped[str] = mapped_column(String(128), nullable=True, doc="User's last name.")
    email: Mapped[str] = mapped_column(String(255), nullable=False, unique=True, doc="Unique email address used for authentication and notifications.")
    role: Mapped[str] = mapped_column(String(32), default=UserRole.VIEWER.value, doc="User's role determining permissions within the application.")
    password_hash: Mapped[str] = mapped_column(String(255), nullable=True, doc="Hashed user password. Plain-text passwords are never stored.")
    is_2fa_enabled: Mapped[bool] = mapped_column(Boolean, nullable=True, doc="Indicates whether two-factor authentication is enabled.")
    is_notifications_enabled: Mapped[bool] = mapped_column(Boolean, default=True, doc="Determines whether the user receives application notifications.")

    otp_secret: Mapped[str] = mapped_column(String(64), nullable=True, doc="Secret key used to generate one-time passwords for two-factor authentication.")
    reset_password_token: Mapped[str] = mapped_column(String(64), nullable=True, doc="Temporary token used during the password reset process.")


    @hybrid_property
    def password(self):
        return self.password_hash

    @password.setter  # type: ignore[no-redef]
    def password(self, password):
        self.password_hash = generate_password_hash(password)

    @classmethod
    def authenticate(cls, login, password):
        query = select(cls).where(or_(cls.username==func.lower(login), cls.email==func.lower(login)))
        user = db.session.scalar(query)

        if not user:
            return
        
        if not check_password_hash(user.password, password):
            return
        
        return user
        

class AnonymousUser(AnonymousUserMixin):
    pass
