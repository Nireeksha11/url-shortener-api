def test_delete_requires_auth(client):
    response = client.delete("/somecode")
    assert response.status_code == 401


def test_delete_success(client, auth_headers):
    create_response = client.post(
        "/shorten",
        json={"original_url": "https://google.com"},
        headers=auth_headers
    )
    short_code = create_response.json()["short_code"]

    response = client.delete(f"/{short_code}", headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["message"] == "URL deleted"

    # Confirm it's actually gone - not just a 200 with no real effect
    links_response = client.get("/mylinks", headers=auth_headers)
    assert links_response.json() == []

def test_delete_only_removes_target_link(client, auth_headers):
    r1 = client.post("/shorten", json={"original_url": "https://google.com"}, headers=auth_headers)
    r2 = client.post("/shorten", json={"original_url": "https://github.com"}, headers=auth_headers)

    code_to_delete = r1.json()["short_code"]
    remaining_code = r2.json()["short_code"]

    client.delete(f"/{code_to_delete}", headers=auth_headers)

    links_response = client.get("/mylinks", headers=auth_headers)
    data = links_response.json()

    assert len(data) == 1
    assert data[0]["short_code"] == remaining_code


def test_delete_nonexistent_code_404s(client, auth_headers):
    response = client.delete("/doesnotexist", headers=auth_headers)
    assert response.status_code == 404


def test_delete_someone_elses_link_404s(client, auth_headers):
    client.post(
        "/signup",
        json={"email": "other@example.com", "password": "pass123"}
    )
    login_response = client.post(
        "/login",
        data={"username": "other@example.com", "password": "pass123"}
    )
    other_token = login_response.json()["access_token"]
    other_headers = {"Authorization": f"Bearer {other_token}"}

    create_response = client.post(
        "/shorten",
        json={"original_url": "https://google.com"},
        headers=other_headers
    )
    short_code = create_response.json()["short_code"]

    response = client.delete(f"/{short_code}", headers=auth_headers)

    assert response.status_code == 404
    assert response.json()["detail"] == "URL not found or not yours"