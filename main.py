import os
import sys
from dotenv import load_dotenv
from google import genai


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

response = client.models.generate_content(model="gemini-2.0-flash-001", contents=sys.argv[1])

print(response.text)
print(f'Prompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}')