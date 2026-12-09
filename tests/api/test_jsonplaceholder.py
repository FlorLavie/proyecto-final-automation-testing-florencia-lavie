"""Pruebas de API sobre JSONPlaceholder (GET, POST, DELETE y encadenamiento)."""
import pytest

from utils.api_client import ApiClient

pytestmark = pytest.mark.api

POST_KEYS = {"userId", "id", "title", "body"}


@pytest.fixture
def api():
    return ApiClient()


def test_get_post(api):
    response = api.get("/posts/1")
    assert response.status_code == 200
    data = response.json()
    assert set(data.keys()) == POST_KEYS
    assert data["id"] == 1
    assert isinstance(data["title"], str) and data["title"]


def test_get_all_posts(api):
    response = api.get("/posts")
    assert response.status_code == 200
    posts = response.json()
    assert len(posts) == 100
    assert all(POST_KEYS <= set(p.keys()) for p in posts)


def test_get_post_not_found(api):
    """Escenario de error: recurso inexistente."""
    response = api.get("/posts/99999")
    assert response.status_code == 404
    assert response.json() == {}


def test_create_post(api):
    payload = {"title": "Proyecto final", "body": "Automation testing", "userId": 1}
    response = api.post("/posts", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 101
    for key, value in payload.items():
        assert data[key] == value


def test_delete_post(api):
    response = api.delete("/posts/1")
    assert response.status_code == 200
    assert response.json() == {}


def test_chained_post_then_author(api):
    """Encadenamiento: obtengo un post y con su userId consulto el autor."""
    post = api.get("/posts/1").json()
    user_response = api.get(f"/users/{post['userId']}")
    assert user_response.status_code == 200
    user = user_response.json()
    assert user["id"] == post["userId"]
    assert "@" in user["email"]
