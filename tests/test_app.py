from http import HTTPStatus

from fastapi.testclient import TestClient

from fast_zero.app import app

client = TestClient(app)


def test_read_root_deve_retornar_ok_e_ola_mundo():
    client = TestClient(app)  # ARRANGE (ORGANIZAÇAO)

    response = client.get('/')  # ACT (AÇÃO)

    assert response.status_code == HTTPStatus.OK  # ASSERT (AFIRMAÇÃO)
    assert response.json() == {'message': 'Hello World'}
