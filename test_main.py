from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_api_funcionando():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "mensagem": "API funcionando com Docker!"
    }