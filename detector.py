# Scam Detector v1 - rule based

RED_FLAGS = {
    "urgency": ["urgent", "immediately", "within 24 hours", "last chance",
                "block", "blocked", "suspend", "expire", "avtundi", "ventane"],
    "asks_for_secret": ["otp", "pin", "cvv", "password", "aadhaar", "pan number"],
    "suspicious_link": ["http", "bit.ly", ".xyz", ".top", "click here", "click",
                        "cheyandi", "link"],
    "money_bait": ["lottery", "winner", "prize", "reward", "cashback",
                   "free gift", "loan approved", "earn daily", "work from home"],
    "fake_authority": ["kyc", "sbi", "electricity", "bill", "customer care",
                       "rbi", "income tax"],
}

def check_message(message):
    text = message.lower()
    found = {}

    for category, words in RED_FLAGS.items():
        matches = [w for w in words if w in text]
        if matches:
            found[category] = matches

    score = len(found)

    if score >= 3:
        verdict = "VERY LIKELY SCAM"
    elif score == 2:
        verdict = "SUSPICIOUS"
    else:
        verdict = "PROBABLY SAFE"

    return verdict, found

# ---- Main program ----
print("=== Scam Detector v1 ===")
msg = input("Paste a message: ")

verdict, found = check_message(msg)

print("\nResult:", verdict)
if found:
    print("Why:")
    for category, words in found.items():
        print(f" - {category}: {', '.join(words)}")