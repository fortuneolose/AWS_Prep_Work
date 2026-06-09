from aws_backend_prep.cache import (
    cache_booking,
    get_booking,
    make_booking_cache_key,
    sanitize_booking_request,
)


def sample_booking_request() -> dict:
    return {
        "booking_id": 67890,
        "user_id": 12345,
        "action": "book_flight",
        "timestamp": "2024-06-01T12:30:00Z",
        "flight_details": {
            "flight_number": "ABC123",
            "departure_time": "2024-06-15T08:00:00Z",
            "arrival_time": "2024-06-15T12:00:00Z",
            "payment_status": "paid",
        },
    }


def test_make_booking_cache_key_uses_stable_identifiers() -> None:
    assert make_booking_cache_key(sample_booking_request()) == (12345, "ABC123")


def test_sanitize_booking_request_removes_key_fields_without_mutating_original() -> None:
    request = sample_booking_request()

    sanitized = sanitize_booking_request(request)

    assert "user_id" not in sanitized
    assert "flight_number" not in sanitized["flight_details"]
    assert request["user_id"] == 12345
    assert request["flight_details"]["flight_number"] == "ABC123"
    assert sanitized["flight_details"] is not request["flight_details"]


def test_cache_booking_stores_sanitized_payload_by_cache_key() -> None:
    cache = {}

    cache_booking(cache, sample_booking_request())

    assert cache[(12345, "ABC123")] == {
        "booking_id": 67890,
        "action": "book_flight",
        "timestamp": "2024-06-01T12:30:00Z",
        "flight_details": {
            "departure_time": "2024-06-15T08:00:00Z",
            "arrival_time": "2024-06-15T12:00:00Z",
            "payment_status": "paid",
        },
    }


def test_get_booking_returns_cached_booking_or_none() -> None:
    cache = {}
    cache_booking(cache, sample_booking_request())

    assert get_booking(cache, 12345, "ABC123") == cache[(12345, "ABC123")]
    assert get_booking(cache, 12345, "MISSING") is None
