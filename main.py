import argparse
import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function


def main():
    parser = argparse.ArgumentParser(description="AI Code Assistant")
    parser.add_argument("user_prompt", type=str, help="Prompt to send to Gemini")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("GEMINI_API_KEY not found. Did you create a .env file and set GEMINI_API_KEY?")

    client = genai.Client(api_key=api_key)
    
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
    
    for i in range(20):

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt
            ),
        )
        usage = response.usage_metadata

        if not usage:
            raise RuntimeError("There likely was a failed API request")

        if args.verbose:
            print("Prompt tokens:", usage.prompt_token_count)
            print("Response tokens:", usage.candidates_token_count)

        for candidate in response.candidates:
            messages.append(candidate.content)

        if not response.function_calls:
            print("Response:")
            print(response.text)
            return

        else:
            function_results = []
            for function_call in response.function_calls:
                function_call_result = call_function(function_call, verbose=args.verbose)

                if not function_call_result.parts:
                    raise RuntimeError("Function call return no parts")
                
                part = function_call_result.parts[0]
                func_response = part.function_response

                if func_response is None:
                    raise RuntimeError("Function call returned no function_response")

                if func_response.response is None:
                    raise RuntimeError("Function call returned no response payload")

                function_results.append(part)

                if args.verbose:
                    print(f"-> {func_response.response}")
            messages.append(types.Content(role="user", parts=function_results))
    print("Agent stopped after 20 iterations without a final response.")
    sys.exit(1)

if __name__ == "__main__":
    main()