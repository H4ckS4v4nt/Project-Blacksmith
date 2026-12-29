from dataclasses import dataclass

@dataclass
class ToolResult:
    tool: str
    command: list[str]
    returncode: int | None
    stdout: str
    stderr: str
    success: bool
    error: str | None = None