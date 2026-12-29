import subprocess

def run_tool(command: list[str], timeout: int = 300):
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=timeout)

        if result.returncode == 0:
            print("Command completed successfully.")
        else:
            print("Command failed" )
            print(result.stderr)

        return result
       
    except FileNotFoundError:
        print(f"Command not found: {command[0]}")
        return None
    except subprocess.TimeoutExpired:
        print(f"Command timed out after {timeout} seconds: {' '.join(command)}")
        return None