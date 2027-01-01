from day2.llm_service import generate_response

prompt = "Explain RAG in simple words with an example."

response = generate_response(prompt)

print("Gemini Response:")
print(response)


#################################### Output ####################################
# python -m day2.test_gemini
# Gemini Response:
# **RAG** stands for **Retrieval-Augmented Generation**.

# That sounds like a mouthful of tech-jargon, but it’s actually a very simple concept.
# It is a technique used to make AI (like ChatGPT) smarter and more accurate by giving
# it access to specific, private, or up-to-date documents.

# ---

# ### The Simple Analogy: The Open-Book Exam

# Imagine you are taking a history test.

# * **Standard AI is like a student who memorized a whole textbook last year, but isn't
#  allowed to look at it during the test.** Sometimes the student remembers the facts p
# erfectly, but other times they hallucinate (make things up) because they forgot the e
# xact details.
# * **RAG is like a student taking an *open-book* exam.** When asked a question, this s
# tudent first **retrieves** (looks up) the exact page in the textbook, reads it, and t
# hen **generates** (writes down) the answer based *only* on that page.

# ---

# ### How RAG Works (Step-by-Step)

# When you ask an AI a question using RAG, it does three things behind the scenes in mi
# lliseconds:

# 1. **Search (Retrieval):** It searches your private documents, company handbook, or t
# he internet for the information related to your question.
# 2. **Combine (Augmentation):** It takes your question *plus* the information it just
# found and hands them both to the AI.
# 3. **Answer (Generation):** The AI reads the provided info and writes a smart, accura
# te answer for you.

# ---

# ### A Real-World Example

# Let’s say you work at a company called *TechCorp*, and you want to know the company's
#  vacation policy.

# * **Without RAG:** You ask ChatGPT, *"How many vacation days do I get at TechCorp?"*

#   * **The AI's response:** *"I don't know anything about TechCorp. Generally, tech co
# mpanies offer 15 to 20 days..."* (It has to guess).

# * **With RAG:** You ask the same question to an AI connected to *TechCorp's HR handbo
# ok*.
#   * **Step 1 (Retrieval):** The system searches the HR PDF and finds page 14: *"TechC
# orp employees receive 20 days of paid time off per year."*
#   * **Step 2 (Augmentation):** It feeds this sentence to the AI along with your quest
# ion.
#   * **Step 3 (Generation):** The AI replies: *"According to the TechCorp HR handbook,
#  you receive 20 days of paid time off per year."*

# ### Why do we need RAG?
# 1. **No hallucinations:** It stops the AI from making things up because it forces the
#  AI to look at real facts.
# 2. **Privacy:** Companies can keep their private data secure while still letting empl
# oyees chat with an AI about it.
# 3. **Up-to-date info:** You don't have to retrain the whole AI model just to update a
#  single document; you just swap out the document it searches.
########################################################################