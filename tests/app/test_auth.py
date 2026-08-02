from sqlalchemy import select
from flask.testing import FlaskClient
from flask_login import current_user
from database import db
from models import User


def test_login(client: FlaskClient):
    response = client.get("/auth/")
    assert response.status_code == 200

    # Invalid credentials
    data = {
        "username": "test_user",
        "first_name": "test_first_name",
        "last_name": "test_last_name",
        "email": "test@example.com",
        "password": "test_password",
        "password_confirmation": "test_password",
    }
    login_data = {
        "login": data.get("username", ""),
        "password": data.get("password", "")
    }
    response = client.post("/auth/", data=login_data)
    assert response.status_code == 200
    assert not current_user.is_authenticated

    # Invalid login data
    invalid_login_data = {
        "login": "",
        "password": data.get("password", "")
    }
    response = client.post("/auth/", data=invalid_login_data)
    assert response.status_code == 200
    assert not current_user.is_authenticated

    # Valid login
    _ = client.post("/user/", data=data)
    user = db.session.scalar(
        select(User).where(User.email == data["email"])
    )
    assert user

    response = client.post("/auth/", data=login_data)
    assert response.status_code == 302
    assert current_user.is_authenticated


def test_logout(client: FlaskClient):
    data = {
        "username": "test_user",
        "first_name": "test_first_name",
        "last_name": "test_last_name",
        "email": "test@example.com",
        "password": "test_password",
        "password_confirmation": "test_password",
    }
    user = db.session.scalar(
        select(User).where(User.email == data["email"])
    )
    assert user is None

    response = client.post("/user/", data=data)
    assert response.status_code == 302
    assert current_user.is_authenticated

    response = client.post("/auth/logout")
    assert response.status_code == 302
    assert not current_user.is_authenticated
