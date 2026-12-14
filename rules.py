"""Business rules for booking a seat on a school trip."""

BUS_SEATS = 45
BOOKING_CLOSES_DAYS_BEFORE = 3
CONSENT_HOLD_HOURS = 48


def can_book(booked_seats: int, days_before_trip: int) -> str:
    """Return the result of a student's booking attempt."""
    if days_before_trip < BOOKING_CLOSES_DAYS_BEFORE:
        return "closed"
    if booked_seats >= BUS_SEATS:
        return "waiting_list"
    return "booked"


def booking_status(has_consent: bool, hours_since_booking: int) -> str:
    """Return the status of a booking based on parental consent."""
    if has_consent:
        return "confirmed"
    if hours_since_booking < CONSENT_HOLD_HOURS:
        return "held"
    return "cancelled"
