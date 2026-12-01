"""Ticket repository interface and in-memory implementation."""

from typing import Protocol

from ticket_service.models import Ticket


class TicketRepository(Protocol):
    """Storage contract used by the service layer."""

    def add(self, ticket: Ticket) -> None: ...

    def get(self, ticket_id: str) -> Ticket | None: ...

    def list_all(self) -> list[Ticket]: ...

    def save(self, ticket: Ticket) -> None: ...


class InMemoryTicketRepository:
    """Stores tickets by id in insertion order, with no I/O."""

    def __init__(self) -> None:
        self._tickets: dict[str, Ticket] = {}

    def add(self, ticket: Ticket) -> None:
        """Add a ticket keyed by its id."""
        self._tickets[ticket.id] = ticket

    def get(self, ticket_id: str) -> Ticket | None:
        """Return the ticket with the given id, or None when absent."""
        return self._tickets.get(ticket_id)

    def list_all(self) -> list[Ticket]:
        """Return a new list of tickets in insertion order."""
        return list(self._tickets.values())

    def save(self, ticket: Ticket) -> None:
        """Replace the ticket with the same id, if present."""
        self._tickets[ticket.id] = ticket
