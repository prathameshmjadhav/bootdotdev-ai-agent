import os


def write_file(working_directory: str, file_path: str, content: str) -> str:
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

        if os.path.isdir(target_file):
            f'Error: Cannot write to "{file_path}" as it is a directory'

        target_dir = os.path.dirname(target_file)
        os.makedirs(target_dir, exist_ok=True)

        with open(target_file, "w") as f:
            f.write(content)

        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )

    except Exception as e:
        return f"Error: Something is not right. {e}"


print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
