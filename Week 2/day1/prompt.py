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
bad_prompt= " You are  you are support customer support task the responsibility. Okay the task is you need to classify it in three issues. That is technical, return or  biiling issues that is not there. The constraints will be it should be in the boundaries. Okay. It should classify into these three only Okay. The output format should be only in one word answer. And you need to classify it based on the 3 given categories. The classification. Zero and, for example, if the user is asking, I have technical issue from many days and I want refund. Then you need to classify for the refund, okay, . Something that is unrelated to the classifciation. You need to classify it like this is not our issue and we cant help sorry"

question = "Do you know virat kohli"
messages = [{"role": "system", "content": bad_prompt}, {"role": "user", "content": question}]
response = Client.chat.completions.create(model=model, messages=messages)
print(response.choices[0].message.content)