import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

PROMPT = """You are a scam message detector for India.
You understand English, Telugu, and Tenglish (Telugu written in English letters,
with any spelling).

Look at the message and decide if it is a scam. Think about: fake urgency,
asking for OTP/PIN/passwords, suspicious links, asking to pay money for jobs
or prizes, and pretending to be a bank or government office.
A real bank debit/credit alert that has no link and asks for nothing is GENUINE.
Any message that asks you to pay money (registration fee, processing fee, deposit) to get a job, loan, prize, or refund is a SCAM, even if it sounds polite and has no link.

Reply ONLY in JSON, nothing else, in this format:
{"verdict": "SCAM" or "SUSPICIOUS" or "GENUINE",
 "reasons": ["short reason 1", "short reason 2"],
 "advice": "one line of advice for the user"}

Message:
"""

def check_message(message):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=PROMPT + message,
    )
    text = response.text.strip()
    text = text.replace("```json", "").replace("```", "").strip()
    return json.loads(text)

print("=== Scam Detector v2 (AI) ===")
print("Type 'quit' to exit.\n")

while True:
    msg = input("Paste a message: ")
    if msg.lower() == "quit":
        break
    try:
        result = check_message(msg)
        print("\nResult:", result["verdict"])
        for r in result["reasons"]:
            print(" -", r)
        print("Advice:", result["advice"])
    except Exception as e:
        print("Error:", e)
    print("-" * 40)