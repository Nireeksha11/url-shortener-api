def test_signup_success(client):
    response = client.post(
        "/signup",
        json={"email": "test@example.com", "password": "testpass123"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "test@example.com"
    assert "password" not in data


def test_signup_duplicate_email_fails(client):
    client.post(
        "/signup",
        json={"email": "dupe@example.com", "password": "pass123"}
    )
    response = client.post(
        "/signup",
        json={"email": "dupe@example.com", "password": "differentpass"}
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "Email already exists"
