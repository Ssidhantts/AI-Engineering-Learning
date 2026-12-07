import os
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, fields

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not  my_api_key:
    raise ValueError("API KEY NOT FOUND")


client =Groq(api_key=my_api_key)
model="openai/gpt-oss-20b"

#### making function to get response according to prompt

def llm_ans(prompt):
    message={
    "role":"user",
    "content":"prompt"
    }
    messages=[message]
    response=client.chat.completions.create(model=model,messages=messages)
    ans=response.choices[0].message.content
    return ans


bad_prompt = """ This is a Student complain:
MY Hieght is soo short"""

print(llm_ans(bad_prompt))


good_prompt = """ This is a Student complain:
MY Hieght is ahort tell me exercises and tips to increase the hieght"""

print(llm_ans(good_prompt))