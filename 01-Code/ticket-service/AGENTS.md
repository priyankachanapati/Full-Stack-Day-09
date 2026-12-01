# AGENTS.md – ticket-service

## Stack
Python 3.12, uv, pytest, pytest-cov, ruff. Runtime code: standard library only.

## Commands
- Install: `uv sync`
- Test with coverage: `uv run pytest --cov=ticket_service --cov-report=term-missing --cov-fail-under=80`
- Lint: `uv run ruff check .`

## Conventions
- `src/ticket_service/`: `models.py` (dataclass, enums), `errors.py`, `repository.py` (Protocol + in-memory), `service.py` (rules).
- The service depends on the repository Protocol, never on a concrete store. No I/O or framework code in models or service.
- Type hints on every function; short docstrings where behaviour isn't obvious; line length 100.
- Clock is injected; tests never depend on the real time.

## Domain rules
- Status: open, in_progress, resolved, closed. Priority: low, medium, high.
- Allowed transitions: open -> in_progress, closed; in_progress -> open, resolved; resolved -> in_progress, closed; closed -> none.
- Setting a status to itself is not an allowed transition. A blank title is rejected.

## Working rules for agents
1. Plan first; write no code until the plan is approved.
2. Change only files named in the approved plan; no new dependencies without asking.
3. Never weaken or delete a test to get a pass.
4. Run the test and lint commands before saying a step is done, and show the output.
