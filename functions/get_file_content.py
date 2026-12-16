import os


def get_file_content(working_directory: str, file_path: str) -> str:
        
    try:    
        ab_working_directory=os.path.abspath(working_directory)
        target=os.path.normpath(os.path.join(ab_working_directory, file_path))
        valid_target=os.path.commonpath([ab_working_directory, target])== ab_working_directory
        if not valid_target:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        #return f'Success: "{directory}" is within the working directory'

        with open(target) as f:
            content=f.read(10000)
            if f.read(1):
                content += f'[...File "{file_path}" truncated at 10000 characters]'
    except Exception as e:
        return f"Error: {e}"

    return content