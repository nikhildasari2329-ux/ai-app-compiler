from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def extract_intent(user_prompt):

    response = client.chat.completions.create(
       model="llama-3.1-8b-instant",
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": """
You are an AI system compiler.

Extract structured app intent.

Return ONLY valid JSON.

Schema:
{
  "app_type": "",
  "features": [],
  "roles": [],
  "entities": []
}
"""
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ]
    )

    return response.choices[0].message.content