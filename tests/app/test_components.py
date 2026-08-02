from flask.testing import FlaskClient
from flask_login import current_user


def test_main(client: FlaskClient):
    # Not authorized request
    response = client.get("/")
    assert response.status_code == 302

    # Register and login
    data = {
        "username": "test_user",
        "first_name": "test_first_name",
        "last_name": "test_last_name",
        "email": "test@example.com",
        "password": "test_password",
        "password_confirmation": "test_password",
    }
    _ = client.post("/user/", data=data)
    assert current_user.is_authenticated

    # Authorized request
    response = client.get("/")
    assert response.status_code == 200
