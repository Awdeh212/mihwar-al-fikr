# COMMAND 03 — EXECUTE THE OWNER-APPROVED MIHWAR MIGRATION

**TASK ID:** `MIHWAR-OPENCODE-MIGRATION-EXECUTE-001`  
**MODE:** Build / controlled implementation.  
**REQUIRED INPUT:** `MIHWAR-OPENCODE-IMPLEMENTATION-KIT/MIHWAR-OS-SOURCE/_IMPLEMENTATION/MIHWAR-IMPLEMENTATION-PLAN.md`

## Mandatory preconditions
1. The owner has reviewed and explicitly approved the implementation plan.
2. The current workspace root matches the target root recorded in the approved plan.
3. The source package still matches the inventory; do not assume it is unchanged.
4. No protected path or manual-owner action is included in the approved execution scope.
5. The unresolved MCP filesystem bypass is not used. Use OpenCode native workspace tools only.

If any precondition fails, stop before making changes and report why.

## Execution rules
1. Execute only plan rows approved by the owner.
2. Work in dependency order, one stage at a time.
3. Before each stage, list the exact files to create or modify.
4. Before modifying existing files, verify whether Git is present and record `git status`. If no Git baseline exists, create a timestamped backup of only the exact affected files in the approved non-production backup location.
5. Never overwrite a file silently. For every existing-file merge, preserve unrelated content and produce a concise before/after summary.
6. Keep the original `MIHWAR-OPENCODE-IMPLEMENTATION-KIT/MIHWAR-OS-SOURCE/` package immutable.
7. Do not flatten folders or rename IDs.
8. Do not create duplicate canonical idea banks, campaign registers, or source registers.
9. Update relative links and indexes only when the approved plan identifies the relevant links.
10. Keep Antigravity adapter optional and inactive. Do not require a subscription.
11. Claude Code adapter may be installed only if the approved map marks it safe and it does not alter global configuration.
12. Do not make paid VidIQ calls without an explicit per-task credit estimate and owner approval.

## Protected/manual-only scope — never bypass
Do not edit or activate:
- `opencode.json` or `opencode.jsonc`;
- global OpenCode configuration;
- MCP server configuration or `.mcp.json`;
- active `.opencode/agents/*.md` definitions or permissions;
- existing root `AGENTS.md` or other automatically loaded instruction files;
- secrets, tokens, OAuth material, or environment files;
- `03-الإنتاج/**`, `V001`, historical production folders, or media assets;
- external YouTube or social accounts.

If these require changes, create a patch proposal in the approved proposal folder and mark `OWNER_MANUAL_ACTION`. Do not apply it.

Do not invoke any MCP filesystem server or `filesystem_*` tool. Do not use `filesystem_move_file`. If such a tool is the only available route, stop and report the blocker.

## Stage completion protocol
At the end of each implementation stage:
1. list files created, modified, and preserved;
2. run relevant local validation (Markdown links, CSV parse, JSON/JSONC syntax on examples only, folder/index consistency);
3. compare actual results with the approved plan;
4. update the plan's execution status and remaining work;
5. report `PASS`, `PARTIAL`, `BLOCKED`, or `NOT_VERIFIED` for each test.

Proceed to the next safe stage only if the previous stage passes. Stop immediately on unexpected permission behavior, unexpected destination conflicts, or any attempted access to a protected path.

## Scope of desired implementation
Install the canonical documentation, topic network, idea archive, campaign templates, research templates, and non-privileged skills as authorized by the plan.
Prepare agent and root-instruction changes as inactive proposals when protected.
Do not start full video production, generate binary media, upload, schedule, publish, or change external account settings as part of this migration.

## Final report
Create `MIHWAR-OPENCODE-IMPLEMENTATION-KIT/MIHWAR-OS-SOURCE/_IMPLEMENTATION/MIHWAR-MIGRATION-CLOSEOUT.md` containing:
- approved plan version;
- completed stages;
- exact created/modified file paths;
- preserved files;
- manual owner actions still pending;
- security checks;
- validation results;
- rollback information;
- unresolved risks;
- next recommended step.

Do not claim full migration completion if any stage is partial or blocked. Do not claim agents or skills are active unless verified in OpenCode.

STOP after the approved migration scope. Wait for owner review before beginning research or production for the first video campaign.
