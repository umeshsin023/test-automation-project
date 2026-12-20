import pytest

pytestmark = pytest.mark.api


def test_create_booking_returns_id_and_data(api, auth_token, booking_payload):
    response = api.create_booking(booking_payload)
    assert response.status_code == 200
    body = response.json()
    assert isinstance(body["bookingid"], int)
    assert body["booking"] == booking_payload
    api.delete_booking(body["bookingid"], auth_token)  # clean up


def test_get_booking_matches_created_data(api, created_booking, booking_payload):
    response = api.get_booking(created_booking)
    assert response.status_code == 200
    assert response.json() == booking_payload


def test_update_booking(api, auth_token, created_booking, booking_payload):
    updated = {**booking_payload, "firstname": "Janet", "totalprice": 200}
    response = api.update_booking(created_booking, updated, auth_token)
    assert response.status_code == 200
    assert response.json()["firstname"] == "Janet"
    assert api.get_booking(created_booking).json()["totalprice"] == 200


def test_update_without_valid_token_is_forbidden(api, created_booking, booking_payload):
    response = api.update_booking(created_booking, booking_payload, token="invalid")
    assert response.status_code == 403


def test_delete_booking(api, auth_token, booking_payload):
    booking_id = api.create_booking(booking_payload).json()["bookingid"]
    response = api.delete_booking(booking_id, auth_token)
    assert response.status_code == 201  # restful-booker returns 201 on delete
    assert api.get_booking(booking_id).status_code == 404


def test_get_nonexistent_booking_returns_404(api):
    assert api.get_booking(999999999).status_code == 404
