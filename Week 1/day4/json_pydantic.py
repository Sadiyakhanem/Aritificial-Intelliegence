import os
from pathlib import Path
from pydantic import BaseModel

from dotenv import load_dotenv
from groq import Groq
load_dotenv()
my_api_key = os.getenv("groq_api")
if not my_api_key:
    raise ValueError("API key not found. Please set the 'groq_api' environment variable.")
Client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-20b"
class Ticket(BaseModel):
    name:str
    complaint:str
    email:str
    number:int
schema=Ticket.model_json_schema()

response_format = {
    "type": "json_schema",
    "json_schema": {
        "name": "ticket",
        "schema": schema
    }
}
role = "user"
text = "my name is sadiya my complaint is phn not working email abc@gmail.com,number is 9392 and adrress is 998 madhyapur "
system_prompt = f"""Extract the name, complaint, email, number and address  from the following text: {text} and return in json format"""
message_system = [{"role": "system", "content": system_prompt}]
message=[{"role":"user","content":text}]

messages = message_system+message
response = Client.chat.completions.create(model=model, messages=messages, response_format=response_format)
answer = response.choices[0].message.content
print()
import json
raw_json=answer
data_file=json.loads(raw_json)
ticket = Ticket(**data_file)
print(ticket.name)
print(ticket.complaint)
print(ticket.email)