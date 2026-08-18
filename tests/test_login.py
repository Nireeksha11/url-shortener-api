def test_login_success(client):
    client.post("/signup", 
                json={"email": "dupe@example.com", "password": "qwerty"})
    response = client.post(
        "/login",
        data={"username": "dupe@example.com", "password": "qwerty"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"]=="bearer"