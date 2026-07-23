import os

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
                "working_directory": {
                    "type": "string",
                    "description": "Directory from which the project is",
                },
            },
        },
    },
}


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)  # gets the absolute path

        full_path = os.path.join(working_dir_abs, directory)  # gets the full path
        norm_path = os.path.normpath(
            full_path
        )  # normalizes the path.. for eg prevents this from happening /home/path/..
        target_dir = norm_path

        # Will be True or False
        valid_target_dir = (
            os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        )

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        result_string = f"Result for {directory} directory:"

        for file in os.listdir(target_dir):
            filesize = os.path.getsize(os.path.join(target_dir, file))
            isdir = os.path.isdir((os.path.join(target_dir, file)))

            result_string += (
                f"\n     - {file}: file_size={filesize} bytes, is_dir={isdir}"
            )
        return result_string

        # if os.path.isdir(target_dir):
        #     return f'Success: "{directory}" is within the working directory'

    except Exception as e:
        return f"Error: Something is not right. {e}"
