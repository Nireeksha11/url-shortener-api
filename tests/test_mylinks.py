def test_mylinks_auth_req(client):
    response=client.get("/mylinks")
    assert response.status_code==401


def test_mylinks_success(client, auth_headers):
    client.post(
        "/shorten",
        json={"original_url": "https://google.com"},
        headers=auth_headers
    )

    response = client.get("/mylinks", headers=auth_headers)
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 1
    assert data[0]["original_url"] == "https://google.com"
    assert len(data[0]["short_code"]) == 6
    assert data[0]["clicks"] == 0