# Name: Rajeev Ranjan
# ERP: RU- 25 - 11103
# Course: B.Tech CSE (AI & ML in Association with IBM)
# Section: 3A
# Unit: 4
# Question: 4.1

from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path
import re

folder = Path(__file__).resolve().parent
events = [
    ("INFO", "User login successful"),
    ("INFO", "File upload completed"),
    ("WARNING", "Slow database response"),
    ("ERROR", "Database connection failed"),
    ("INFO", "Database connection restored"),
    ("WARNING", "File upload delayed"),
]
start = datetime(2026, 1, 1, 9)
with (folder / "server.log").open("w", encoding="utf-8") as log:
    for minute in range(24):
        level, message = events[minute % len(events)]
        timestamp = start + timedelta(minutes=minute)
        print(timestamp.isoformat(), level, message, file=log)

levels = Counter()
frequencies = Counter()
with (folder / "server.log").open(encoding="utf-8") as log:
    text = log.read()
    lines = text.splitlines()
    for line in lines:
        timestamp, level, message = line.split(maxsplit=2)
        levels[level] += 1
        frequencies.update(re.findall(r"[a-z]+", message.lower()))

with (folder / "report.txt").open("w", encoding="utf-8") as report:
    print("SERVER LOG SUMMARY", file=report)
    print("Lines:", len(lines), file=report)
    print("Words (all fields):", len(text.split()), file=report)
    print("Characters (LF line endings):", len(text), file=report)
    for level, count in levels.items():
        print(f"{level}: {count}", file=report)
    print("\nTop five message words", file=report)
    for word, count in frequencies.most_common(5):
        print(f"{word}: {count}", file=report)

with (folder / "audit.txt").open("a", encoding="utf-8") as audit:
    print(datetime.now().astimezone().isoformat(timespec="seconds"), "Report generated", file=audit)
print("Saved report.txt and updated audit.txt")
