#Importing Essential Libraries
import os
import pathlib
from dotenv import load_dotenv
from groq import Groq

#Loading Api key 
load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

#Raising Error For in case
if not my_api_key:
    raise ValueError("API Key Not Found Sidhant")

#Makeing Client

client=Groq(api_key=my_api_key)

#creating Model 

model="openai/gpt-oss-20b"
role='user'
prompt="using diffrent slangs make a req application to give to my gf so she accepts me again"

message_system={
    "role":"System",
    "content":"you are a helpful assistant"
}

### Message mae role and content 
message={
    'role':role,
    'content':prompt

}

messages=[message]

response=client.chat.completions.create(model=model, messages=messages,temperature=1)
print(response)

print('###########################')
answer=response.choices[0].message.content
print(answer)
