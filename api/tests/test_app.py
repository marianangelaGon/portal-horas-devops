from app import app


def test_health_endpoint():
    client = app.test_client()
    response = client.get("/api/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"
    assert "service" in data
    assert "version" in data


def test_appointments_endpoint():
    client = app.test_client()
    response = client.get("/api/appointments")
    assert response.status_code == 200
    data = response.get_json()
    assert data["total"] == len(data["appointments"])
    assert data["total"] >= 1
    for item in data["appointments"]:
        assert "id" in item
        assert "specialty" in item
        assert "slot" in item
        assert "rut" not in item  # Garantía de ausencia de datos personales


def test_not_found_endpoint():
    client = app.test_client()
    response = client.get("/api/ruta-inexistente")
    assert response.status_code == 404