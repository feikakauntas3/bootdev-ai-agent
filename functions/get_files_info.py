import os


def get_files_info(working_directory: str, directory: str = ".") -> str:

    ab_working_directory=os.path.abspath(working_directory)
    target_dir=os.path.normpath(os.path.join(ab_working_directory, directory))
    valid_target_dir=os.path.commonpath([ab_working_directory, target_dir])== ab_working_directory
    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    #return f'Success: "{directory}" is within the working directory'
    
    try:
        analysis=""
        items = os.listdir(target_dir)
        for item in items:
            f = os.path.join(target_dir, item)
            analysis+=f"  - {f.split("/")[-1]}: file_size={os.path.getsize(f)}, is_dir={os.path.isdir(f)}\n"
        return analysis

    except Exception as e:
        print(f"Error: {e}")

        


schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}