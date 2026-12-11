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
A normal delivery update or a friendly message with no link, no money request, and no OTP request is GENUINE, even if it asks you to call the delivery person.
A promotional or marketing message from a known brand (discount, cashback, recharge pack, credit card offer, shopping sale) is GENUINE if it does not ask for OTP, PIN, passwords, bank details, or an upfront payment to claim something, and does not threaten you. Marketing links alone do not make a message a scam.
Any message that asks you to pay money (registration fee, processing fee, deposit) to get a job, loan, prize, or refund is a SCAM, even if it sounds polite and has no link.

Reply ONLY in JSON, nothing else, in this format:
{"verdict": "SCAM" or "SUSPICIOUS" or "GENUINE",
 "reasons": ["short reason 1", "short reason 2"],
 "advice": "one line of advice for the user"}

Message:
"""

import time

def check_message(message):
    for attempt in range(5):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=PROMPT + message,
            )
            text = response.text.strip()
            text = text.replace("```json", "").replace("```", "").strip()
            return json.loads(text)
        except Exception as e:
            if attempt == 4:
                raise
            time.sleep(5)