from dataclasses import dataclass


@dataclass(frozen=True)
class Signup:
    attendee_id: str
    priority: bool = False


def allocate_seats(signups: list[Signup], capacity: int) -> dict[str, list[str]]:
    attendees = [signup.attendee_id for signup in signups]
    return {"confirmed": attendees[:capacity], "waitlisted": attendees[capacity:]}
