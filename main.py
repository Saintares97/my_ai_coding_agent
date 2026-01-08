import argparse
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

def main():
    parser = argparse.ArgumentParser(description="AI Code Assistant")
    parser.add_argument("user_prompt", type=str, help="Prompt to send to Gemini")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)

    # Check if API key loaded correctly
    
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY not found. Did you create a .env file and set GEMINI_API_KEY?")
    

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=args.user_prompt,
    )
    usage = response.usage_metadata

    if not usage:
        raise RuntimeError("There likely was a failed API request")

    
    print("Prompt tokens:", usage.prompt_token_count)
    print("Response tokens:", usage.candidates_token_count)
    print("Response:")
    print(response.text)


if __name__ == "__main__":
    main()