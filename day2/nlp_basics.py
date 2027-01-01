import re


def preprocess_text(text):
    # Convert text to lowercase
    text = text.lower()

    # Remove special characters
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)

    # Split text into words
    tokens = text.split()

    return tokens


sentence = "Artificial Intelligence is transforming businesses!"

tokens = preprocess_text(sentence)

print("Original Text:", sentence)
print("Processed Tokens:", tokens)