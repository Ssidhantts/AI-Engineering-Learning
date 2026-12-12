import os
import numpy as np
from groq import Groq
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("API KEY NOT FOUND")

client = Groq(api_key=my_api_key)
groqmodel = "allam-2-7b"

model = SentenceTransformer("all-MiniLM-L6-v2")

documents = [
    "Employees receive 24 days of paid leave per year.",
    "Employees work from the office on Tuesday, Wednesday and Thursday. "
    "Monday and Friday are optional work-from-home days.",
    "Employees receive Rs 3000 per month for gym reimbursement.",
    "Employees can claim Rs 2000 per month for home internet.",
    "Employees have a 90 day notice period.",
]

documents_embedding = model.encode(documents)


def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


def retrieve(qembedding):
    scores = []
    for doc_emb, doc in zip(documents_embedding, documents):
        score = cosine_similarity(qembedding, doc_emb)
        scores.append((score, doc))
    return max(scores, key=lambda x: x[0])

def ask_llm(question,context):
    

    if context is None:
        return "I don't know."

    sys_prompt = f"""Answer in only one line. Answer only using this context. Do not hallucinate.
Context: {context}"""

    messages = [
        {"role": "system", "content": sys_prompt},
        {"role": "user", "content": question},
    ]
    response = client.chat.completions.create(
        model=groqmodel,
        messages=messages,
        temperature=0,
    )
    return response.choices[0].message.content

query = "How much vacation i get"
qembedding = model.encode(query)
score, context = retrieve(qembedding)
if score < 0.3:
    print("I don't know.")
else:
    print(ask_llm(query, context))
answer = ask_llm(query,context)
print(answer)