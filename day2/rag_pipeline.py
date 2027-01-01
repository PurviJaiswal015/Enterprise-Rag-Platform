from pathlib import Path

from day2.llm_service import generate_answer

from day2.token_utils import count_tokens


BASE_DIR = Path(__file__).resolve().parent.parent

DOCUMENT_PATH = BASE_DIR / "data" / "sample_policy.txt"


def load_document() -> str:

    if not DOCUMENT_PATH.exists():
        raise FileNotFoundError(
            f"Document not found: {DOCUMENT_PATH}"
        )

    return DOCUMENT_PATH.read_text(
        encoding="utf-8"
    )


def run_rag(question: str) -> str:

    # Step 1: Load document
    document = load_document()

    # Step 2: Add source identifier
    context = (
        "[Source: sample_policy.txt]\n"
        + document
    )

    # Step 3: Count tokens
    context_tokens = count_tokens(context)

    print("Context tokens:", context_tokens)

    # Step 4: Generate answer
    answer = generate_answer(
        question=question,
        context=context
    )

    # Step 5: Return answer
    return answer