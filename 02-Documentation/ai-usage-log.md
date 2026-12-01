# AI usage log

I record the tool used for each step. Accept/reject decisions are added only when I make them.

| Step | Tool | What it was used for | My check / decision |
|---|---|---|---|
| Diagnostic (GET /items, one test) | Claude Code | wrote the endpoint and test; ran tests, lint and a live request | my mentor confirmed Claude could be used; I don't claim independent work |
| A2 uv project, starting test, Cursor rules file | Claude Code | ran the uv commands; wrote the starting test and rules | pending |
| A3 requests script | Claude Code | wrote and ran `requests.sh` | pending: operation map is mine |
| Lab scaffold, AGENTS.md | Claude Code | project skeleton and AGENTS.md from the transitions I approved | transitions and dataclass choice approved |
| A1 Python essentials | OpenCode 2.3.2, opencode/big-pickle, run through Claude Code | generated both modules, the line comments and my chosen change | I chose the change: invalid JSON raises an error. The comments are tool-written |
| A4 three-file change | same | plan, edited plan, build | I chose the plan edit: an empty `FS_API_NAME` falls back to the default |
| A5 `/init` | OpenCode 2.3.2, opencode/big-pickle, run through Claude Code | generated AGENTS.md at the git root; references to private workspace files were then removed by hand | my review pending |
| A5 first assisted run (`opencode-task`) | same | plan agent, then build agent, in an isolated clone on branch `opencode-task` | my diff review pending |
| A5 `/review-diff` | same | custom command run on the branch's last commit; findings in `03-Evidence/a5/03-review-diff.txt` | my decision on each finding pending |
| A5 second run (`opencode-task-own`) | same, in the clone outside Documents | `/init`, plan, build, `/review-diff`; logs in `03-Evidence/a5-own` | I reviewed and accepted the diff; the `/review-diff` findings have no decision from me |
| Lab plan | same | `ticket-service/docs/plan.md` | I approved it as written |
| Lab code and tests (Prompts B–D) | same | models, errors, repository, service, tests | Claude Code checked each diff against the plan; one out-of-plan default argument was removed. I did not review these diffs line by line |
| Lab edge-case review (Prompt E) | same | 13 suggestions | I accepted 8 and rejected 5: `ticket-service/docs/ai-review-log.md` |
| Independent checks | Claude Code | acceptance check of all 16 transitions; 13 deliberate code changes, all caught by the tests | |

## Deviations
- OpenCode with Groq `openai/gpt-oss-120b` failed: the request needed 8,210 tokens and the limit is 8,000 per minute. A free OpenCode model was used instead.
- The first A5 run came before A1 and A4. Its branch starts at `a4-start`, so the result doesn't depend on them.
- OpenCode was run non-interactively from the command line, not in its terminal interface, desktop app or VS Code.
- The `/init` session ignored my permission settings and loaded workspace notes from the parent folder. Later sessions used an isolated clone and a private server, where a denied command was confirmed to be blocked.
- A5 and the lab plan were produced by OpenCode started through Claude Code, not operated by me. They are assisted runs. An own run in the OpenCode terminal was not done.
- The first A5 run and the lab plan ran before the diagnostic, which differs from the planned order.
- The author email in `03-Evidence/a5/03-review-diff.txt` was redacted after capture; nothing else in that log was changed.
- Cursor was skipped: my free-plan quota was exhausted. A1 and A4 were done with OpenCode. No Cursor screenshot exists; `10-a1-opencode-task-store.png` replaces the planned name with "cursor" in it.
- `docs-tool-difference.md` states no Cursor difference because there is no Cursor run to compare.
- Commits made in the clone use my GitHub no-reply address.
- OpenCode's Prompt D session was cut at a 280-second limit after the tests were written; the result relies on the test run and the deliberate-change checks, not on the session's own summary.
