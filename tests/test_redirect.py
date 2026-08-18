def test_redirect_success(client, auth_headers):
    create_response = client.post(
        "/shorten",
        json={"original_url": "https://google.com"},
        headers=auth_headers
    )
    short_code = create_response.json()["short_code"]
    # By default, httpx's TestClient FOLLOWS redirects automatically,
    # which means response.status_code would show 200 (the final destination),
    # not the redirect itself. We want to inspect the redirect, so we
    # tell it not to follow.
    response = client.get(f"/{short_code}", follow_redirects=False)
    # RedirectResponse defaults to a 307 Temporary Redirect
    assert response.status_code == 307
    # The actual destination is in the Location header, not the body
    assert response.headers["location"] == "https://google.com"


def test_redirect_nonexistent_code_404s(client):
    response = client.get("/doesnotexist")
    assert response.status_code == 404


def test_redirect_increments_click_count(client, auth_headers):
    create_response = client.post(
        "/shorten",
        json={"original_url": "https://google.com"},
        headers=auth_headers
    )
    short_code = create_response.json()["short_code"]

    # Hit the redirect twice
    client.get(f"/{short_code}", follow_redirects=False)
    client.get(f"/{short_code}", follow_redirects=False)

    # Check via /mylinks that clicks actually incremented in the DB
    links_response = client.get("/mylinks", headers=auth_headers)
    data = links_response.json()
    assert data[0]["clicks"] == 2


