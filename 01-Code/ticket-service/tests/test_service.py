"""Ticket service rules, exercised with a fixed clock and an injected store."""

from datetime import datetime, timedelta

import pytest
from conftest import FakeClock, make_ticket

from ticket_service.errors import InvalidTransition, TicketNotFound, ValidationError
from ticket_service.models import Priority, Status
from ticket_service.repository import InMemoryTicketRepository
from ticket_service.service import ALLOWED_TRANSITIONS, TicketService


def test_create_ticket_sets_defaults(
    service: TicketService,
    repository: InMemoryTicketRepository,
    clock: FakeClock,
    now: datetime,
) -> None:
    ticket = service.create_ticket("Fix login", "Description")

    assert clock.calls == 1
    assert ticket.status is Status.OPEN
    assert ticket.priority is Priority.MEDIUM
    assert ticket.title == "Fix login"
    assert ticket.description == "Description"
    assert ticket.id
    assert ticket.created_at == ticket.updated_at == now
    assert repository.get(ticket.id) == ticket


@pytest.mark.parametrize("priority", [Priority.HIGH, "high"])
def test_create_ticket_uses_provided_priority(
    service: TicketService, priority: Priority | str
) -> None:
    assert service.create_ticket("Fix login", "", priority).priority is Priority.HIGH


@pytest.mark.parametrize("title", ["", " ", "\n\t", "\u200b", "\ufeff", "\u200d"])
def test_create_ticket_rejects_blank_title(
    service: TicketService,
    repository: InMemoryTicketRepository,
    clock: FakeClock,
    title: str,
) -> None:
    with pytest.raises(ValidationError):
        service.create_ticket(title, "Description")

    assert repository.list_all() == []
    assert clock.calls == 0


def test_create_ticket_rejects_unknown_priority(
    service: TicketService,
    repository: InMemoryTicketRepository,
    clock: FakeClock,
) -> None:
    with pytest.raises(ValidationError):
        service.create_ticket("Fix login", "", "urgent")

    assert repository.list_all() == []
    assert clock.calls == 0


def test_create_ticket_is_persisted(
    service: TicketService, repository: InMemoryTicketRepository
) -> None:
    ticket = service.create_ticket("Fix login", "Description", Priority.LOW)

    assert service.get_ticket(ticket.id) is ticket
    assert repository.list_all() == [ticket]


def test_get_ticket_returns_existing_ticket(
    repository: InMemoryTicketRepository, service: TicketService, now: datetime
) -> None:
    ticket = make_ticket("t-1", now, title="Existing")
    repository.add(ticket)

    found = service.get_ticket("t-1")

    assert found is ticket
    assert found.title == "Existing"
    assert found.created_at == now


def test_get_ticket_missing_raises_ticket_not_found(service: TicketService) -> None:
    with pytest.raises(TicketNotFound) as exc_info:
        service.get_ticket("missing")

    assert exc_info.value.ticket_id == "missing"


def test_list_tickets_empty(service: TicketService) -> None:
    assert service.list_tickets() == []


def test_list_tickets_preserves_creation_order(service: TicketService) -> None:
    created = [service.create_ticket(f"Ticket {index}", "") for index in range(3)]

    assert service.list_tickets() == created


@pytest.mark.parametrize(
    ("status", "expected_id"),
    [
        (Status.OPEN, "open"),
        (Status.IN_PROGRESS, "progress"),
        (Status.RESOLVED, "resolved"),
        (Status.CLOSED, "closed"),
    ],
)
def test_filter_by_status(
    repository: InMemoryTicketRepository,
    service: TicketService,
    now: datetime,
    status: Status,
    expected_id: str,
) -> None:
    for ticket_id, ticket_status in [
        ("open", Status.OPEN),
        ("progress", Status.IN_PROGRESS),
        ("resolved", Status.RESOLVED),
        ("closed", Status.CLOSED),
    ]:
        repository.add(make_ticket(ticket_id, now, status=ticket_status))

    assert [ticket.id for ticket in service.filter_tickets(status=status)] == [expected_id]


@pytest.mark.parametrize(
    ("priority", "expected_id"),
    [
        (Priority.LOW, "low"),
        (Priority.MEDIUM, "medium"),
        (Priority.HIGH, "high"),
    ],
)
def test_filter_by_priority(
    repository: InMemoryTicketRepository,
    service: TicketService,
    now: datetime,
    priority: Priority,
    expected_id: str,
) -> None:
    for ticket_id, ticket_priority in [
        ("low", Priority.LOW),
        ("medium", Priority.MEDIUM),
        ("high", Priority.HIGH),
    ]:
        repository.add(make_ticket(ticket_id, now, priority=ticket_priority))

    assert [ticket.id for ticket in service.filter_tickets(priority=priority)] == [expected_id]


def test_filter_by_status_and_priority(
    repository: InMemoryTicketRepository, service: TicketService, now: datetime
) -> None:
    tickets = [
        make_ticket("open-high", now, status=Status.OPEN, priority=Priority.HIGH),
        make_ticket("open-low", now, status=Status.OPEN, priority=Priority.LOW),
        make_ticket("closed-high", now, status=Status.CLOSED, priority=Priority.HIGH),
        make_ticket("closed-low", now, status=Status.CLOSED, priority=Priority.LOW),
    ]
    for ticket in tickets:
        repository.add(ticket)

    assert [
        ticket.id
        for ticket in service.filter_tickets(status=Status.OPEN, priority=Priority.HIGH)
    ] == ["open-high"]
    assert service.filter_tickets(status=Status.OPEN, priority=Priority.LOW) == [tickets[1]]
    assert service.filter_tickets(status=Status.CLOSED, priority=Priority.HIGH) == [tickets[2]]
    assert service.filter_tickets(status=Status.CLOSED, priority=Priority.LOW) == [tickets[3]]


def test_filter_without_criteria_returns_all(
    repository: InMemoryTicketRepository, service: TicketService, now: datetime
) -> None:
    tickets = [
        make_ticket("t-1", now, status=Status.OPEN, priority=Priority.LOW),
        make_ticket("t-2", now, status=Status.CLOSED, priority=Priority.HIGH),
    ]
    for ticket in tickets:
        repository.add(ticket)

    assert service.filter_tickets() == tickets


@pytest.mark.parametrize(
    "filters",
    [{"status": "unknown"}, {"priority": "unknown"}],
)
def test_filter_rejects_unknown_status_or_priority(
    service: TicketService, filters: dict[str, str]
) -> None:
    with pytest.raises(ValidationError):
        service.filter_tickets(**filters)


def test_filter_accepts_valid_status_and_priority_strings(
    repository: InMemoryTicketRepository, service: TicketService, now: datetime
) -> None:
    match = make_ticket("match", now, status=Status.OPEN, priority=Priority.HIGH)
    other = make_ticket("other", now, status=Status.CLOSED, priority=Priority.LOW)
    repository.add(match)
    repository.add(other)

    assert service.filter_tickets(status="open") == [match]
    assert service.filter_tickets(priority="high") == [match]
    assert service.filter_tickets(status="open", priority="high") == [match]


@pytest.mark.parametrize(
    ("current", "target"),
    [
        (Status.OPEN, Status.IN_PROGRESS),
        (Status.OPEN, Status.CLOSED),
        (Status.IN_PROGRESS, Status.OPEN),
        (Status.IN_PROGRESS, Status.RESOLVED),
        (Status.RESOLVED, Status.IN_PROGRESS),
        (Status.RESOLVED, Status.CLOSED),
    ],
)
def test_update_status_allows_all_valid_transitions(
    repository: InMemoryTicketRepository,
    service: TicketService,
    clock: FakeClock,
    now: datetime,
    current: Status,
    target: Status,
) -> None:
    ticket = make_ticket("t-1", now, status=current)
    repository.add(ticket)

    updated = service.update_status(ticket.id, target)

    assert updated.status is target
    assert updated is not ticket
    assert updated.created_at == ticket.created_at
    assert repository.get(ticket.id) == updated
    assert clock.calls == 1


@pytest.mark.parametrize(
    ("current", "target"),
    [
        (Status.OPEN, Status.OPEN),
        (Status.OPEN, Status.RESOLVED),
        (Status.IN_PROGRESS, Status.IN_PROGRESS),
        (Status.IN_PROGRESS, Status.CLOSED),
        (Status.RESOLVED, Status.RESOLVED),
        (Status.RESOLVED, Status.OPEN),
        (Status.CLOSED, Status.CLOSED),
        (Status.CLOSED, Status.OPEN),
        (Status.CLOSED, Status.IN_PROGRESS),
        (Status.CLOSED, Status.RESOLVED),
    ],
)
def test_update_status_rejects_disallowed_transitions(
    repository: InMemoryTicketRepository,
    service: TicketService,
    clock: FakeClock,
    now: datetime,
    current: Status,
    target: Status,
) -> None:
    ticket = make_ticket("t-1", now, status=current)
    repository.add(ticket)

    with pytest.raises(InvalidTransition) as exc_info:
        service.update_status(ticket.id, target)

    assert exc_info.value.current is current
    assert exc_info.value.target is target
    assert repository.get(ticket.id) is ticket
    assert clock.calls == 0


def test_update_status_missing_ticket_raises_ticket_not_found(
    service: TicketService, clock: FakeClock
) -> None:
    with pytest.raises(TicketNotFound) as exc_info:
        service.update_status("missing", Status.OPEN)

    assert exc_info.value.ticket_id == "missing"
    assert clock.calls == 0


def test_update_status_missing_ticket_with_invalid_status_raises_not_found(
    service: TicketService, clock: FakeClock
) -> None:
    with pytest.raises(TicketNotFound) as exc_info:
        service.update_status("missing", "bogus")

    assert exc_info.value.ticket_id == "missing"
    assert clock.calls == 0


def test_update_status_rejects_unknown_status(
    repository: InMemoryTicketRepository,
    service: TicketService,
    clock: FakeClock,
    now: datetime,
) -> None:
    ticket = make_ticket("t-1", now)
    repository.add(ticket)

    with pytest.raises(ValidationError):
        service.update_status(ticket.id, "bogus")

    assert repository.get(ticket.id) is ticket
    assert clock.calls == 0


def test_update_status_updates_timestamp_only(
    repository: InMemoryTicketRepository,
    service: TicketService,
    clock: FakeClock,
    now: datetime,
) -> None:
    ticket = make_ticket("t-1", now)
    repository.add(ticket)
    clock.advance(minutes=5)

    updated = service.update_status(ticket.id, Status.IN_PROGRESS)

    assert clock.calls == 1
    assert updated.id == ticket.id
    assert updated.title == ticket.title
    assert updated.description == ticket.description
    assert updated.priority == ticket.priority
    assert updated.created_at == now
    assert updated.updated_at == now + timedelta(minutes=5)
    assert repository.get(ticket.id) == updated


def test_allowed_transitions_cannot_be_modified() -> None:
    original = ALLOWED_TRANSITIONS[Status.OPEN]

    with pytest.raises(TypeError):
        ALLOWED_TRANSITIONS[Status.OPEN] = frozenset({Status.CLOSED})

    assert ALLOWED_TRANSITIONS[Status.OPEN] is original


def test_update_status_accepts_status_value_string(
    repository: InMemoryTicketRepository, service: TicketService, now: datetime
) -> None:
    repository.add(make_ticket("t-1", now))

    updated = service.update_status("t-1", "in_progress")

    assert updated.status is Status.IN_PROGRESS
