import tiktoken

def count_tokens(text, model_name="gpt=4"):
    """count tokens using OpenAI's tiktoken"""

    enc = tiktoken.get_encoding("cl100k_base")
    tokens = enc.encode(text)
    return len(tokens), tokens

my_text = "US remote job crack karna hai GenAI se in 2 months"

token_count, token_list = count_tokens(my_text)

print(f"Text: {my_text}")
print(f"Total Tokens: {token_count}")
print(f"Token IDs: {token_list}")
print(f"GPT-4 Input Cost: ${token_count * 0.03 / 1000:.6f}")

# Bonus: Lamba text check kar
long_text = "RAG means Retrieval Augmented Generation. " * 50
print(f"\nLong text tokens: {count_tokens(long_text)[0]}")