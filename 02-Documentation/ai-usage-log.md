# AI usage log

I record the tool used for each step. Accept/reject decisions are added only when I make them.

| Step | Tool | What it was used for | My check / decision |
|---|---|---|---|
| Diagnostic (GET /items, one test) | Claude Code | wrote the endpoint and test; ran tests, lint and a live request | my mentor confirmed Claude could be used; I don't claim independent work |
| A2 uv project, starting test, Cursor rules file | Claude Code | ran the uv commands; wrote the starting test and rules | pending |
| A3 requests script | Claude Code | wrote and ran `requests.sh` | pending: operation map is mine |
| Lab scaffold, AGENTS.md | Claude Code | project skeleton and AGENTS.md from the transitions I approved | transitions and dataclass choice approved |
| A1, A4 | Cursor | | pending |
| A5 `/init` | OpenCode 2.3.2, opencode/big-pickle, run through Claude Code | generated AGENTS.md at the git root; references to private workspace files were then removed by hand | my review pending |
| A5 three-file change | same | plan agent, then build agent, in an isolated clone on branch `opencode-task` | my diff review pending |
| A5 `/review-diff` | same | custom command run on the branch's last commit; findings in `03-Evidence/a5/03-review-diff.txt` | my decision on each finding pending |
| Lab plan | OpenCode 2.3.2, opencode/big-pickle, run through Claude Code | `ticket-service/docs/plan.md` | my approval pending |
| Lab code and tests | Cursor / OpenCode | | pending |

## Deviations
- OpenCode with Groq `openai/gpt-oss-120b` failed: the request needed 8,210 tokens and the limit is 8,000 per minute. A free OpenCode model was used instead.
- A5 ran before A1 and A4, which need my Cursor sign-in. Its branch starts at `a4-start`, so the result doesn't depend on them.
- OpenCode was run non-interactively from the command line, not in its terminal interface, desktop app or VS Code.
- The `/init` session ignored my permission settings and loaded workspace notes from the parent folder. Later sessions used an isolated clone and a private server, where a denied command was confirmed to be blocked.
- A5 and the lab plan were produced by OpenCode started through Claude Code, not operated by me. They are assisted runs. My own A5 run in the OpenCode terminal and my lab-plan approval are still pending.
- The first A5 run and the lab plan ran before the diagnostic, which differs from the planned order.
- The author email in `03-Evidence/a5/03-review-diff.txt` was redacted after capture; nothing else in that log was changed.
