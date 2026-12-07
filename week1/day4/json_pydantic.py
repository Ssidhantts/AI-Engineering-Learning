import os
import json
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel

# API key load karna
load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API Key Not Found Sidhant")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-20b"

# Pydantic models: ek side topic, dusri side resource
class Row(BaseModel):
    topic: str
    resource: str

class LearningList(BaseModel):
    rows: list[Row]

schema = LearningList.model_json_schema()

system_prompt = f"""You are a career mentor for AI engineer jobs.
Reply ONLY in JSON that matches this schema:
{json.dumps(schema)}
For resource, give a well-known course or YouTube channel name.
Do not invent URLs."""

user_prompt = "AI engineer job ke liye ek list bana: topic aur uske saath learning resource."

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": user_prompt},
]

response = client.chat.completions.create(
    model=model,
    messages=messages,
    response_format={"type": "json_object"},
    temperature=0.3,
)

raw = response.choices[0].message.content

# Pydantic se validate karna
data = LearningList.model_validate_json(raw)

for row in data.rows:
    print(f"{row.topic:<35} | {row.resource}")