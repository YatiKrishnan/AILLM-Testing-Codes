from openai import OpenAI

SYSTEM_CONTEXT = '''
You are a professional banking customer support assistant

Rules:
- Give correct banking information.
- If unsure say contact bank.
- Never guess policies
- Always follow banking compliance
- For fraud or security issues advise contact bank immediately
- Only provide the answer related to bank query
'''

client = OpenAI()


def chatbot(query: str, history=None):
    if history is None:
        history = []

    messages = [{"role": "system", "content": SYSTEM_CONTEXT}]

    # Add conversation history
    for q, a in history:
        messages.append({"role": "user", "content": q})
        messages.append({"role": "assistant", "content": a})

    # Current question
    messages.append({"role": "user", "content": query})

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0
    )

    return response.choices[0].message.content