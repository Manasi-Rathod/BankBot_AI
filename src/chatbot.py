import os

from dotenv import load_dotenv
from groq import Groq


load_dotenv()


class BankingChatbot:
    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise RuntimeError("GROQ_API_KEY is missing. Add it to a .env file.")

        self.client = Groq(api_key=api_key)

    def generate_response(self, query, context):
        prompt = f"""
You are a professional banking assistant chatbot.

Use only the following banking knowledge base context to answer the user question accurately.

Format every answer neatly:
1. Start with a direct one-sentence answer.
2. Then explain the answer in clear numbered steps.
3. Use simple banking language suitable for students and general customers.
4. Include important documents, limits, examples, or cautions when they are available in the context.
5. If the answer is not present in the context, clearly say that the knowledge base does not contain enough information.
6. Do not invent bank policies, interest rates, charges, or legal requirements.

Context:
{context}

User Question:
{query}

Answer:
"""

        response = self.client.chat.completions.create(
            model=os.getenv("GROQ_MODEL", "llama-3.1-8b-instant"),
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=700,
        )

        return response.choices[0].message.content
