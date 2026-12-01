from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_get_items_returns_the_list_as_json() -> None:
    response = client.get("/items")

    assert response.status_code == 200
    assert response.headers["content-type"] == "application/json"
    assert response.json() == [
        {"id": 1, "name": "Laptop"},
        {"id": 2, "name": "Monitor"},
        {"id": 3, "name": "Keyboard"},
    ]
