# COMMAND 02 — SAVE THE REVIEWED MIGRATION PLAN AS A PROJECT MARKDOWN FILE

**TASK ID:** `MIHWAR-OPENCODE-SAVE-PLAN-001`  
**MODE:** Build, but one-file-only.  
**SOURCE PACKAGE:** `MIHWAR-OPENCODE-IMPLEMENTATION-KIT/MIHWAR-OS-SOURCE/`  
**DESTINATION:** `MIHWAR-OPENCODE-IMPLEMENTATION-KIT/MIHWAR-OS-SOURCE/_IMPLEMENTATION/MIHWAR-IMPLEMENTATION-PLAN.md`

## Preconditions
1. The owner has reviewed and approved the native OpenCode plan produced by COMMAND 01.
2. The complete plan text is available in the current session or attached by the owner.
3. The destination path is inside the source package only.

## Task
Save the approved plan text exactly as reviewed to the destination Markdown file.

## Rules
- Create only this one file and its `_IMPLEMENTATION` parent directory if missing.
- Do not alter any target-project file.
- Do not execute any migration step.
- Do not shorten, rewrite, or silently reinterpret the approved plan.
- Add a small metadata header containing task ID, date, plan version, and status `OWNER_APPROVED_PLAN_NOT_YET_EXECUTED`.
- If the plan text is incomplete or unavailable, stop and ask the owner to provide it.
- Do not use filesystem MCP tools or `filesystem_move_file`.

## Output
Report the exact file path, byte/line count, and confirm that no other file was changed.

STOP. Wait for explicit owner approval to execute COMMAND 03.
