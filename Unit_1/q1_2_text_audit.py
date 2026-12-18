# Name: Rajeev Ranjan
# ERP: RU- 25 - 11103
# Course: B.Tech CSE (AI & ML in Association with IBM)
# Section: 3A
# Unit: 1
# Question: 1.2

import re
from getpass import getpass

text = input("Enter a paragraph: ")
# Treat an email address or a contraction as one word.
words = re.findall(r"[\w.+-]+@[\w.-]+\.\w+|\w+(?:['-]\w+)*", text)
sentences = [s for s in re.split(r"[!?]+|[.]+(?!\w)", text) if s.strip()]
print("Words:", len(words), "Sentences:", len(sentences))
for label, check in [
    ("Uppercase", str.isupper), ("Lowercase", str.islower),
    ("Digits", str.isdigit), ("Spaces", str.isspace),
    ("Symbols", lambda c: not c.isalnum() and not c.isspace()),
]:
    print(label, sum(check(c) for c in text))

print("Palindromes:", [w for w in words if w.casefold() == w[::-1].casefold()])
print("Reversed words:", " ".join(w[::-1] for w in words))
print("Masked preview:", re.sub(r"\w+", lambda m: m[0][:1] + "*" * (len(m[0]) - 1), text))

password = getpass("Candidate password: ")
rules = {
    "At least ten characters": len(password) >= 10,
    "Mixed case": any(c.isupper() for c in password) and any(c.islower() for c in password),
    "Digit": any(c.isdigit() for c in password),
    "Symbol": any(not c.isalnum() and not c.isspace() for c in password),
    "No whitespace": not any(c.isspace() for c in password),
}
for rule, passed in rules.items():
    print(rule, "PASS" if passed else "FAIL")
print(f"Strength: {sum(rules.values())}/5")
