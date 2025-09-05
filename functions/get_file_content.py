import os
import functions.config as config
from google.genai import types

def get_file_content(working_directory, file_path):
    working_dir = os.path.abspath(working_directory)
    filepath = os.path.abspath(os.path.join(working_directory, file_path))

    if not filepath.startswith(working_dir + os.sep):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(filepath):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    try:
        with open(filepath, "r") as file:
            file_contents = file.read(config.MAX_CHARS)
    except Exception as e:
        return f'Error: {e}'

    if len(file_contents) == config.MAX_CHARS:
        file_contents += f'\n[...File "{file_path}" truncated at {config.MAX_CHARS} characters]'

    return file_contents

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the contents of the specified file, constrained to 10000 characters, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Relative path to the file. Must be provided.",
            ),
        },
    ),
)