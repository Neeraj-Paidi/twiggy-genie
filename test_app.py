import pytest
import main
from fastapi.testclient import TestClient

client = TestClient(main.app)


@pytest.fixture(autouse=True)
def reset_cart():
    main.cart.clear()
    main.pending_order = None
    yield
    main.cart.clear()
    main.pending_order = None


def chat(message):
    return client.post(
        "/chat", params={"message": message}
    )


def test_server():
    assert client.get("/").status_code == 200


def test_empty_cart():
    assert chat("show my cart").json()["items"] == []


def test_add_item():
    assert chat("add 1 D0522 to my cart").status_code == 200
    assert chat("show my cart").json()["total"] == 92


def test_remove_item():
    chat("add 1 D0522 to my cart")
    assert chat("remove 1 D0522 from my cart").status_code == 200
    assert chat("show my cart").json()["items"] == []


def test_invalid_quantity():
    assert chat("add 0 D0522 to my cart").status_code == 400


def test_invalid_dish():
    assert chat("add 1 D99999 to my cart").status_code == 404


def test_confirm_without_placing():
    chat("add 1 D0522 to my cart")
    assert chat("confirm my order").status_code == 400


def test_order_success():
    chat("add 1 D0522 to my cart")
    assert chat("place my order").status_code == 200
    assert chat("confirm my order").status_code == 200
    assert chat("show my cart").json()["items"] == []


def test_cart_changed():
    chat("add 1 D0522 to my cart")
    chat("place my order")
    chat("add 1 D0522 to my cart")
    assert chat("confirm my order").status_code == 400