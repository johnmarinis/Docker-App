from app import app
from views import *
from prime import slow_prime

def test_healthcheck():

    with app.test_client() as test_client:
        response = test_client.get('/healthcheck')
        assert response.status_code == 200
        assert b"OK" in response.data

def test_index():

    with app.test_client() as test_client:
        response = test_client.get('/')
        assert response.status_code == 200
        assert b"Hello World!" in response.data

def test_slow_prime():

    assert slow_prime(10000018) == False
    assert slow_prime(10000019) == True