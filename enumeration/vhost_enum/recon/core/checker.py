import shutil

def check_tool(tool_name: str) -> str | None:
    return shutil.which(tool_name)

def check_tools(tools: list[str]) -> dict[str,str | None]:
    return {tool: check_tool(tool) for tool in tools}