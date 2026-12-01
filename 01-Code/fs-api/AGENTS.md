# AGENTS.md – fs-api

## Stack
Python 3.12, uv, pytest, ruff. Declared runtime dependencies: FastAPI and uvicorn; `main.py` currently uses only the standard library. No new dependencies without asking.

## Commands
- Install: `uv sync`
- Run: `uv run main.py`
- Test: `uv run pytest`
- Lint: `uv run ruff check .`

## Layout
- `main.py`: entry point; `main()` prints the greeting when run as a script.
- `tests/`: pytest tests (`pythonpath = "."`, `testpaths = ["tests"]`).
- `.cursor/rules/python.mdc`: existing Cursor rules for the same project; keep behaviour consistent with them.

## Conventions
- Type hints on every function.
- Line length 100; ruff lint rules `E`, `F`, `W`, `I`, `B`, `UP`.
- Keep the default greeting output stable: `Hello from fs-api!`.

## Working rules for agents
1. Plan first; write no code until the plan is approved.
2. Change only files named in the approved plan. If another file is needed, stop and ask.
3. Never edit or weaken an existing test to get a pass.
4. Before finishing, run `uv run pytest` and `uv run ruff check .` and show the output.
