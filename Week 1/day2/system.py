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
message ={
"role" : "user",
"content" : "suggest me a name for my boy baby one name only"
}

message_system={
    "role":"system",
    "content":"You are strict office manager"

}
messages = [message_system,message]
response = Client.chat.completions.create(model=model, messages=messages,temperature =2)
print(response.choices[0].message.content)