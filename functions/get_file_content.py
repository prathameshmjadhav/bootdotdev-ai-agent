import os

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads the contents of the specified file",
        "parameters": {
            "type": "object",
            "properties": {
                "working_directory": {
                    "type": "string",
                    "description": "specifies the directory it should work in",
                },
                "file_path": {
                    "type": "string",
                    "description": "specifies the name of the directory from which the content needs to be read",
                },
            },
        },
    },
}


def get_file_content(working_directory: str, file_path: str) -> str:

    abs_working_directory = os.path.abspath(working_directory)
    full_path = os.path.join(abs_working_directory, file_path)
    normalize_path = os.path.normpath(full_path)
    target_file = normalize_path

    is_valid_path = (
        os.path.commonpath([abs_working_directory, target_file])
        == abs_working_directory
    )

    try:
        if not is_valid_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if os.path.isfile(target_file):
            f'Error: File not found or is not a regular file: "{file_path}"'

        MAX_CHARS = 10000

        with open(target_file, "r") as f:
            file_contents = f.read(MAX_CHARS)

            if f.read(1):
                file_contents += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )
        return file_contents

    except Exception as e:
        return f"Error: Something is not right {e}"
