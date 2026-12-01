# ticket-service
Day 9 lab: ticket domain service layer. Conventions and domain rules are in `AGENTS.md`.

    uv sync
    uv run pytest --cov=ticket_service --cov-report=term-missing --cov-fail-under=80
    uv run ruff check .
