import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys
import argparse
import functions.config
from functions.get_files_info import schema_get_files_info
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from functions.get_file_content import schema_get_file_content
from functions.call_function import call_function

def main():
    parser = argparse.ArgumentParser(prog="ai-agent", description="Coding helper agent", epilog="Maybe later will be added")
    parser.add_argument('prompt')
    parser.add_argument('-v', '--verbose', action='store_true')
    parser.add_argument('-o', '--offline', action='store_true')
    args = parser.parse_args()

    if len(sys.argv) <= 1:
        print("Request needs to follow the script name.")
        sys.exit(1)

    prompt = args.prompt
    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)]),
                ]

    if args.offline:
        print(prompt)
        sys.exit(0)

    available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file, 
        schema_run_python_file
        ]
    )
    
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    
    attempt = 0
    while attempt < 20:
        response = client.models.generate_content(model="gemini-2.0-flash-001", 
                                                contents=messages, 
                                                config=types.GenerateContentConfig(tools=[available_functions], 
                                                                                    system_instruction=functions.config.SYSTEM_PROMPT),
                                                )
        
        for candidate in response.candidates:
            messages.append(candidate.content)
        
        if response.function_calls is not None:
            for call in response.function_calls:
                #print(f"Calling function: {call.name}({call.args})")
                
                try:
                    function_result = call_function(call, args.verbose)
                except Exception as e:
                    print(f"Error: {e}")
                
                if function_result.parts[0].function_response.response is None:
                    raise Exception("Fatal: Output was eaten")
                elif args.verbose:
                    print(f"-> {function_result.parts[0].function_response.response}")

                messages.append(types.Content(role="user", parts=[types.Part(text=function_result.parts[0].function_response.response["result"])]))

#        if response.text is not None and response.function_calls is None:
        if response.function_calls is None:
            print(response.text)
            break

        if args.verbose:
            print(f"User prompt: {prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        
        attempt += 1



if __name__ == "__main__":
    main()
