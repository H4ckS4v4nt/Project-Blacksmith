import shutil
from recon.core.registry import TOOL_REGISTRY

def check_tool(tool_name: str) -> str | None:
    return shutil.which(tool_name)

def check_tools(tools: list[str]) -> dict[str,str | None]:
    return {tool: check_tool(tool) for tool in tools}

def check_registered_tools() -> dict[str,str | None]:
    return check_tools(list(TOOL_REGISTRY.keys()))

def get_tool_status() -> dict[str, dict[str, str | bool | None]]:
    status = {}
    paths = check_registered_tools()

    for tool, info in TOOL_REGISTRY.items():
        path = paths.get(tool)

        status[tool] = {
            "name": info["name"],
            "description": info["description"],
            "path": path,
            "available": path is not None
        }

    return status