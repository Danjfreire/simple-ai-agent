import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.call_function import call_function, available_functions
from prompts import system_prompt

def main():
    load_dotenv()

    if len(sys.argv) < 2:
        print("Usage: uv run main.py <prompt>")
        sys.exit(1)

    verbose = "--verbose" in sys.argv

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    prompt = sys.argv[1]
    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)])
    ]

    MAX_ITERATIONS = 20
    iters = 0

    while True:
        if iters == MAX_ITERATIONS:
            print(f"Maximum iterations {MAX_ITERATIONS} reached")
            sys.exit(1)
        
        try:
            final_response = generate_content(client, messages, verbose)
            if final_response:
                print("final response:")
                print(final_response)
                break
        except Exception as e:
            print(f"Error in generate_content: {e}")


def generate_content(client: genai.Client, messages: list[types.Content], verbose):
        response = client.models.generate_content(
        model="gemini-2.0-flash-001", 
        contents=messages, 
        config=types.GenerateContentConfig(system_instruction=system_prompt, tools=[available_functions]),
        )

        if verbose:
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        
        # add candidate responses to message history
        if response.candidates:
            for candidate in response.candidates:
                function_call_content = candidate.content
                messages.append(function_call_content)

        # if no function call is made, return the actual result
        if not response.function_calls:
            return response.text
        
        function_responses = []
        for function_call_part in response.function_calls:
            function_result = call_function(function_call_part, verbose)

            if not function_result.parts or not function_result.parts[0].function_response:
                raise Exception('empty function call result')
            
            if verbose:
                print(f"-> {function_result.parts[0].function_response.response}")
            function_responses.append(function_result.parts[0])
        
        if not function_responses:
            raise Exception('no function responses generated, exiting.')
        
        messages.append(types.Content(role="tool", parts=function_responses))

if __name__ == "__main__":
    main()

            





