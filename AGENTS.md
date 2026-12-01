# AGENTS.md – Full-Stack-Day-09 (FS01)

Day 9 of the Full-Stack track: Python, web APIs and editor-driven AI workflows.

## Layout

| Path | What it is |
|---|---|
| `01-Code/python-essentials/` | A1: Python essentials exercises |
| `01-Code/fs-api/` | A2/A4/A5: uv project with FastAPI deps, Cursor rules, starting test |
| `01-Code/http-exercise/` | A3: recorded HTTP requests and the operation map |
| `01-Code/ticket-service/` | Lab: ticket domain service layer (scaffold only, implementation pending) |
| `02-Documentation/` | Baseline self-assessment, AI-usage log |
| `03-Evidence/` | Screenshots and `.txt` logs, indexed in `evidence-index.md` |
| `04-Submission/` | LMS submission material |

## Commands (run from each project folder)

fs-api and ticket-service both use uv:

```bash
uv sync
uv run pytest
uv run ruff check .
```

- fs-api run: `uv run main.py`
- ticket-service coverage gate: `uv run pytest --cov=ticket_service --cov-report=term-missing --cov-fail-under=80`
  (fails today because the lab has no tests yet; build the tests before relying on it)

## Conventions

- Python 3.12, `uv`, pytest, ruff. Ruff: line length 100, rules `E,F,W,I,B,UP`.
- Type hints on every function; short docstrings where behaviour is not obvious.
- Runtime code for the lab is standard library only; no I/O or framework code in models/service.
- Do not add dependencies without saying so in the plan.

## Lab rules (ticket-service)

- Plan first and write no code until the plan is approved; change only files named in the plan.
- `src/ticket_service/`: `models.py` (dataclass, enums), `errors.py`,
  `repository.py` (Protocol + in-memory), `service.py` (rules). The service depends on the
  repository Protocol, never a concrete store.
- Domain: statuses open/in_progress/resolved/closed, priorities low/medium/high.
  Transitions: open→in_progress, closed; in_progress→open, resolved; resolved→in_progress,
  closed; closed→none. Setting a status to itself is rejected; a blank title is rejected.
- Clock is injected; tests never depend on the real time. Never weaken or delete a test to pass.

## Working agreement for agents

1. Read the project AGENTS.md and plan before editing anything.
2. Run the project's test and lint commands and show the output before calling a step done.
3. Record AI usage in `02-Documentation/ai-usage-log.md`.
4. Never fabricate outputs, screenshots or links; never commit `.env`, `.venv` or secrets.
