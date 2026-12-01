from dataclasses import dataclass

VALID_PRIORITIES = frozenset({"low", "medium", "high"})


class InvalidTicketError(ValueError):
    pass


@dataclass
class Ticket:
    id: int
    title: str
    priority: str


def _require_title(title: str) -> str:
    cleaned = title.strip()
    if not cleaned:
        raise InvalidTicketError("Ticket title must not be blank.")
    return cleaned


def _require_priority(priority: str) -> str:
    cleaned = priority.strip().lower()
    if cleaned not in VALID_PRIORITIES:
        raise InvalidTicketError(f"Unknown priority: {priority!r}")
    return cleaned


def create_ticket(ticket_id: int, title: str, priority: str = "medium") -> Ticket:
    return Ticket(
        id=ticket_id,
        title=_require_title(title),
        priority=_require_priority(priority),
    )


def change_priority(ticket: Ticket, priority: str) -> Ticket:
    ticket.priority = _require_priority(priority)
    return ticket


def main() -> None:
    ticket = create_ticket(1, "Fix login bug", "high")
    print(ticket)

    try:
        create_ticket(2, "   ", "low")
    except InvalidTicketError as error:
        print(f"Rejected invalid ticket: {error}")


if __name__ == "__main__":
    main()
