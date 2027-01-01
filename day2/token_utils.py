import tiktoken

encoding = tiktoken.get_encoding("o200k_base")


def count_tokens(text: str) -> int:

    if not text:
        return 0

    return len(encoding.encode(text))


def truncate_text(
    text: str,
    max_tokens: int
) -> str:

    if max_tokens < 0:
        raise ValueError("max_tokens must be non-negative")

    tokens = encoding.encode(text)

    if len(tokens) <= max_tokens:
        return text

    return encoding.decode(tokens[:max_tokens])


if __name__ == "__main__":

    text = "Enterprise RAG uses LLMs for document Q&A."

    print("Token count:", count_tokens(text))

    print(
        "Truncated text:",
        truncate_text(text, 8)
    )