import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

def main():
        
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)

    # Check if API key loaded correctly
    '''
    if not api_key:
        print("Warning: GEMINI_API_KEY is not set!")
    else:
        print("API key loaded successfully.")
    '''
    if len(sys.argv) < 2:
        print("Please provide a prompt or question inside quotation marks.")
        print('Example: python main.py "What is love?"')
        sys.exit(1)

    user_prompt = sys.argv[1]
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
    )

    if "--verbose" in sys.argv:
        print(f'User prompt: {user_prompt}\nPrompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}')

    print(response.text)


if __name__ == "__main__":
    main()