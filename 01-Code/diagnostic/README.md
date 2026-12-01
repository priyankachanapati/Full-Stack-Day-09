# Day 9 diagnostic: GET /items

Claude-assisted: I had Claude Code write the endpoint and the test after my mentor confirmed that Claude could be used.
I did not implement it independently.

    uv sync
    uv run pytest
    uv run uvicorn main:app --port 8009     # then GET http://127.0.0.1:8009/items
