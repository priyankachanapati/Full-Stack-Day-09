# AI review log

Source: Prompt E, OpenCode 2.3.2 (`opencode/big-pickle`, plan agent); session in `03-Evidence/lab/14-prompt-e.txt`.
I made each decision on 2026-12-01, choosing between an accept and a reject reason that Claude Code had drafted for each item.

| # | Suggestion | Decision | My reason |
|---|---|---|---|
| 1 | `save()` inserts unknown ids | Accept | The docstring says "if present" but unknown ids were inserted; `save()` now rejects them |
| 2 | `add()` overwrites duplicate ids | Accept | A duplicate id would silently replace a ticket |
| 3 | Invalid stored status raises KeyError | Reject | Type hints and the service only ever store valid enums |
| 4 | Non-string title raises AttributeError | Reject | It breaks the type contract; Day 10 Pydantic validates at the API boundary |
| 5 | Zero-width characters in titles | Accept | A visually blank title got through |
| 6 | Backwards clock | Reject | The clock is injected; a server clock policy belongs elsewhere |
| 7 | Error precedence untested | Accept | Not-found versus invalid status should be fixed by a test |
| 8 | Transition table is mutable | Accept | The rules could be changed globally; it is now a read-only mapping |
| 9 | String filters untested | Accept | Text filters worked but had no direct test |
| 10 | Empty filter result untested | Reject | Already implied by the list comprehension |
| 11 | Preserved fields unchecked | Accept | The test name promised more than it checked |
| 12 | Clock untouched on bad priority | Accept | A rejected priority should have no side effects |
| 13 | Order after update untested | Reject | Ordering is a dict detail, not a requirement |

## Rejected during the build
| Prompt | Out-of-plan change | Action |
|---|---|---|
| C | `description` given a default value | Rejected under the plan rule (found in the Claude Code check); OpenCode removed it before the commit |
