import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:

    try:    
        ab_working_directory=os.path.abspath(working_directory)
        target=os.path.normpath(os.path.join(ab_working_directory, file_path))
        valid_target=os.path.commonpath([ab_working_directory, target])== ab_working_directory
        if not valid_target:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py") and not file_path.endswith(".py/"):
            return f'Error: "{file_path}" is not a Python file'

    

        command = ["python", target]
        if args:
            command.extend(args)

        run=subprocess.run(command, cwd=ab_working_directory, capture_output=True, text=True, timeout=30)

        value=[]
        if run.returncode!=0:
            value.append(f'Process exited with code {run.returncode}')
        if not run.stdout and not run.stderr:
            value.append("No output produced")
        else:
            value.append(f"STDOUT: {run.stdout if run.stdout else ''}")
            value.append(f"STDERR: {run.stderr if run.stderr else ''}")
            
        return "\n".join(value)+"\n"


    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs file.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path of the file",
                },
                "args": {
                    "type": "array",
                    "items": "string",
                    "description": "The list of optional args to pass"
                }
            },
            "required": ["file_path"]
        },
    },
}