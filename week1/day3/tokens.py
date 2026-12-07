import os
from dotenv import load_dotenv
from groq import Groq

# API key load karna
load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API Key Not Found Sidhant")

# Client banana
client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-20b"
role = "user"

prompts = [
    "explain llm in detail",
    "Do you know Sahil khan owner of bigmuscle",
    "1000 word essay on ai",
]

for prompt in prompts:
    messages = [{"role": role, "content": prompt}]

    response = client.chat.completions.create(model=model, messages=messages)
    usage = response.usage

    print(f"Prompt: {prompt}")
    print(f"Prompt Tokens: {usage.prompt_tokens}")
    print(f"Completion Tokens: {usage.completion_tokens}")
    print(f"Total Tokens: {usage.total_tokens}")
    print("#" * 40)

    # Answer dekhna ho to ye uncomment karo
    print(response.choices[0].message.content)