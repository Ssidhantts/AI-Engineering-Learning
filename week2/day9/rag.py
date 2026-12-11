import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API KEY NOT FOUND")

client = Groq(api_key=my_api_key)
model = "allam-2-7b"

# step 1: knowledge base
knowledge_base = {
    "age": "The age of pratyush is 5 years",
    "net worth": "His net worth is 5000"
}

# step 2: retrieval
def retrieve_info(question):
    question = question.lower()
    if "age" in question:
        return knowledge_base["age"]
    elif "net worth" in question:
        return knowledge_base["net worth"]
    return None

# step 3: generation
def ask_llm(question):
    context = retrieve_info(question)

    if context is None:
        return "I don't know."

    sys_prompt = f"""Answer in only one line. Answer only using this context. Do not hallucinate.
Context: {context}"""

    messages = [
        {"role": "system", "content": sys_prompt},
        {"role": "user", "content": question},
    ]
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0,
    )
    return response.choices[0].message.content

print(ask_llm("What is pratyush age?"))
print(ask_llm("What is his net worth?"))
print(ask_llm("Where does he live?"))   