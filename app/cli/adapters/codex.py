from app.cli.types import CliAdapter, CliCommand, CliCommandGroup


def build_codex_adapter() -> CliAdapter:
    return CliAdapter(
        key="codex",
        label="Codex",
        command=["codex"],
        groups=[
            CliCommandGroup(
                id="session",
                label_en="Session",
                label_zh="Session",
                commands=[
                    CliCommand("new", "New", "New", "/new"),
                    CliCommand("resume", "Resume", "Resume", "/resume"),
                    CliCommand("fork", "Fork", "Fork", "/fork"),
                    CliCommand("compact", "Compact", "Compact", "/compact"),
                ],
            ),
            CliCommandGroup(
                id="config",
                label_en="Config",
                label_zh="Config",
                commands=[
                    CliCommand("model", "Model", "Model", "/model"),
                    CliCommand("approvals", "Approvals", "Approvals", "/approvals"),
                    CliCommand(
                        "experimental",
                        "Experimental",
                        "Experimental",
                        "/experimental",
                    ),
                ],
            ),
            CliCommandGroup(
                id="tools",
                label_en="Tools",
                label_zh="Tools",
                commands=[
                    CliCommand("skills", "Skills", "Skills", "/skills"),
                    CliCommand("mcp", "MCP", "MCP", "/mcp"),
                    CliCommand("diff", "Diff", "Diff", "/diff"),
                    CliCommand("mention", "Mention", "Mention", "/mention"),
                    CliCommand("status", "Status", "Status", "/status"),
                    CliCommand("ps", "PS", "PS", "/ps"),
                ],
            ),
            CliCommandGroup(
                id="system",
                label_en="System",
                label_zh="System",
                commands=[
                    CliCommand("logout", "Logout", "Logout", "/logout"),
                    CliCommand("quit", "Quit", "Quit", "/quit"),
                    CliCommand("exit", "Exit", "Exit", "/exit"),
                    CliCommand("feedback", "Feedback", "Feedback", "/feedback"),
                ],
            ),
        ],
    )
