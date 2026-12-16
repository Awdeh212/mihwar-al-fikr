# COMMAND 01 — PLAN THE MIHWAR OS MIGRATION (READ-ONLY TARGET)

**TASK ID:** `MIHWAR-OPENCODE-MIGRATION-PLAN-001`  
**MODE:** Plan / read-only inspection.  
**SOURCE PACKAGE:** `MIHWAR-OPENCODE-IMPLEMENTATION-KIT/MIHWAR-OS-SOURCE/`  
**TARGET:** The current OpenCode workspace root, to be identified and confirmed before planning.

## Your role
Act as a senior content-systems migration architect and OpenCode workspace auditor. Your job is to produce a complete, evidence-based implementation plan for integrating the supplied MIHWAR CONTENT OS v2 package into the existing Mihwar project.

## Critical instruction
Do not start implementing the migration in this task. Inspect, compare, map, and write the plan only. The plan is the deliverable. Wait for the owner to approve it before any target-project changes.

## Phase A — Confirm roots and safety
1. Print and verify the current workspace root.
2. Verify that `MIHWAR-OPENCODE-IMPLEMENTATION-KIT/MIHWAR-OS-SOURCE/` exists and contains the supplied package.
3. Distinguish clearly between:
   - source package: `MIHWAR-OPENCODE-IMPLEMENTATION-KIT/MIHWAR-OS-SOURCE/` (immutable reference copy);
   - target project: current OpenCode workspace root and its existing content-management locations.
4. If the target root is ambiguous, stop and ask the owner to reopen OpenCode from the intended project root. Do not guess.
5. Do not inspect or enter `03-الإنتاج/**`, `V001`, production assets, or archived production projects. Do not follow symlinks into them.
6. Do not use any generic `filesystem` MCP server or MCP file tools. Use OpenCode's native workspace tools only. If native access cannot safely respect the path restrictions, stop and report the blocker.
7. Do not call paid VidIQ tools. Do not attempt OAuth, billing, or account changes.

## Phase B — Read the source package
Read the complete source-package documentation needed for migration, including:
- `MIHWAR-OPENCODE-IMPLEMENTATION-KIT/MIHWAR-OS-SOURCE/README.md`
- `MIHWAR-OPENCODE-IMPLEMENTATION-KIT/MIHWAR-OS-SOURCE/AGENTS.md`
- `MIHWAR-OPENCODE-IMPLEMENTATION-KIT/MIHWAR-OS-SOURCE/SYSTEM/**`
- `MIHWAR-OPENCODE-IMPLEMENTATION-KIT/MIHWAR-OS-SOURCE/PORTFOLIO/**`
- `MIHWAR-OPENCODE-IMPLEMENTATION-KIT/MIHWAR-OS-SOURCE/CAMPAIGNS/**`
- `MIHWAR-OPENCODE-IMPLEMENTATION-KIT/MIHWAR-OS-SOURCE/COMMANDS/**`
- `MIHWAR-OPENCODE-IMPLEMENTATION-KIT/MIHWAR-OS-SOURCE/INTEGRATIONS/OPENCODE-SETUP.md`
- `MIHWAR-OPENCODE-IMPLEMENTATION-KIT/MIHWAR-OS-SOURCE/INTEGRATIONS/SHARED-FILES-AND-WORKER-ROLES.md`
- `MIHWAR-OPENCODE-IMPLEMENTATION-KIT/MIHWAR-OS-SOURCE/.opencode/`, `.agents/`, and `.claude/` adapter files inside the source package.

Preserve the package's terms, IDs, scores, historical decisions, statuses, and limitations. Do not silently change facts or turn unverified items into verified claims.

## Phase C — Inspect target project selectively
Inspect only the minimum existing target paths needed to determine the correct destinations:
- current root instructions (`AGENTS.md`, if present);
- existing content-management / channel knowledge / idea portfolio indexes;
- existing skill and agent directories, only to determine current structure and conflicts;
- current folder ownership and naming conventions;
- existing Git status and recent changes, if Git is present.

Do not recursively inventory the whole repository. Do not read production folders. Do not modify any file.

## Phase D — Create a source-to-destination migration map
For every source file, classify it as one of:
- `INSTALL_NEW`
- `MERGE_INTO_EXISTING`
- `REPLACE_ONLY_WITH_OWNER_APPROVAL`
- `KEEP_AS_REFERENCE`
- `OPTIONAL_ADAPTER`
- `OWNER_MANUAL_ACTION`
- `DO_NOT_INSTALL`

For each file, specify:
1. source path;
2. proposed destination path;
3. action;
4. reason;
5. existing destination conflict, if any;
6. dependency or link that could break;
7. risk level;
8. whether owner approval or manual action is required.

Rules:
- Do not flatten the package. Preserve its directory structure in the source folder.
- Do not create duplicate idea banks, source registers, campaign registers, or competing canonical documents.
- Establish one canonical source of truth for each function.
- The existing project structure is authoritative for destination placement; do not invent paths if a matching canonical location exists.
- Antigravity is currently deferred and is NOT a prerequisite for OpenCode migration. Keep its adapter optional and inactive.
- Claude Code integration is optional; prepare compatible files only where safe and do not require Claude Code to run the OpenCode migration.
- VidIQ is optional until the user confirms access and checks credits. The plan must work without paid VidIQ calls.

## Phase E — Security and protected changes
Because a previous audit found unresolved MCP filesystem access and broad agent permissions, treat security as a hard migration constraint.

Do not modify, install, or activate any of the following during the execution stage without explicit owner/manual approval:
- `opencode.json`, `opencode.jsonc`, global OpenCode configuration, or MCP server configuration;
- any active `.opencode/agents/*.md` file or agent permission block;
- existing root `AGENTS.md` or any active instructions file that is loaded automatically;
- `.mcp.json`, secrets, OAuth credentials, tokens, or environment files;
- `03-الإنتاج/**`, `V001`, historical production folders, or actual media assets;
- YouTube account settings, publishing, scheduling, comments, or external platform changes.

For agent definitions and root instructions that need changes, create proposed patches in the plan or in a clearly named proposal area under `MIHWAR-OPENCODE-IMPLEMENTATION-KIT/MIHWAR-OS-SOURCE/_IMPLEMENTATION/PROPOSED-MANUAL-CHANGES/`. Do not place them in active configuration directories.

Do not use `filesystem_move_file`. Do not move or delete source files. Do not modify your own permissions or another agent's permissions.

## Phase F — Design the staged implementation plan
Create a complete native OpenCode Plan document for this migration. The built-in `plan` agent may write its own OpenCode plan file but must not edit ordinary project files. Report the exact native plan-file location. Also provide the complete Markdown plan in the response so it can be saved in the next stage. Do not try to bypass Plan-agent permissions.

The plan must contain:
1. executive summary and verified workspace roots;
2. exact source-file inventory;
3. current target structure relevant to migration;
4. source-to-destination mapping for every file;
5. canonical-file decisions and duplicate/conflict resolution;
6. implementation stages in dependency order;
7. proposed folder structure after migration;
8. skill and agent installation plan;
9. OpenCode-specific integration plan;
10. optional Claude Code integration plan;
11. deferred Antigravity integration plan;
12. VidIQ integration and cost-control plan (no paid use now);
13. security/manual-owner actions;
14. backup and rollback approach;
15. exact verification tests and expected results;
16. list of blocked or unresolved items;
17. owner approval checklist.

Every material statement must be tagged:
- `VERIFIED_FROM_FILE`
- `VERIFIED_FROM_TARGET`
- `INFERENCE`
- `NOT_VERIFIED`

## Backup and rollback plan requirements
The plan must:
- preserve the source package unchanged;
- list every target file that would be changed;
- recommend a timestamped backup of only the affected target files;
- use an existing Git repository if available, but never push to a remote;
- never back up or touch prohibited production paths as part of this migration;
- provide a rollback step for each migration stage.

## Required output in this response
After creating the native plan and presenting its full Markdown content, report:
- the plan path;
- number of source files inventoried;
- number of destination mappings;
- counts by action class;
- all conflicts;
- all protected/manual items;
- any unreadable or missing sources;
- the exact next action required from the owner.

## STOP CONDITION
STOP after producing the plan file and summary. Do not execute any migration step. Do not start campaign production. Wait for the owner's explicit approval of the plan.
