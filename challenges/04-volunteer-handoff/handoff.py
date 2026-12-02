from dataclasses import dataclass


@dataclass(frozen=True)
class Station:
    name: str
    volunteers: int
    required_volunteers: int
    supplies_ready: bool
    pickup_from: str | None = None


def render_board(stations: list[Station]) -> str:
    lines = []
    for station in stations:
        if station.volunteers < station.required_volunteers:
            status = "needs volunteers"
        elif not station.supplies_ready:
            status = "needs supplies"
        else:
            status = "ready"
        lines.append(f"{station.name}: {status}")
    return "\n".join(lines)


def render_digest(stations: list[Station]) -> list[tuple[str, str]]:
    entries = []
    for station in stations:
        if station.volunteers < station.required_volunteers:
            status = "needs volunteers"
        elif not station.supplies_ready:
            status = "needs supplies"
        else:
            status = "ready"
        entries.append((station.name, status))
    return entries
