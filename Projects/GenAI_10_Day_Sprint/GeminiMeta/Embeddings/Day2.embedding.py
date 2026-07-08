from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')

sentences = [
    "I want to crack US remote job",
    "I want to work remotely in USA",
    "I want to eat Pizza",
    "I am hungry for Pizza"
]

print("\n===Embeddings are generated===")
embeddings = model.encode(sentences)

for i , sentence in enumerate(sentences):
    print(f"\nText: {sentence}")
    print(f"Vector size: {len(embeddings[i])} numbers")
    print(f"First 3 numbers: {embeddings[i][:3]}")

print("\n=== Every sentence is now 384 numbers ===")    

from sklearn.metrics.pairwise import cosine_similarity

# Sentence 1 vs Sentence 2 - Job wale
sim1 = cosine_similarity([embeddings[0]], [embeddings[1]])[0][0]
print(f"\n'US remote job' vs 'work remotely USA': {sim1:.4f}")

# Sentence 3 vs Sentence 4 - Pizza wale 
sim2 = cosine_similarity([embeddings[2]], [embeddings[3]])[0][0]
print(f"'eat Pizza' vs 'hungry for Pizza': {sim2:.4f}")

# Sentence 1 vs Sentence 3 - Job vs Pizza
sim3 = cosine_similarity([embeddings[0]], [embeddings[2]])[0][0]
print(f"'US remote job' vs 'eat Pizza': {sim3:.4f}")

print("\n\n=== Vector Math: King - Man + Woman = Queen ===\n")

king = model.encode("king")
man = model.encode("man") 
woman = model.encode("woman")

# Vector math: king - man + woman
result_vector = king - man + woman

test_words = ["queen", "princess", "monarch", "apple", "car"]
test_embeddings = model.encode(test_words)

similarities = cosine_similarity([result_vector], test_embeddings)[0]

print("king - man + woman =?")
for word, sim in zip(test_words, similarities):
    print(f"{word:10} : {sim:.4f} similarity")

winner = test_words[np.argmax(similarities)]
print(f"\n🏆 Winner: {winner}")