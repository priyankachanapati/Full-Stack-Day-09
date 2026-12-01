# HTTP operation map
Requests I recorded (from `03-Evidence/a3/01-http-requests.txt`):

| Method and path | Status | One response header |
|---|---|---|
| GET /posts/1 | 200 | content-type: application/json; charset=utf-8 |
| POST /posts | 201 | location: https://jsonplaceholder.typicode.com/posts/101 |
| PUT /posts/1 | 200 | content-type: application/json; charset=utf-8 |
| DELETE /posts/1 | 200 | content-type: application/json; charset=utf-8 |

## HTTP Operation Map

| Operation | Method | Path | Expected Status |
|---|---|---|---|
| Create a ticket | POST | `/tickets` | 201 Created |
| List tickets | GET | `/tickets` | 200 OK |
| Read a ticket that does not exist | GET | `/tickets/9999` | 404 Not Found |
| Change only the status | PATCH | `/tickets/1` | 200 OK |
| Delete a ticket | DELETE | `/tickets/1` | 204 No Content |
| Create with an invalid body | POST | `/tickets` | 422 Unprocessable Entity |
