def test_shorten_url_req_auth(client):
    response=client.post("/shorten",json={"original_url":"https://google.com"})
    assert response.status_code==401

def test_shorten_url_success(client,auth_headers):
    response=client.post("/shorten",
                         json={"original_url":"https://google.com"},
                         headers=auth_headers)
    assert response.status_code==201    
    data=response.json()
    assert data["original_url"]=="https://google.com"
    assert len(data["short_code"])==6
    assert data["clicks"]==0