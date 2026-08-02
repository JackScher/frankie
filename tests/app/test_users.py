from flask.testing import FlaskClient
from sqlalchemy import select
from database import db
from models import User


def test_register(client: FlaskClient, app):
    response = client.get("/user/")
    assert response.status_code == 200

    data = {
        "username": "test_user",
        "first_name": "test_first_name",
        "last_name": "test_last_name",
        "email": "test_example.com",
        "password": "test_password",
        "password_confirmation": "wrong_pass",
    }

    # Invalid registration password
    response = client.post("/user/", data=data)
    assert response.status_code == 200

    user = db.session.scalar(
        select(User).where(User.email == data["email"])
    )
    assert user is None

    # Invalid registration email
    data["password_confirmation"] = "test_password"
    response = client.post("/user/", data=data)
    assert response.status_code == 200

    user = db.session.scalar(
        select(User).where(User.email == data["email"])
    )
    assert user is None

    # Valid registration
    data["email"] = "test@example.com"
    response = client.post("/user/", data=data)
    assert response.status_code == 302

    user = db.session.scalar(
        select(User).where(User.email == data["email"])
    )
    assert user is not None
    assert user.username == data["username"]
