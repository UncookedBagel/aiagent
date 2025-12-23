import os
import subprocess
from google.genai import types

def run_python_file(working_dir, file_path, args=None):
    try:
        abs_path = os.path.abspath(working_dir)
        target_path = os.path.normpath(os.path.join(abs_path,file_path))
        valid_file_path = os.path.commonpath([abs_path,target_path]) == abs_path

        if valid_file_path == False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_path]
        if args != None:
            command.extend(args)
        result = subprocess.run(command,capture_output=True,timeout=30,text=True)
        if result.returncode != 0:
            return f'Process exited with code {result.returncode}'
        if result.stdout == "" and result.stderr == "":
            return 'No output produced'
        output = f"STDOUT: {result.stdout}\nSTDERR: {result.stderr}\n"
        return output

    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run the user defined Python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to run",
                ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Add optional arguments if needed"
            ),
            
        },
        required=["file_path"]
     ),
)
