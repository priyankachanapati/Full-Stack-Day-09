"""Enum and immutable dataclass behaviour."""

from dataclasses import FrozenInstanceError
from datetime import datetime

import pytest
from conftest import make_ticket

from ticket_service.models import Priority, Status


def test_enum_values() -> None:
    assert [status.value for status in Status] == [
        "open",
        "in_progress",
        "resolved",
        "closed",
    ]
    assert [priority.value for priority in Priority] == ["low", "medium", "high"]
    assert Status("open") is Status.OPEN
    assert Priority("high") is Priority.HIGH
    assert Status.OPEN == "open"
    assert Priority.HIGH == "high"


def test_ticket_is_frozen(now: datetime) -> None:
    ticket = make_ticket("t-1", now)
    with pytest.raises(FrozenInstanceError):
        ticket.status = Status.CLOSED
