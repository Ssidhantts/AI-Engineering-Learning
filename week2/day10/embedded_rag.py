import os
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


# Part 1: do sentences ki similarity
s1 = "Machine learning is fun"
s2 = "I enjoy studying AI"
s3 = "The pizza was delicious"

e1 = model.encode(s1)
e2 = model.encode(s2)
e3 = model.encode(s3)

print("s1 vs s2:", cosine_similarity(e1, e2))   # zyada (milta-julta meaning)
print("s1 vs s3:", cosine_similarity(e1, e3))   # kam (alag topic)


# Part 2: mini semantic search (RAG ka retrieval step)
documents = [
    "Python is a popular programming language",
    "Pizza is made with cheese and tomato sauce",
    "Neural networks are used in deep learning",
    "Cricket is played with a bat and ball",
]

doc_embeddings = model.encode(documents)       # saare documents ek saath

query = "What is used for AI and deep learning?"
query_embedding = model.encode(query)

scores = []
for doc_emb in doc_embeddings:
    scores.append(cosine_similarity(query_embedding, doc_emb))

best = int(np.argmax(scores))                  # sabse zyada score ka index
print("\nQuery:", query)
print("Best match:", documents[best])
print("Score:", scores[best])