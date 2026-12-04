import requests

from utils.helpers import API_URL
from utils.logger import get_logger

log = get_logger("test_api")

TIMEOUT_API = 10


def test_get_post_existente():
    log.info("GET /posts/1")
    respuesta = requests.get(f"{API_URL}/posts/1", timeout=TIMEOUT_API)
    log.info(f"Respuesta: status {respuesta.status_code}")

    assert respuesta.status_code == 200
    datos = respuesta.json()
    for campo in ("userId", "id", "title", "body"):
        assert campo in datos, f"Falta el campo '{campo}' en la respuesta"
    assert datos["id"] == 1
    assert isinstance(datos["title"], str) and datos["title"] != ""


def test_get_post_inexistente():
    log.info("GET /posts/99999 (recurso inexistente)")
    respuesta = requests.get(f"{API_URL}/posts/99999", timeout=TIMEOUT_API)
    log.info(f"Respuesta: status {respuesta.status_code}")

    assert respuesta.status_code == 404


def test_post_crear_post():
    nuevo = {"title": "Post de prueba", "body": "Contenido de prueba", "userId": 1}
    log.info(f"POST /posts con datos: {nuevo}")
    respuesta = requests.post(f"{API_URL}/posts", json=nuevo, timeout=TIMEOUT_API)
    log.info(f"Respuesta: status {respuesta.status_code}")

    assert respuesta.status_code == 201
    datos = respuesta.json()
    assert datos["title"] == nuevo["title"]
    assert datos["body"] == nuevo["body"]
    assert datos["userId"] == nuevo["userId"]
    assert "id" in datos


def test_delete_post():
    log.info("DELETE /posts/1")
    respuesta = requests.delete(f"{API_URL}/posts/1", timeout=TIMEOUT_API)
    log.info(f"Respuesta: status {respuesta.status_code}")

    assert respuesta.status_code == 200


def test_encadenado_usuario_y_sus_posts():
    """Opcional de la consigna: una petición usa el resultado de la anterior."""
    log.info("GET /users/1")
    usuario = requests.get(f"{API_URL}/users/1", timeout=TIMEOUT_API).json()

    log.info(f"GET /posts?userId={usuario['id']} (dato tomado de la petición anterior)")
    respuesta = requests.get(
        f"{API_URL}/posts", params={"userId": usuario["id"]}, timeout=TIMEOUT_API
    )
    log.info(f"Respuesta: status {respuesta.status_code}")

    assert respuesta.status_code == 200
    posts = respuesta.json()
    assert len(posts) > 0
    assert all(post["userId"] == usuario["id"] for post in posts)