import subprocess
from .results import ToolResult

def run_tool(command: list[str], tool:str,timeout: int = 300) -> ToolResult:
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=timeout)

        return ToolResult(
            tool=tool,
            command=command,
            returncode=result.returncode,
            stdout=result.stdout,
            stderr=result.stderr,
            success=result.returncode == 0,
            error=None if result.returncode == 0 else result.stderr
)
       
    except FileNotFoundError as exc:
        error=str(exc)
        return ToolResult(
            tool=tool,
            command=command,
            returncode=None,
            stdout="",
            stderr=str(exc),
            success=False,
            error=error,
        )
        
    except subprocess.TimeoutExpired as exc:
        error=str(exc)
        return ToolResult(
            tool=tool,
            command=command,
            returncode=None,
            stdout="",
            stderr=str(exc),
            success=False,
            error=error,
        )