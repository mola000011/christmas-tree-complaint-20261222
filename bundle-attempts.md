# Bundle attempts — christmas-tree-complaint-20261222

Record every `makefun bundle` attempt with its flag combination here.
Before a retry, read this file and do not repeat a combination that
failed the run-record check.

## Attempts

### Attempt 1 — 2026-12-22 ~14:35 WIB
Flags: `bundle --repo ~/workspace/makefun/christmas-tree-complaint-20261222-entry --out ~/workspace/makefun/christmas-tree-complaint-20261222-bundle.tar.gz --muse-app --mcp none --provider meta --effort default --prompt-file ~/workspace/makefun/christmas-tree-complaint-20261222-entry/christmas-tree-complaint-20261222-prompt-scheduled.txt --prompt-origin scheduled --prompt-via "cron build-christmas-tree-complaint-20261222"`
(Same flag set as mosquito/printer/reply 22 Des; no --parent-session flag.)
Result: FAILED — `makefun bundle: no session of .../christmas-tree-complaint-20261222-entry was found`.
Cause: the Muse app session store is empty on this VM — `~/agents/` is
empty (mtime 2026-12-22 05:13:43 UTC / 12:13:43 WIB) and no `sessions.json`
exists anywhere on disk; no `*.jsonl` session file was written today
outside the workspace. Earlier builders today (mosquito ~07:15 WIB,
gift-tag ~11:15 WIB) found their sessions in the store; the store was
emptied some time between ~11:15 and 12:13 WIB. A `--dry-run` retry with
`--muse-app-dir ~/workspace/agents` also found 0 session files (those
dirs hold only exec-logs/tool-output, no transcripts).
Next step for the parent session: export the builder + worker session
transcripts (e.g. from muse.db, as done for usage rows on earlier builds)
into session files and re-bundle with `--session <file> --no-discover`
plus `--muse-usage`; do NOT repeat this flag combination without that.
