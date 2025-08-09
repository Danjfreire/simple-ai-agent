from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info 
from functions.run_python import run_python_file 
from functions.write_file import write_file 
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python import schema_run_python_file 
from functions.write_file import schema_write_file 

available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_write_file,
            schema_get_file_content,
            schema_run_python_file
        ]
    )

def call_function(function_call_part:types.FunctionCall, verbose=False):
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    
    working_dir = "./calculator"

    functions_dict = {
        "get_file_content": get_file_content,
        "get_files_info": get_files_info,
        "run_python_file" : run_python_file,
        "write_file": write_file
    }

    function_name = function_call_part.name
    function_call_part.args["working_directory"] = working_dir

    if not function_name in functions_dict:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )
    
    function = functions_dict[function_name]

    function_result = function(**function_call_part.args)

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
)
