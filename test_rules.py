import pytest

from rules import booking_status, can_book


LIMIT_CASES = [
    (20, 10, "booked"),  # example: normal booking
    # add TC1 and TC2 here
]

SPECIAL_CASES = [
    (True, 5, "confirmed"),  # example: consent given
    # add TC3 and TC4 here
]


@pytest.mark.parametrize("booked_seats, days_before_trip, expected", LIMIT_CASES)
def test_limits(booked_seats: int, days_before_trip: int, expected: str) -> None:
    assert can_book(booked_seats, days_before_trip) == expected


@pytest.mark.parametrize("has_consent, hours_since_booking, expected", SPECIAL_CASES)
def test_special_rule(has_consent: bool, hours_since_booking: int, expected: str) -> None:
    assert booking_status(has_consent, hours_since_booking) == expected
