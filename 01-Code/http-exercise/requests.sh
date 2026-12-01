#!/usr/bin/env bash
# Day 9 A3: GET, POST, PUT and DELETE against the public JSONPlaceholder test API (synthetic data only).
set -euo pipefail
B=https://jsonplaceholder.typicode.com
call() { # title, then curl arguments
  echo "=== $1"; shift
  curl -sS -m 20 -D - "$@" | tr -d '\r' | grep -iE '^HTTP/|^content-type:|^location:|^[{} ]|^\}' || true
  echo
}
call "GET /posts/1"    "$B/posts/1"
call "POST /posts"     -X POST "$B/posts" -H 'Content-Type: application/json' -d '{"title":"Laptop issue","body":"Screen flickers","userId":1}'
call "PUT /posts/1"    -X PUT "$B/posts/1" -H 'Content-Type: application/json' -d '{"id":1,"title":"Laptop issue (updated)","body":"Fixed","userId":1}'
call "DELETE /posts/1" -X DELETE "$B/posts/1"
