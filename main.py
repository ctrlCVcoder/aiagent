import sys
import os
from config import system_prompt
from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file_content import schema_write_file, write_file
from google import genai
from google.genai import types
from dotenv import load_dotenv


def main():

    available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ]
    )

    files_info = get_files_info("./calculator")
    system_prompt = f"""
    You are a helpful AI coding agent.
    
    You are working in the following directory structure:
    {files_info}
    
    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:
    
    - List files and directories
    - Read file contents
    - Execute Python files with optional arguments
    - Write or overwrite files
    
    All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    
    If you are asked to fix a bug or implement a feature, FIRST explore the codebase to understand the context. List files, read relevant code, and THEN propose a fix. Do not assume the bug is in a standalone script unless specified.
    """

    load_dotenv()

    verbose = "--verbose" in sys.argv
    args = []
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)

    if not args:
        print("AI Code Assistant")
        print('\nUsage: python main.py "your prompt here" [--verbose]')
        print('Example: python main.py "How do I build a calculator app?"')
        sys.exit(1)

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    user_prompt = " ".join(args)

    if verbose:
        print(f"User prompt: {user_prompt}\n")

    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)]),]

    function_responses = []
    generate_content(client, messages, verbose, available_functions, system_prompt)


def generate_content(client, messages, verbose, tools, system_instruction):    
    # Creating a 20 history of messages loop
    try:
        for _ in range(20):
            response = client.models.generate_content(
                model="gemini-2.0-flash-001",
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[tools], system_instruction=system_instruction
                ),
            )
            
            if verbose:
                print("Prompt tokens:", response.usage_metadata.prompt_token_count)
                print("Response tokens:", response.usage_metadata.candidates_token_count)
            
            # Add the model's response to history
            if response.candidates:
                messages.append(response.candidates[0].content)

            if response.function_calls:
                function_responses_parts = []
                for function_call_part in response.function_calls:
                    function_call_result = call_function(function_call_part, verbose)
                    if not (hasattr(function_call_result, 'parts') and
                            len(function_call_result.parts) > 0 and
                            hasattr(function_call_result.parts[0], 'function_response') and
                            hasattr(function_call_result.parts[0].function_response, 'response')):
                        raise RuntimeError("Function call result does not contain a valid function_response.")
                    
                    function_responses_parts.append(function_call_result.parts[0])
                    
                    if verbose:
                        print(f"-> {function_call_result.parts[0].function_response.response}")
                
                # Add function responses to history as a USER message (per instructions)
                messages.append(types.Content(role="user", parts=function_responses_parts))
            elif response.text:
                print("Response:")
                print(response.text)
                break
            else:
                # No text and no function calls?
                break
                
    except Exception as e:
        print(f"Error in generation loop: {e}")

def call_function(function_call_part, verbose=False):
    function_map = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }
    
    function_name = function_call_part.name
    function_args = function_call_part.args
    
    if verbose:
        print(f"Calling function: {function_name}({function_args})")
    else:
        print(f" - Calling function: {function_name}") 

    function_args["working_directory"] = "./calculator"

    if function_name not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )
    
    try:
        function_result = function_map[function_name](**function_args)
    except Exception as e:
        function_result = f"Error executing function: {e}"

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )

if __name__ == "__main__":
    main()