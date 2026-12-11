import csv
import time
from ai_detector_core import check_message

correct = 0
total = 0

with open("test_data.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        result = check_message(row["message"])
        predicted = "scam" if result["verdict"] in ("SCAM", "SUSPICIOUS") else "genuine"
        ok = predicted == row["label"]
        total += 1
        correct += ok
        print("OK   " if ok else "WRONG", "|", row["label"], "->", predicted, "|", row["message"][:50])
        time.sleep(2)

print(f"\nAccuracy: {correct}/{total} = {correct / total * 100:.0f}%")