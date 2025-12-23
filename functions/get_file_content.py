import os
from config import *
from google.genai import types

def get_file_content(working_dir, file_path):
    try:
        abs_path = os.path.abspath(working_dir)
        target_file = os.path.normpath(os.path.join(abs_path, file_path))
        valid_target_file = os.path.commonpath([abs_path,target_file]) == abs_path
        if valid_target_file == False:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(target_file,"r") as f:
            content = f.read(CHAR_LIMIT)
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {CHAR_LIMIT} characters]'
            return content

    except Exception as e:
        return f"Error: {e}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Retrieves all content with in available data",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file in which the content is being requested",
            ),
        },
        required=["file_path"]
    ),
    
)
