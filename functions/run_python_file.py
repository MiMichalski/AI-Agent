import os, subprocess, sys
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    working_dir = os.path.abspath(working_directory)
    filepath = os.path.abspath(os.path.join(working_directory, file_path))

    if not filepath.startswith(working_dir + os.sep):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(filepath):
        return f'Error: File "{file_path}" not found.'
    
    if not filepath.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    arguments = [sys.executable ,filepath]
    if len(args) > 0:
        arguments.extend(args)

    try:
        result = subprocess.run(arguments, capture_output=True, timeout=30, cwd=working_dir, text=True)
    except Exception as e:
        return f"Error: executing Python file: {e}"

    return f'STDOUT: {result.stdout}\nSTDERR: {result.stderr} {f'\nProcess exited with code {result.returncode}' if result.returncode != 0 else ""}' if (len(result.stdout) + len(result.stderr)) != 0 else "No output produced"
    
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python script with specified arguments, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Relative path to the python executable script. Must be provided.",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="List of arguments the script will be run with.",
            ),
        },
    ),
)