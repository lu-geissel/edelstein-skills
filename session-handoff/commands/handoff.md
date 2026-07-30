---
description: Capture the session state — updates status.md and log.md of the current project (decisions.md only on a real decision)
allowed-tools: Read, Edit, Write, Bash(ls*), Bash(wc*), Bash(date*)
---

Run the **session-handoff** skill against the current project folder.

Close this working session cleanly: drain everything finished from `status.md`
into `log.md`, then overwrite `status.md` in the four-section dashboard format
(max ~60 lines), and add a `decisions.md` entry only if a real decision was made
in this session — and only after showing the user the wording.

Follow the skill exactly, including the verification step and the closing report.
