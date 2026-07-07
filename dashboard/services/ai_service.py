from google import genai
from dotenv import load_dotenv
from pathlib import Path
from parser import parse_json
from google_sheet import save_record
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

prompt = Path("prompts/mentor_prompt.txt").read_text(
    encoding="utf-8"
)


def ask_ai(message):

    full_prompt = (
        prompt
        + "\n\nMentor Message:\n"
        + message
    )

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=full_prompt
    )

    data = parse_json(response.text)

    if data:

        save_record(data)

    return response.text