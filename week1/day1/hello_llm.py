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
prompt="Do you know Sahil khan owner of bigmuscle "

### Message mae role and content 
message={
    'role':role,
    'content':prompt

}

messages=[message]

respone=client.chat.completions.create(model=model, messages=messages)
print(respone)

print('###########################')
answer=respone.choices[0].message.content
print(answer)