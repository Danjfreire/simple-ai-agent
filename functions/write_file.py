import os
from google.genai import types

def write_file(working_directory, file_path, content):
    full_path =os.path.abspath(os.path.join(working_directory,file_path))
    working_directory_path = os.path.abspath(working_directory)

    if not full_path.startswith(working_directory_path):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    with open(full_path, "w") as file:
        file.write(content)
    
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file in the specified file path, it creates the file if the file doesn't exists",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to be written to the file",
            ),
        },
        required=["file_path"]
    ),
)


