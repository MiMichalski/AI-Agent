import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    filepath = os.path.abspath(os.path.join(working_directory, directory)) + os.sep
    working_dir = os.path.abspath(working_directory)

    #print(filepath + " - " + working_dir)

    if not filepath.startswith(working_dir + os.sep):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    if not os.path.isdir(filepath):
        return f'Error: "{directory}" is not a directory'
    
    directory_contents = os.listdir(filepath)
    
    directory_content = ""
    for entry in directory_contents:
        try:
            directory_content += f'- {entry}: file_size={os.path.getsize(os.path.join(filepath, entry))} bytes, is_dir={os.path.isdir(os.path.join(filepath, entry))}\n'
        except Exception as e:
            return f'Error: {e}'
        
    return directory_content

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)