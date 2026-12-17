import os


def write_file(working_directory: str, file_path: str, content: str) -> str:

    try:    
        ab_working_directory=os.path.abspath(working_directory)
        target=os.path.normpath(os.path.join(ab_working_directory, file_path))
        valid_target=os.path.commonpath([ab_working_directory, target])== ab_working_directory
        if not valid_target:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        #return f'Success: "{directory}" is within the working directory'
        os.makedirs(os.path.dirname(target), exist_ok=True)

        with open(target, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"

    return content


schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes content to file.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path of the file",
                },
                "content": {
                    "type": "string",
                    "description": "Content to write"
                }
            },
            "required": ["file_path", "content"]
        },
    },
}