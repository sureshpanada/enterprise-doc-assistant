from ollama import chat


def generate_answer(context, question):

    prompt = f"""
You are an enterprise document assistant.

Use ONLY the provided context.

If the answer is not available in the context,
reply with:
"I could not find the answer in the provided documents."

Provide a concise answer.

Context:
{context}

Question:
{question}
"""

    response = chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]