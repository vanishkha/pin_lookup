import json
import re
from pathlib import Path

DATA_FILE = Path(__file__).parent / "lm358.json"

ORDINAL_WORDS = {
    "first": 1, "second": 2, "third": 3, "fourth": 4,
    "fifth": 5, "sixth": 6, "seventh": 7, "eighth": 8,
}


class ExactPinLookup:
    def __init__(self, path=DATA_FILE):
        with open(path) as f:
            data = json.load(f)
        self.by_number = {p["number"]: p for p in data["pins"]}
        self.by_name = {p["name"].upper(): p for p in data["pins"]}

    def answer(self, question):
        # Case 1: "pin <number>"
        match = re.search(r"\bpin\s*(?:no\.?|number|#)?\s*(\d+)\b", question, re.IGNORECASE)
        if match:
            return self.by_number.get(int(match.group(1)))

        # Case 2: "6th pin" or "sixth pin"
        match = re.search(r"\b(\d+)(?:st|nd|rd|th)\s+pin\b", question, re.IGNORECASE)
        if match:
            return self.by_number.get(int(match.group(1)))
        match = re.search(r"\b(" + "|".join(ORDINAL_WORDS) + r")\s+pin\b", question, re.IGNORECASE)
        if match:
            return self.by_number.get(ORDINAL_WORDS[match.group(1).lower()])

        # Case 3: an exact signal name like GND or VCC
        q = question.upper()
        for name in sorted(self.by_name, key=len, reverse=True):
            if name in q:
                return self.by_name[name]

        return None  # we don't understand the question
