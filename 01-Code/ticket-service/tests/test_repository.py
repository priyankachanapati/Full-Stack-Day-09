"""In-memory repository behaviour."""

from dataclasses import replace
from datetime import datetime

import pytest
from conftest import make_ticket

from ticket_service.errors import TicketNotFound, ValidationError
from ticket_service.models import Status
from ticket_service.repository import InMemoryTicketRepository


def test_repository_add_and_get(now: datetime) -> None:
    repository = InMemoryTicketRepository()
    ticket = make_ticket("t-1", now)

    repository.add(ticket)

    assert repository.get("t-1") is ticket


def test_repository_add_rejects_duplicate_id(now: datetime) -> None:
    repository = InMemoryTicketRepository()
    ticket = make_ticket("t-1", now)
    repository.add(ticket)

    with pytest.raises(ValidationError):
        repository.add(make_ticket("t-1", now, title="Duplicate"))

    assert repository.get("t-1") is ticket


def test_repository_save_rejects_unknown_id(now: datetime) -> None:
    repository = InMemoryTicketRepository()

    with pytest.raises(TicketNotFound) as exc_info:
        repository.save(make_ticket("missing", now))

    assert exc_info.value.ticket_id == "missing"
    assert repository.list_all() == []


def test_repository_get_missing_returns_none() -> None:
    assert InMemoryTicketRepository().get("missing") is None


def test_repository_save_replaces_existing(now: datetime) -> None:
    repository = InMemoryTicketRepository()
    ticket = make_ticket("t-1", now)
    repository.add(ticket)
    replacement = replace(ticket, status=Status.CLOSED)

    repository.save(replacement)

    assert repository.get("t-1") is replacement
    assert repository.get("t-1") is not ticket


def test_repository_list_all_returns_copy(now: datetime) -> None:
    repository = InMemoryTicketRepository()
    ticket = make_ticket("t-1", now)
    repository.add(ticket)

    listed = repository.list_all()
    assert listed == [ticket]
    listed.clear()

    assert repository.list_all() == [ticket]
    assert repository.list_all() is not listed
