import os
from google.genai import types

def write_file(working_directory, file_path, content):

    working_dir = os.path.abspath(working_directory)
    filepath = os.path.abspath(os.path.join(working_directory, file_path))

    if not filepath.startswith(working_dir + os.sep):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(os.path.dirname(filepath)):
        try:
            os.makedirs(os.path.dirname(filepath))
        except Exception as e:
            return f'Error: {e}'
        
    try: 
        with open(filepath, "w") as file:
            file.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {e}' 
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes text directly to the specified file, if the file or the path to it doesn't exist, creates the path and file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Relative path to the file. Must be provided.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="New contents of the file that is to be written to it. Overwrites the existing data inside the file if previously there.",
            ),
        },
    ),
)