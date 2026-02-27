def test_create_user(client):
    response = client.post(
        "/users/",
        json={"login": "newuser", "password": "newpass"}
    )
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    assert data["login"] == "newuser"
    assert "password" not in data

def test_get_user(client, test_user):
    user_id = test_user["id"]
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == user_id
    assert data["login"] == "testuser"

def test_duplicate_user(client, test_user):
    response = client.post(
        "/users/",
        json={"login": "testuser", "password": "anotherpass"}
    )
    assert response.status_code == 400
    assert "already registered" in response.json()["detail"]
