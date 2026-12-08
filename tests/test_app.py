from app.main import create_app


def test_home_returns_project_details():
    client = create_app().test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert response.json["status"] == "running"
    assert response.json["project"] == "End-to-End DevOps Automation Platform"


def test_health_endpoint():
    response = create_app().test_client().get("/health")
    assert response.status_code == 200
    assert response.json == {"status": "healthy"}


def test_ready_endpoint():
    response = create_app().test_client().get("/ready")
    assert response.status_code == 200
    assert response.json["status"] == "ready"


def test_unknown_route_returns_404():
    response = create_app().test_client().get("/missing")
    assert response.status_code == 404
