import os
from google.genai import types

def get_files_info(working_dir, directory="."):
    try:
        abs_path = os.path.abspath(working_dir)
        target_path = os.path.normpath(os.path.join(abs_path, directory))
    
        valid_target_dir = os.path.commonpath([abs_path, target_path]) == abs_path
        if valid_target_dir == False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if os.path.isdir(target_path) == False:
            return f'Error: "{directory}" is not a directory'
        dir_list = os.listdir(target_path)
        file_info = []
    
        for file in dir_list:
            full_path = os.path.join(target_path, file)
            size = os.path.getsize(full_path)
            is_dir= os.path.isdir(full_path)
            file_info.append(f'- {file}: file_size={size} bytes, is_dir={is_dir}')
        return "\n".join(file_info)
    except Exception as e:
        return f'Error: {e}'
    
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
        

