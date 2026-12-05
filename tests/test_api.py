from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "docs" in response.json()


def test_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_item_crud():
    # create
    response = client.post(
        "/api/items",
        json={"name": "Coffee", "description": "Hot", "price": 2.5},
    )
    assert response.status_code == 201
    item_id = response.json()["id"]

    # read
    response = client.get(f"/api/items/{item_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Coffee"

    # update
    response = client.patch(f"/api/items/{item_id}", json={"price": 3.0})
    assert response.status_code == 200
    assert response.json()["price"] == 3.0
    assert response.json()["name"] == "Coffee"

    # list
    response = client.get("/api/items")
    assert response.status_code == 200
    assert any(i["id"] == item_id for i in response.json())

    # delete
    response = client.delete(f"/api/items/{item_id}")
    assert response.status_code == 204

    # gone
    response = client.get(f"/api/items/{item_id}")
    assert response.status_code == 404


def test_create_item_validation_error():
    response = client.post("/api/items", json={"name": "", "price": -1})
    assert response.status_code == 422
