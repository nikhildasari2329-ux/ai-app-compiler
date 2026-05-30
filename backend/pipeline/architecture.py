from groq import Groq
import os
import json

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_architecture(intent):

    prompt = f"""
You are a software architect AI.

Generate a valid JSON software architecture.

IMPORTANT RULES:
- Return ONLY valid JSON
- No markdown
- No explanations
- No code blocks
- No extra text
- Output must be parsable with json.loads()

Use this structure:

{{
  "database_tables": [],
  "backend_routes": [],
  "frontend_pages": [],
  "authentication": {{}}
}}

Input:
{json.dumps(intent)}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content