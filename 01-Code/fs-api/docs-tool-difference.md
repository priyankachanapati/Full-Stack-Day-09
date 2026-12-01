# Cursor vs OpenCode

I could not use Cursor on Day 9: my free-plan quota was exhausted. I have no Cursor run to compare, so I don't state a difference from experience.
The Cursor tasks (A1, A4) were done with OpenCode instead, and this comparison point of A5 stays open.

What the OpenCode runs showed (2.3.2, `opencode/big-pickle`, started through Claude Code with `opencode run`):
- The plan agent changed no files; the build agent made the edits after it.
- Permission rules decided which shell commands could run. Denied commands appear in the logs.
- The custom command is a Markdown file in `.opencode/command/`, so it is versioned with the project.
- `/init` wrote AGENTS.md at the git root in the first run and in `fs-api/` in this one.
