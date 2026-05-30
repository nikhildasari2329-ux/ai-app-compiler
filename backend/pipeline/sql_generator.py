from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_sql(architecture_json):

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": """
You are a senior database engineer.

Generate SQL CREATE TABLE statements.

Return ONLY SQL.
"""
            },
            {
                "role": "user",
                "content": str(architecture_json)
            }
        ]
    )

    return response.choices[0].message.content