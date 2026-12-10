from datetime import date, timedelta
from uuid import uuid4

import pytest
import requests


class BookingApi:
    BASE_URL = 'https://restful-booker.herokuapp.com'

    def __init__(self):
        self.headers = {'Accept': 'application/json'}

    def _request(self, method, path, **kwargs):
        return requests.request(
            method,
            f'{self.BASE_URL}{path}',
            headers=self.headers,
            timeout=30,
            **kwargs,
        )

    def create_token(self):
        return self._request('POST', '/auth', json={
            'username': 'admin',
            'password': 'password123',
        })

    def create_booking(self, data):
        return self._request('POST', '/booking', json=data)

    def get_booking(self, booking_id):
        return self._request('GET', f'/booking/{booking_id}')

    def update_booking(self, booking_id, data, token=None):
        cookies = {'token': token} if token else {}
        return self._request(
            'PATCH', f'/booking/{booking_id}', json=data, cookies=cookies
        )

    def delete_booking(self, booking_id, token):
        return self._request(
            'DELETE', f'/booking/{booking_id}', cookies={'token': token}
        )

@pytest.fixture(scope='session')
def api():
    return BookingApi()


@pytest.fixture(scope='session')
def token(api):
    response = api.create_token()
    assert response.status_code == 200, response.text
    token = response.json().get('token')
    assert token, response.text
    return token


@pytest.fixture
def booking(api, token):
    data = {
        'firstname': 'Kris',
        'lastname': f'QA-{uuid4().hex[:12]}',
        'totalprice': 150,
        'depositpaid': True,
        'bookingdates': {
            'checkin': (date.today() + timedelta(days=7)).isoformat(),
            'checkout': (date.today() + timedelta(days=10)).isoformat(),
        },
        'additionalneeds': 'Breakfast',
    }

    response = api.create_booking(data)
    assert response.status_code == 200, response.text
    result = response.json()
    booking_id = result['bookingid']
    assert isinstance(booking_id, int)

    yield booking_id, data, result


    current = api.get_booking(booking_id)
    if current.status_code == 200 and current.json().get('lastname') == data['lastname']:
        deleted = api.delete_booking(booking_id, token)
        assert deleted.status_code == 201, deleted.text
    else:
        assert current.status_code in (200, 404), current.text


def test_create_booking(booking):
    booking_id, data, result = booking
    assert booking_id > 0
    assert result['booking'] == data


def test_get_booking(api, booking):
    booking_id, data, _ = booking
    response = api.get_booking(booking_id)
    assert response.status_code == 200, response.text
    assert response.json() == data


def test_partial_update_booking(api, token, booking):
    booking_id, data, _ = booking
    changes = {'firstname': 'Christian', 'totalprice': 200}
    expected = {**data, **changes}

    response = api.update_booking(booking_id, changes, token)
    assert response.status_code == 200, response.text
    assert response.json() == expected

    response = api.get_booking(booking_id)
    assert response.status_code == 200, response.text
    assert response.json() == expected


def test_partial_update_without_token(api, booking):
    booking_id, data, _ = booking
    response = api.update_booking(booking_id, {'totalprice': 999})
    assert response.status_code == 403, response.text

    response = api.get_booking(booking_id)
    assert response.status_code == 200, response.text
    assert response.json() == data
