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
prompt1 = "hi"
prompt2 ="What is indian economy falling detail answer"
prompt3="desribe a big data"
prompts =[prompt1, prompt2, prompt3]
for prompt in prompts:
    message =[
        {
            "role":role,
            "content":prompt
        }
    ]
    response = Client.chat.completions.create(model=model, messages=message,max_tokens=100)
    print(response.choices[0].message.content) 
    usage =response.usage
    print(f"Prompt Tokens: {usage.prompt_tokens}, Completion Tokens: {usage.completion_tokens}, Total Tokens: {usage.total_tokens},Finish reason: {response.choices[0].finish_reason}       ")    