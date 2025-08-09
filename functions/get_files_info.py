import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    full_path = os.path.join(working_directory, directory)
    # print(f"full path is:{os.path.abspath(full_path)}")
    # print(f"working directory is {working_directory}")

    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    if not os.path.isdir(full_path):
        return f'Error: "{directory}" is not a directory'
    
    try:
        contents = os.listdir(full_path)

        files_info = []
        for content in contents:
            filePath = full_path + "/" + content
            files_info.append( f"- {content}: file_size={os.path.getsize(filename=filePath)} bytes, is_dir={os.path.isdir(filePath)}\n")

        return "\n".join(files_info)
    except Exception as e:
        return f"error listing files: {e}"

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
        required=["directory"]
    ),
)