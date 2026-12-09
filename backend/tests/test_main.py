
from fastapi.testclient import TestClient
from app.main import app
from unittest.mock import Mock, patch

client = TestClient(app)

connection_mock = Mock()
cursor_mock = Mock()

connection_mock.cursor.return_value = cursor_mock


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert "message" in response.json()


def test_create_user_with_invalid_data():
    data = {
        "name": "",
        "email": "email@test.com",
        "phone": "+491234567003",
        "address": "Example Street, 123",
        "password": "TestPassword123"
    }

    response = client.post("/users/", json=data)

    assert response.status_code == 422


def test_create_user_with_invalid_email():
    data = {
        "name": "Test User",
        "email": "",
        "phone": "+4915123456789",
        "address": "Example Street, 123",
        "password": "TestPassword123"
    }

    response = client.post("/users/", json=data)

    assert response.status_code == 422


def test_create_user_with_invalid_phone():
    data = {
        "name": "Test User",
        "email": "email123@test.com",
        "phone": "+5515123456789",
        "address": "Example Street, 123",
        "password": "TestPassword123"
    }

    response = client.post("/users/", json=data)

    assert response.status_code == 422


def test_create_user_with_invalid_password():
    data = {
  "name": "Rafa Bastos",
  "email": "rafa_test@test.com",
  "phone": "+49154789615412",
  "address": "Friedrich test 123",
  "password": "5"
}

    response = client.post("/users/", json=data)
    print(response.json())

    assert response.status_code == 422
    assert any(
    error["loc"] == ["body", "password"]
    for error in response.json()["detail"]
)    


def test_duplicate_email():
    data = {
        "name": "Test User",
        "email": "email123@test.com",
        "phone": "+49567787103",
        "address": "Example Street, 123",
        "password": "TestPassword123"
    }

    with patch("app.routes.user.conectar", return_value=connection_mock):
        cursor_mock.execute.side_effect = __import__(
            "psycopg.errors", fromlist=["UniqueViolation"]
        ).UniqueViolation("Duplicate email")

        response = client.post("/users/", json=data)

    cursor_mock.execute.side_effect = None

    assert response.status_code == 409


def test_empty_phone():
    data = {
        "name": "Test User",
        "email": "email@test.com",
        "phone": "",
        "address": "Example Street, 123",
        "password": "TestPassword123"
    }

    response = client.post("/users/", json=data)

    assert response.status_code == 422


def test_create_user_successfully():
    data = {
        "name": "Test User",
        "email": "email@test.com",
        "phone": "+4915123456789",
        "address": "Example Street, 123",
        "password": "TestPassword123"
    }

    cursor_mock.reset_mock()

    with patch("app.routes.user.conectar", return_value=connection_mock):
        response = client.post("/users/", json=data)

    assert response.status_code == 201
    assert response.json()["message"] == "User created successfully."

    connection_mock.commit.assert_called_once()
    cursor_mock.execute.assert_called_once()


def test_get_user_by_id():
    cursor_mock.reset_mock()
    cursor_mock.fetchone.return_value = (
        1,
        "Test User",
        "email@test.com",
        "+4915123456789"
    )

    with patch("app.routes.user.conectar", return_value=connection_mock):
        response = client.get("/users/1")

    assert response.status_code == 200
    assert response.json()["id"] == 1
    assert response.json()["name"] == "Test User"


def test_get_user_not_found():
    cursor_mock.reset_mock()
    cursor_mock.fetchone.return_value = None

    with patch("app.routes.user.conectar", return_value=connection_mock):
        response = client.get("/users/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "User not found."


def test_list_users():
    cursor_mock.reset_mock()
    cursor_mock.fetchall.return_value = [
        (1, "Test User", "email@test.com", "+4915123456789"),
        (2, "Test User 2", "email2@test.com", "+4915123456790")
    ]

    with patch("app.routes.user.conectar", return_value=connection_mock):
        response = client.get("/users/")

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_update_user():
    cursor_mock.reset_mock()
    connection_mock.reset_mock()
    cursor_mock.fetchone.return_value = (1,)

    data = {
        "name": "Updated User",
        "email": "updated@test.com",
        "phone": "+4915123456789",
        "address": "Example Street, 123",
        "password": "TestPassword123"
    }

    with patch("app.routes.user.conectar", return_value=connection_mock):
        response = client.put("/users/1", json=data)

    assert response.status_code == 200
    assert response.json()["message"] == "User updated successfully."
    assert cursor_mock.execute.call_count == 1


def test_update_user_not_found():
    cursor_mock.reset_mock()
    connection_mock.reset_mock()
    cursor_mock.fetchone.return_value = None

    data = {
        "name": "Updated User",
        "email": "updated@test.com",
        "phone": "+4915123456789",
        "address": "Example Street, 123",
        "password": "TestPassword123"
    }

    with patch("app.routes.user.conectar", return_value=connection_mock):
        response = client.put("/users/999", json=data)

    assert response.status_code == 404
    assert response.json()["detail"] == "User not found."


def test_delete_user():
    cursor_mock.reset_mock()
    connection_mock.reset_mock()
    cursor_mock.fetchone.return_value = (1,)

    with patch("app.routes.user.conectar", return_value=connection_mock):
        response = client.delete("/users/1")

    assert response.status_code == 200
    assert response.json()["message"] == "User deleted successfully."

    cursor_mock.execute.assert_called_once_with(
        "DELETE FROM users WHERE id = %s RETURNING id",
        (1,)
    )


def test_delete_user_not_found():
    cursor_mock.reset_mock()
    connection_mock.reset_mock()
    cursor_mock.fetchone.return_value = None

    with patch("app.routes.user.conectar", return_value=connection_mock):
        response = client.delete("/users/99")

    assert response.status_code == 404
    assert response.json()["detail"] == "User not found."


def test_delete_user_error():
    cursor_mock.reset_mock()
    connection_mock.reset_mock()
    cursor_mock.execute.side_effect = Exception("Database error")

    with patch("app.routes.user.conectar", return_value=connection_mock):
        response = client.delete("/users/1")

    assert response.status_code == 500
    assert response.json()["detail"] == "Error deleting user."
    connection_mock.rollback.assert_called_once()

    cursor_mock.execute.side_effect = None


def test_create_user_with_invalid_name():
    data = {
        "name": "Maria123",
        "email": "maria@test.com",
        "phone": "+4915123456789",
        "address": "Example Street, 123",
        "password": "TestPassword123"
    }

    response = client.post("/users/", json=data)

    assert response.status_code == 422


def test_create_user_with_invalid_address():
    data = {
        "name": "Maria Silva",
        "email": "maria@test.com",
        "phone": "+4915123456789",
        "address": "Street @#$",
        "password": "TestPassword123"
    }

    response = client.post("/users/", json=data)

    assert response.status_code == 422


