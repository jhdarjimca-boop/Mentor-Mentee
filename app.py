from google import genai
from dotenv import load_dotenv
from pathlib import Path
from parser import parse_json
from google_sheet import (
    test_connection,
    save_record,
    get_student_history
)
import os

# ==========================================
# Load Environment Variables
# ==========================================

load_dotenv()

# ==========================================
# Configuration
# ==========================================

DEBUG = True

# ==========================================
# Load Mentor Prompt
# ==========================================

prompt = Path("prompts/mentor_prompt.txt").read_text(encoding="utf-8")

# ==========================================
# Gemini Client
# ==========================================

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# ==========================================
# Welcome Screen
# ==========================================

print("=" * 60)
print("          Mentor AI Assistant")
print("=" * 60)
print("Type your mentor observation.")
print("Type 'exit' to quit.")
print("=" * 60)

# ==========================================
# Google Sheet Connection
# ==========================================

test_connection()

# ==========================================
# Main Loop
# ==========================================

while True:

    # User Input
    message = input("\nYou : ").strip()

    # Exit
    if message.lower() == "exit":
        print("\n👋 Goodbye!")
        break
    # ==========================================
# Student History Command
# ==========================================

    if message.lower().startswith("history "):

        student_name = message[8:].strip()

        if student_name == "":
            print("❌ Please enter a student name.")
            continue

        get_student_history(student_name)
        continue
    # Empty Input
    if message == "":
        print("⚠ Please enter a mentor message.")
        continue

    # Build Prompt
    full_prompt = (
        prompt
        + "\n\nMentor Message:\n"
        + message
    )

    try:

        print("\n⏳ Processing...")

        # Generate Response
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=full_prompt
        )

        # Debug Output
        if DEBUG:

            print("\n========== RAW RESPONSE ==========\n")
            print(response.text)

        # Parse JSON
        data = parse_json(response.text)

        if DEBUG:

            print("\n========== PARSED DATA ==========\n")
            print(data)

        # Validate JSON
        if not data:
            print("\n❌ Invalid JSON Received")
            continue

        # Save Record
        save_record(data)

        print("\n✅ Record Saved Successfully")

    except KeyboardInterrupt:

        print("\n\nProgram Stopped.")
        break

    except Exception as e:

        print("\n❌ Error :", e)