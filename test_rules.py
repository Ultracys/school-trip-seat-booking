import pytest

from rules import booking_status, can_book


LIMIT_CASES = [
    (20, 3, "booked"),  # TC1: booking is still open at the boundary
    (20, 2, "closed"),  # TC2: booking is closed just past the boundary
]

SPECIAL_CASES = [
    (False, 47, "held"),  # TC3: consent can still arrive before 48 hours
    (False, 48, "cancelled"),  # TC4: no consent at 48 hours cancels booking
]


@pytest.mark.parametrize("booked_seats, days_before_trip, expected", LIMIT_CASES)
def test_limits(booked_seats: int, days_before_trip: int, expected: str) -> None:
    assert can_book(booked_seats, days_before_trip) == expected


@pytest.mark.parametrize("has_consent, hours_since_booking, expected", SPECIAL_CASES)
def test_special_rule(has_consent: bool, hours_since_booking: int, expected: str) -> None:
    assert booking_status(has_consent, hours_since_booking) == expected
