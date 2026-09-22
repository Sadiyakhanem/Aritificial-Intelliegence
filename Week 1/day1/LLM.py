import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq
load_dotenv()
my_api_key = os.getenv("groq_api")
if not my_api_key:
    raise ValueError("API key not found. Please set the 'groq_api' environment variable.")
Client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-20b"
role = "user"
prompt = "Do you TJ Sadiya Khanem search in the linkedin if possible"
messages = [{"role": role, "content": prompt}]
response = Client.chat.completions.create(model=model, messages=messages)
print(response.choices[0].message.content)