import argparse
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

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
    

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
    )
    usage = response.usage_metadata

    if not usage:
        raise RuntimeError("There likely was a failed API request")

    if args.verbose:
        print("Prompt tokens:", usage.prompt_token_count)
        print("Response tokens:", usage.candidates_token_count)
        
    print("Response:")
    print(response.text)


if __name__ == "__main__":
    main()