import os
from google.genai import types

def write_file(working_dir, file_path, content):
    try:
        abs_path = os.path.abspath(working_dir)
        target_file = os.path.normpath(os.path.join(abs_path, file_path))
        valid_target_file = os.path.commonpath([abs_path,target_file]) == abs_path
        if valid_target_file == False:
            return f'Error: Cannot write "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(os.path.dirname(target_file),exist_ok=True)

        with open(target_file,"w") as f:
            new_content = f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"


schema_write_file =  types.FunctionDeclaration(
    name = "write_file",
    description = "Write a file to a directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory in which to write the file"
                ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content in which to write in th file"
            ),
        },
        required=["file_path", "content"]
    ),

)