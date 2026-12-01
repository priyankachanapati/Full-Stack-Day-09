# Day 9 diagnostic: GET /items



    uv sync
    uv run pytest
    uv run uvicorn main:app --port 8009     # then GET http://127.0.0.1:8009/items
