from day2.rag_pipeline import run_rag


def main():

    print("=" * 50)
    print("Enterprise RAG - Day 2")
    print("=" * 50)

    while True:

        question = input(
            "\nEnter your question (exit to stop): "
        )

        if question.lower().strip() == "exit":
            print("Application stopped.")
            break

        if not question.strip():
            print("Please enter a question.")
            continue

        try:

            answer = run_rag(question)

            print("\nAI Answer:")
            print(answer)

        except Exception as error:

            print("Error:", error)


if __name__ == "__main__":
    main()



####################### Output ##########################
# python -m day2.main
# ==================================================
# Enterprise RAG - Day 2
# ==================================================

# Enter your question (exit to stop): How many annual leaves do employees receive?
# Context tokens: 132

# AI Answer:
# Employees receive 18 days of paid annual leave per calendar year (Source: sample_poli
# cy.txt).

# Enter your question (exit to stop): How many annual leaves do employees receive?
# Context tokens: 132

# AI Answer:
# Employees are entitled to 18 days of paid annual leave per calendar year.

# Source: sample_policy.txt

# Enter your question (exit to stop): What is the probation period?
# Context tokens: 132

# AI Answer:
# The probation period for new employees is 6 months.

# Source: sample_policy.txt

# Enter your question (exit to stop): stop
# Context tokens: 132

# AI Answer:
# The provided document does not contain this information.

# Enter your question (exit to stop): exit
# Application stopped.
# ###########################################################################

