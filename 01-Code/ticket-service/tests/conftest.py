"""Shared fixtures and helpers for the ticket tests."""

from datetime import UTC, datetime, timedelta

import pytest

from ticket_service.models import Priority, Status, Ticket
from ticket_service.repository import InMemoryTicketRepository
from ticket_service.service import TicketService

FIXED_NOW = datetime(2026, 12, 1, 9, 0, tzinfo=UTC)


class FakeClock:
    """Deterministic clock: reads return the same instant until advanced."""

    def __init__(self) -> None:
        self._now = FIXED_NOW
        self.calls = 0

    def __call__(self) -> datetime:
        self.calls += 1
        return self._now

    def advance(self, **kwargs: int) -> None:
        """Move the clock forward using timedelta keyword arguments."""
        self._now += timedelta(**kwargs)


@pytest.fixture
def clock() -> FakeClock:
    return FakeClock()


@pytest.fixture
def now() -> datetime:
    """Fixed timestamp for tickets constructed directly in the repository."""
    return FIXED_NOW


@pytest.fixture
def repository() -> InMemoryTicketRepository:
    return InMemoryTicketRepository()


@pytest.fixture
def service(repository: InMemoryTicketRepository, clock: FakeClock) -> TicketService:
    return TicketService(repository, clock)


def make_ticket(
    ticket_id: str,
    now: datetime,
    *,
    status: Status = Status.OPEN,
    priority: Priority = Priority.MEDIUM,
    title: str = "Title",
) -> Ticket:
    """Build a ticket with deterministic timestamps for direct seeding."""
    return Ticket(
        id=ticket_id,
        title=title,
        description="Description",
        priority=priority,
        status=status,
        created_at=now,
        updated_at=now,
    )
