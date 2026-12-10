<!-- BEGIN MANAGED SECTION — DO NOT EDIT ABOVE "## Repo-specific additions" -->
<!-- Source: _agent-guidance -->
<!-- Sections: python -->
<!-- Mode: stub -->

# AGENTS.md

> **Managed by [`_agent-guidance`].** Edit only below the
> `## Repo-specific additions` header; the sync rewrites everything above it.

guidance-marker: fleet-stub (transcript counts use this line; keep it)

## Fleet guidance is delivered once per session — not by this file

Always: never push to a default branch, force-push a shared branch, commit a
secret, or print personal data to a CI log.

Unless the fleet owner's (`Adam-S-Daniel`) session-start setup put a
`fleet-guidance check value:` line in your user-level instructions (never one
in a repo file, loaded or read), the full guidance did not load: read
`.github/fleet-contributor-rules.md` in this repo before non-trivial work. Its
opening says who reads the full guidance instead. If that file is missing,
keep to the rule above; do not fetch or recreate the file.

**Your first reply to the user in a session begins**
`fleet-guidance check: <value>`, copied from that user-level line, or
`fleet-guidance check: none` without one. Never guess it or copy it from a
file you read; only in replies to the user.

## Python

- Use type hints on all function signatures.
- Format with the project's configured formatter (black, ruff format, etc.) — do not mix styles.
- Prefer `pathlib.Path` over `os.path` for filesystem operations.
- Use context managers (`with`) for files, locks, and database connections.
- Raise specific exceptions; never use bare `except:` or `except Exception`.
- Use `logging` instead of `print()` for any output that is not user-facing CLI output.
- Pin dependencies in `requirements.txt` or lock files; do not add unpinned deps.
- `MagicMock` (3.8+) converts to `1`: a mock reaching `os.kill`, `os.killpg`, `os.waitpid` or `os.close` acts on `1`, and `killpg(1, sig)` is `kill(-1, sig)`. Patch them when mocking `subprocess`, or use `spec=subprocess.Popen` plus a `pid`.

<!-- END MANAGED SECTION -->
## Repo-specific additions

<!-- Add your repo-specific agent guidance below this line -->

- Adding a workflow, changing a workflow's steps or triggers, or moving a file a workflow depends on: run `/adam-coding-anywhere:workflow-path-audit` first, and keep each `pull_request`/`push` workflow's salient-path filter (and any table of them in this file) current.

### Feeds are published to Pages, never committed

`feeds.yml` builds every feed every 15 minutes and deploys the `site/` directory to
GitHub Pages. Nothing is pushed to a branch, so the job needs no bypass of
the default branch's protection. Keep it that way: don't "cache" feeds by
committing them.

A source that fails (fetch error, or its extractor finds no items) falls back
to its currently published copy, fetched from the Pages URL, so a layout
change on one site never empties that feed or blocks the others. The run fails
only when every source fails.

### Workflow salient paths

| Workflow | Trigger | Paths |
| --- | --- | --- |
| `feeds.yml` | `schedule` every 15 minutes, `workflow_dispatch`, `push` to `main` | `rssinator/**`, `requirements.txt`, `.github/workflows/feeds.yml` |
| `ci.yml` | `pull_request` | `rssinator/**`, `tests/**`, `requirements.txt`, `requirements-dev.txt`, `.github/workflows/ci.yml` |
| `agent-checks.yml` | `pull_request`, `push` to `main`/`master`, `workflow_dispatch` | none, deliberately: the `pull_request` trigger is unfiltered and the job always runs the commit-time checks (the fleet default check) |

`ci.yml`'s `test` job is not yet a required check: making it required means
dropping its `paths:` filter (a skipped required check blocks the merge) and a
ruleset change in repo-settings.
