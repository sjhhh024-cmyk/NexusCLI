# NexusCLI Design

Date: 2026-01-20

## Goals
- Provide a Windows desktop GUI that manages multiple CLI tools.
- Offer an IDE-like layout: editor, terminal, and chat panel.
- Support CLI onboarding, configuration, skill and MCP import, and command menus.
- Enable multi-tab sessions and a coordination mode with role-based workflows.
- Track command execution and file changes per workspace.

## Non-goals (MVP)
- macOS and Linux support.
- Built-in local model runtime.
- Full IDE replacement (debugger, language server integration).

## MVP Scope and Priorities
Priority order: 1) CLI scan and onboarding, 3) Terminal and command execution, 4) Skills/MCP manager, 2) Config editor, 5) Workspace/project manager.

## Supported CLIs (MVP)
- codex
- claudecode
- gemini

Planned later: agent-browser.

## Key Requirements
### UI and Layout
- Single window with multi-tab sessions.
- Tabs can be assigned a CLI and a role.
- Buttons/menus for CLI-specific commands.
- Chat panel is bound to a CLI session and shows the CLI output.

### CLI Sessions
- Default to long-lived interactive sessions.
- If a CLI does not support sessions, auto fall back to one-shot execution and show a warning.
- Users can customize startup command, args, env vars, and working directory.

### Command Menus (Codex)
- Grouping: Session, Config, Tools, System (bilingual labels).
- Example commands:
  - Session: /new, /resume, /fork, /compact
  - Config: /model, /approvals, /experimental
  - Tools: /skills, /mcp, /diff, /mention, /status, /ps
  - System: /logout, /quit, /exit, /feedback

### Config Management
- Formats: JSON, YAML, TOML.
- Auto-detect common config paths, else prompt user.
- Store project config in .nexuscli/ inside workspace.
- Default schema templates for each CLI, with user-defined extensions.

### Skills and MCP
- Auto-scan known directories plus user-added scan roots.
- If skills are not found, allow manual entry.
- Import from GitHub (repo + path) and from local path.

### Coordination Mode
- Two modes: Single-CLI mode and Coordination mode.
- Each mode supports auto and semi-auto execution.
- Prebuilt role template: Product Manager, Tech Lead, Frontend, Backend, Integration, QA, Release.
- Default CLI binding is codex for all roles, user configurable.
- Workflow template (auto mode) based on the provided 8-step collaboration rules.

### Change Tracking
- Track file changes within workspace.
- If workspace is a git repo, show git diff and changed files.
- Optional global tracking, disabled by default.

### Credentials and Models
- Default storage: Windows Credential Manager.
- Optional: plain text config or app-level encryption.
- Custom cloud model config with OpenAI, Anthropic, and Google compatible formats.

### Install/Update
- Default: connect to already installed CLIs.
- Optional install/update via npm/pip/cargo or custom CLI scripts.

## Architecture
- Desktop shell: PySide6 + QWebEngineView.
- Web UI: React + Vite with Monaco editor and xterm.js.
- IPC bridge: Qt WebChannel for requests and responses, optional WebSocket for streaming logs.

### Core Components
- Adapter Registry: CLI metadata, command templates, config schemas.
- Session Manager: process lifecycle, pty handling, output routing.
- Terminal Bridge: stdout/stderr streaming to xterm.js.
- Chat Router: user input to CLI, output to chat panel.
- Workflow Orchestrator: role assignments, step execution, cross-tab routing.
- Config Manager: read/write/validate JSON/YAML/TOML.
- Credential Store: Windows Credential Manager integration.
- Skill/MCP Manager: scan, import, and registry.
- Change Tracker: file watcher + git diff.

## Data Flow
1) User selects workspace and CLI in a tab.
2) UI sends start command to Session Manager.
3) Session Manager starts process and binds IO streams.
4) User messages go to CLI; output is split to Terminal and Chat.
5) Change Tracker updates file and git diffs for the workspace.
6) Coordination mode triggers workflow steps across tabs.

## Error Handling
- Session start failures surface in UI with retry.
- Timeouts and unexpected exits are logged with exit code.
- If command templates are invalid, fall back to direct CLI input.
- If session mode unsupported, auto switch to one-shot and warn.

## Testing
- Unit tests: adapter parsing, schema validation, command templating.
- Integration tests: fake CLI for session/one-shot behaviors.
- Manual smoke tests: onboarding, config edit, command execution, skill import, workflow run.

## Milestones
- M0: Repo + app shell + IPC skeleton.
- M1: Tabs + terminal rendering.
- M2: Codex adapter + session manager.
- M3: Config manager + credential store.
- M4: Skills/MCP manager.
- M5: Coordination workflow + role config UI.
- M6: Packaging (exe + source) and docs.

## Open Questions
- Python pty library choice on Windows.
- Command menu auto-generation from CLI help.
- Packaging pipeline (PyInstaller vs other).
