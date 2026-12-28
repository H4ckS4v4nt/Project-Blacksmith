import subprocess

def run_tool(command: list[str], timeout: int = 300):
    subprocess.run(command, timeout=timeout, check=True, text=True, capture_output=True
    )