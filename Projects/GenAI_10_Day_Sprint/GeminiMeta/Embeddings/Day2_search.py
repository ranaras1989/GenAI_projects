from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

model = SentenceTransformer('all-MiniLM-L6-v2')

documents = [
    "RAG means Retrieval Augmented Generation for LLMs",
    "Python is best language for AI and machine learning", 
    "Mumbai is financial capital of India",
    "Pizza is Italian dish with cheese and tomato",
    "Gemini 2.5 Flash is Google's latest LLM model",
    "Vector database stores embeddings for fast search"
]

print("Knowledge Base ready...")
doc_embeddings = model.encode(documents)

# Test 3 queries
queries = ["LLM model", "food recipe", "programming language"]

for query in queries:
    query_embedding = model.encode([query])
    similarities = cosine_similarity(query_embedding, doc_embeddings)[0]
    top_idx = np.argmax(similarities)
    
    print(f"\nQuery: '{query}'")
    print(f"Best Match: {documents[top_idx]}")
    print(f"Score: {similarities[top_idx]:.4f}")