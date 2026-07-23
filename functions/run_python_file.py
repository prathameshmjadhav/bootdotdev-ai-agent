import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs the specified python file",
        "parameters": {
            "type": "object",
            "properties": {
                "working_directory": {
                    "type": "string",
                    "description": "specifies the directory it should work in",
                },
                "file_path": {
                    "type": "string",
                    "description": "File which needs to be run",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Any additional arguments which needs to be passed after the command",
                },
            },
            "required": ["working_directory", "file_path"],
        },
    },
}


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:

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
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]

        if args:
            command.extend(args)

        subprocess_obj = subprocess.run(command, timeout=30, text=True)

        output_str = ""

        if subprocess_obj.returncode != 0:
            output_str += f"Process exited with code {subprocess_obj.returncode}"

        if subprocess_obj.stdout == "" and subprocess_obj.stderr == "":
            output_str += f"No output produced"

        else:
            output_str += (
                f"STDOUT:{subprocess_obj.stdout}\nSTDERR:{subprocess_obj.stderr}"
            )

        return output_str

    except Exception as e:
        return f"Error: Executing Python file: {e}"
