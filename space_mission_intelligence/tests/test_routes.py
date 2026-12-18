def test_dashboard_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Mission intelligence" in response.data

def test_mission_explorer_loads(client):
    response = client.get("/missions/")
    assert response.status_code == 200
    assert b"Test Mission" in response.data

def test_mission_detail(client):
    response = client.get("/missions/1")
    assert response.status_code == 200
    assert b"Test Mission" in response.data

def test_unknown_mission_returns_404(client):
    response = client.get("/missions/999")
    assert response.status_code == 404

def test_analysis_loads(client):
    assert client.get("/analysis/").status_code == 200

def test_opportunity_screening_loads(client):
    assert client.get("/opportunities/").status_code == 200

def test_csv_export(client):
    response = client.get("/missions/export.csv")
    assert response.status_code == 200
    assert b"mission_name" in response.data
