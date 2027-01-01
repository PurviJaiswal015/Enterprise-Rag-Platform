import tiktoken

# Load a tokenizer
encoding = tiktoken.get_encoding("o200k_base")


def count_tokens(text: str) -> int:
    return len(encoding.encode(text))


text = """
Retrieval Augmented Generation combines
document retrieval with Large Language Models.
"""
print("Original Text:", text)
print("Token Count:", count_tokens(text))

text = "Artificial Intelligence is transforming businesses."

# Convert text into token IDs
tokens = encoding.encode(text)

print("Original Text:", text)
print("Token IDs:", tokens)
print("Number of Tokens:", len(tokens))

# Decode token IDs back into text
decoded_text = encoding.decode(tokens)

print("Decoded Text:", decoded_text)