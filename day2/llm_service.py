from google import genai
from google.genai import types

from day2.config import GEMINI_API_KEY, GEMINI_MODEL

client = genai.Client(api_key=GEMINI_API_KEY)


def generate_answer(
    question: str,
    context: str,
    temperature: float = 0.1
):
    prompt = f"""
You are an Enterprise RAG Assistant.

Answer the question using only the provided context.

Rules:
1. Do not invent information.
2. If the answer is not in the context, say:
   "The provided document does not contain this information."
3. Keep the answer clear and concise.
4. Mention the source if available in the context.

Context:
{context}

Question:
{question}

Answer:
"""

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=temperature,
            max_output_tokens=1024
        )
    )

    return response.text or "No answer generated."


# For the existing Gemini test
def generate_response(
    prompt: str,
    temperature: float = 0.1
):
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=temperature,
            max_output_tokens=1024
        )
    )

    return response.text or "No response generated."


# from openai import OpenAI

# from day02.config import (
#     OPENAI_API_KEY,
#     OPENAI_MODEL
# )

# from day02.prompt_templates import (
#     SYSTEM_PROMPT,
#     build_prompt
# )

# client = OpenAI(
#     api_key=OPENAI_API_KEY
# )


# def generate_answer(
#     question: str,
#     context: str
# ) -> str:

#     prompt = build_prompt(
#         question=question,
#         context=context
#     )

#     response = client.responses.create(

#         model=OPENAI_MODEL,

#         instructions=SYSTEM_PROMPT,

#         input=prompt,

#         max_output_tokens=800
#     )

#     return response.output_text