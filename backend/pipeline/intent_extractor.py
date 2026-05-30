from openai import OpenAI
from dotenv import load_dotenv
import os
import json

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def extract_intent(user_prompt):

    system_prompt = """
    Convert app request into structured JSON.

    Return JSON only.

    {
        "app_name": "",
        "features": [],
        "roles": [],
        "pages": []
    }
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        temperature=0
    )

    content = response.choices[0].message.content

    return json.loads(content)