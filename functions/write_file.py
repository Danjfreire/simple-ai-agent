import os

def write_file(working_directory, file_path, content):
    full_path =os.path.abspath(os.path.join(working_directory,file_path))
    working_directory_path = os.path.abspath(working_directory)

    if not full_path.startswith(working_directory_path):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    with open(full_path, "w") as file:
        file.write(content)
    
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'


