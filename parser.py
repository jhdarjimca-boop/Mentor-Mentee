import json
import re


def parse_json(response_text):
    """
    Convert Gemini response into Python Dictionary.
    Returns:
        dict  -> Success
        None  -> Invalid JSON
    """

    try:

        # Remove Markdown Code Block
        response_text = response_text.replace("```json", "")
        response_text = response_text.replace("```", "")
        response_text = response_text.strip()

        # Extract JSON Object Only
        match = re.search(r"\{.*\}", response_text, re.DOTALL)

        if not match:
            print("❌ No JSON Found")
            return None

        json_text = match.group()

        # Convert JSON to Dictionary
        data = json.loads(json_text)

        return data

    except json.JSONDecodeError as e:

        print("❌ JSON Decode Error :", e)
        return None

    except Exception as e:

        print("❌ Parser Error :", e)
        return None