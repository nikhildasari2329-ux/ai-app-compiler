import json
import re


def clean_json_response(text):

    # Remove markdown code blocks
    text = re.sub(r"```json", "", text)
    text = re.sub(r"```", "", text)

    # Find first {
    start = text.find("{")

    # Find last }
    end = text.rfind("}")

    if start == -1 or end == -1:
        raise ValueError("No valid JSON found")

    json_text = text[start:end + 1]

    try:
        return json.loads(json_text)

    except json.JSONDecodeError as e:

        print("\n===== INVALID JSON RESPONSE =====\n")
        print(json_text)
        print("\n=================================\n")

        raise e