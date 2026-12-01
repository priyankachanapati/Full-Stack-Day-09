# Lab plan (written with OpenCode 2.3.2, opencode/big-pickle, plan agent)

Status: APPROVED by me on 2026-12-01 as written (frozen Ticket; text values converted to enums).

## Files to create

| File | Contents |
|---|---|
| `src/ticket_service/models.py` | `Status`, `Priority` enums; `Ticket` dataclass |
| `src/ticket_service/errors.py` | `TicketError` hierarchy |
| `src/ticket_service/repository.py` | `TicketRepository` Protocol + `InMemoryTicketRepository` |
| `src/ticket_service/service.py` | `TicketService`, the transition table, `Clock` alias |
| `tests/conftest.py` | Fake clock + repository/service fixtures |
| `tests/test_models.py` | Enum/dataclass basics |
| `tests/test_repository.py` | In-memory store behaviour |
| `tests/test_service.py` | Service rules (bulk of tests) |

`__init__.py`, `pyproject.toml`, `README.md`, `AGENTS.md`, `uv.lock` stay untouched; no new dependencies.

## Module design

**`models.py`**
- `class Status(StrEnum)`: `OPEN = "open"`, `IN_PROGRESS = "in_progress"`, `RESOLVED = "resolved"`, `CLOSED = "closed"` (Python 3.12 `StrEnum`, so raw value strings compare equal and `Status("open")` works).
- `class Priority(StrEnum)`: `LOW`, `MEDIUM`, `HIGH`.
- `@dataclass(frozen=True, slots=True) class Ticket` with exactly: `id: str`, `title: str`, `description: str`, `priority: Priority`, `status: Status`, `created_at: datetime`, `updated_at: datetime`. Frozen so service updates produce a new object rather than mutating one already handed to a caller.

**`errors.py`**
- `TicketError(Exception)` base.
- `TicketNotFound(TicketError)` — stores `ticket_id`; message `Ticket '<id>' not found`.
- `InvalidTransition(TicketError)` — stores `current`, `target`; message names both states.
- `ValidationError(TicketError)` — raised for blank title and unknown enum values.

**`repository.py`**
- `TicketRepository(Protocol)` with four methods: `add(ticket) -> None`, `get(ticket_id) -> Ticket | None`, `list_all() -> list[Ticket]`, `save(ticket) -> None`. `list_all` avoids shadowing the `list` builtin.
- `InMemoryTicketRepository`: `dict[str, Ticket]` keyed by id; `get` returns `None` for a miss; `save` replaces by id; `list_all` returns a new list in insertion (creation) order. No I/O.

**`service.py`**
- `Clock = Callable[[], datetime]`; `__init__(self, repository: TicketRepository, clock: Clock) -> None`. Exactly one clock call per mutation (create/update).
- `create_ticket`: reject blank/whitespace-only title with `ValidationError` (preserve the original title text, no silent stripping); coerce `priority` via `Priority(priority)` → `ValidationError` on unknown values; build id with `uuid.uuid4()`, status `OPEN`, `created_at = updated_at = clock()`; `repository.add(...)`, return the ticket. Description is not validated.
- `get_ticket`: delegate to repository; raise `TicketNotFound` on `None`.
- `list_tickets`: return `repository.list_all()`.
- `filter_tickets(status=None, priority=None)`: normalise each supplied value with `Status(...)` / `Priority(...)` (`ValidationError` on bad values), then one pass over `list_all()` with AND semantics; no filters returns all.
- `update_status`: load via `get_ticket`, normalise `new_status`, check the single table, then `repository.save(replace(ticket, status=target, updated_at=clock()))` and return the updated ticket. `created_at` is untouched.

**Single transition table** (module-level in `service.py`, the only source of truth):

```python
ALLOWED_TRANSITIONS: dict[Status, frozenset[Status]] = {
    Status.OPEN: frozenset({Status.IN_PROGRESS, Status.CLOSED}),
    Status.IN_PROGRESS: frozenset({Status.OPEN, Status.RESOLVED}),
    Status.RESOLVED: frozenset({Status.IN_PROGRESS, Status.CLOSED}),
    Status.CLOSED: frozenset(),
}
```

A check of `target not in ALLOWED_TRANSITIONS[current]` covers disallowed *and* self-transitions (no status contains itself) — no separate self-transition branch.

## Test plan (20 functions, ≥10 required)

`conftest.py`: callable `FakeClock` with a fixed UTC start and `advance(...)`, plus `repository` and `service` fixtures; no real time used anywhere.

| # | Test | Covers |
|---|---|---|
| T01 | `test_create_ticket_sets_defaults` | OPEN/MEDIUM, `created_at == updated_at == clock()`, generated id |
| T02 | `test_create_ticket_uses_provided_priority` | HIGH and value-string `"high"` accepted |
| T03 | `test_create_ticket_rejects_blank_title` | parametrized `""`, `" "`, `"\n\t"`; repo stays empty |
| T04 | `test_create_ticket_rejects_unknown_priority` | `ValidationError` |
| T05 | `test_create_ticket_is_persisted` | `get_ticket` + `list_all` after create |
| T06 | `test_get_ticket_returns_existing_ticket` | identity/fields |
| T07 | `test_get_ticket_missing_raises_ticket_not_found` | error type + `ticket_id` |
| T08 | `test_list_tickets_empty` | `[]` |
| T09 | `test_list_tickets_preserves_creation_order` | ordering |
| T10 | `test_filter_by_status` | seeded mixed statuses |
| T11 | `test_filter_by_priority` | seeded mixed priorities |
| T12 | `test_filter_by_status_and_priority` | AND semantics |
| T13 | `test_filter_without_criteria_returns_all` | no-op filter |
| T14 | `test_filter_rejects_unknown_status_or_priority` | `ValidationError` |
| T15 | `test_update_status_allows_all_valid_transitions` | parametrized over all 6 allowed pairs; return value + persisted state |
| T16 | `test_update_status_rejects_disallowed_transitions` | parametrized over all 10 remaining pairs incl. all self-transitions and `closed -> *`; ticket unchanged |
| T17 | `test_update_status_missing_ticket_raises_ticket_not_found` | lookup failure before transition check |
| T18 | `test_update_status_rejects_unknown_status` | `ValidationError` |
| T19 | `test_update_status_updates_timestamp_only` | advance clock; `created_at` unchanged, `updated_at == clock()` |
| T20 | `test_update_status_accepts_status_value_string` | `"in_progress"` via `StrEnum` coercion |

Repository/model tests (in `tests/test_repository.py` and `tests/test_models.py`): `test_repository_add_and_get`, `test_repository_get_missing_returns_none`, `test_repository_save_replaces_existing`, `test_repository_list_all_returns_copy`, `test_enum_values`, `test_ticket_is_frozen`.

## Verification (after approval)

```
uv sync
uv run pytest --cov=ticket_service --cov-report=term-missing --cov-fail-under=80
uv run ruff check .
```
Full output will be shown; target is 100% service coverage and a clean lint run. Tests are additive only — none weakened or removed.

**Two decisions worth confirming:** I chose a frozen `Ticket` (updates return a new instance) and `StrEnum` coercion so tests may pass plain strings like `"high"`. Approve this plan as-is, or tell me if you'd prefer a mutable dataclass / strict enum-only inputs. Implementation needs you to switch agents out of Plan mode.
