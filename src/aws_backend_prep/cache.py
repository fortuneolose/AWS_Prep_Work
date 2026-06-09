from __future__ import annotations

from copy import deepcopy
from typing import Any

BookingRequest = dict[str, Any]
CacheKey = tuple[int, str]
BookingCache = dict[CacheKey, BookingRequest]


def make_booking_cache_key(request: BookingRequest) -> CacheKey:
    """Build a stable cache key from the request fields used for lookup."""
    flight_details = request["flight_details"]
    if not isinstance(flight_details, dict):
        raise TypeError("flight_details must be a dictionary")

    return (request["user_id"], flight_details["flight_number"])


def sanitize_booking_request(request: BookingRequest) -> BookingRequest:
    """Return a cache-safe copy without fields already represented in the key."""
    sanitized_request = deepcopy(request)
    sanitized_request.pop("user_id", None)

    flight_details = sanitized_request.get("flight_details")
    if isinstance(flight_details, dict):
        flight_details.pop("flight_number", None)

    return sanitized_request


def cache_booking(cache: BookingCache, request: BookingRequest) -> None:
    """Store a sanitized booking request under its stable cache key."""
    cache[make_booking_cache_key(request)] = sanitize_booking_request(request)


def get_booking(
    cache: BookingCache,
    user_id: int,
    flight_number: str,
) -> BookingRequest | None:
    """Retrieve a cached booking by the same key shape used for writes."""
    return cache.get((user_id, flight_number))


def build_sample_booking_request() -> BookingRequest:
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


def main() -> None:
    flight_cache: BookingCache = {}
    cache_booking(flight_cache, build_sample_booking_request())
    print(flight_cache)


if __name__ == "__main__":
    main()
