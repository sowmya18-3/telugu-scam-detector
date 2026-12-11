# Telugu Scam Detector

An AI scam detector for SMS and WhatsApp messages in English, Telugu and Tenglish (Telugu typed in English letters). Available as a Telegram bot.

## Why I built this
Scam messages in Andhra Pradesh often arrive in Telugu or Tenglish, and simple spam filters miss them because Tenglish has no fixed spelling.

## How it evolved
- **v1: word lists.** Failed on a genuine bank alert, Tenglish spelling variations, and a fake job-fee scam.
- **v2: AI with a tuned prompt.** Fixed all three. Then I found it wrongly flagged real marketing SMS as scams, so I added a prompt rule and re-tested.

## Results
- Test set: 26 messages (English, Tenglish, real SMS from my phone, tricky fake offers)
- Score: 26/26 on my test set
- Limitation: the test set is small, and I tuned the prompt on part of it, so this is not a final accuracy number.

## Tech
Python, Google Gemini API, python-telegram-bot

## Run it
1. `pip install google-genai python-dotenv python-telegram-bot`
2. Create a `.env` file with `GEMINI_API_KEY` and `TELEGRAM_BOT_TOKEN`
3. Run `python bot.py`

## Next steps
More real messages, WhatsApp support, 24/7 deployment
