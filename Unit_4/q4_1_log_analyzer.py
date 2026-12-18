# Name: Sagar Raj
# Roll Number: RU-26-02335
# Unit: 4
# Question Number: 4.1 - Multi-File Log Analyzer & Report Generator

import os
import random
import re
from collections import Counter
from datetime import datetime, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE, "server.log")
REPORT_FILE = os.path.join(BASE, "report.txt")
AUDIT_FILE = os.path.join(BASE, "audit.txt")

MESSAGES = {
    "INFO": ["Server started successfully", "User login successful",
             "Request processed successfully", "Cache refreshed", "Backup completed"],
    "WARNING": ["Disk usage above 80 percent", "Slow response from database",
                "Memory usage is high", "Deprecated API called"],
    "ERROR": ["Database connection failed", "Request timeout occurred",
              "File not found", "Server crashed unexpectedly"],
}


def generate_log(lines=25):
    random.seed(42)
    t = datetime(2026, 12, 18, 9, 0, 0)
    with open(LOG_FILE, "w") as f:                       # write mode
        for _ in range(lines):
            t += timedelta(minutes=random.randint(1, 15), seconds=random.randint(0, 59))
            level = random.choices(["INFO", "WARNING", "ERROR"], weights=[6, 3, 2])[0]
            f.write(f"{t:%Y-%m-%d %H:%M:%S} {level} {random.choice(MESSAGES[level])}\n")


def analyze():
    total_lines = total_words = total_chars = 0
    levels = Counter()
    words = Counter()
    with open(LOG_FILE, "r") as f:                       # read mode
        for line in f:
            total_lines += 1
            total_words += len(line.split())
            total_chars += len(line)
            parts = line.split(maxsplit=3)
            levels[parts[2]] += 1
            for w in re.findall(r"[a-z]+", parts[3].lower()):
                words[w] += 1
    return total_lines, total_words, total_chars, levels, words.most_common(5)


def write_report(stats):
    lines, words, chars, levels, top5 = stats
    with open(REPORT_FILE, "w") as f:                    # write mode
        f.write("=" * 40 + "\n")
        f.write("        SERVER LOG ANALYSIS REPORT\n")
        f.write("=" * 40 + "\n")
        f.write(f"Total lines      : {lines}\n")
        f.write(f"Total words      : {words}\n")
        f.write(f"Total characters : {chars}\n\n")
        f.write("Severity counts:\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {lvl:<8}: {levels.get(lvl, 0)}\n")
        f.write("\nTop 5 most frequent words (message text):\n")
        for rank, (w, c) in enumerate(top5, 1):
            f.write(f"  {rank}. {w:<12} {c}\n")


def append_audit():
    with open(AUDIT_FILE, "a") as f:                     # append mode
        f.write(f"Analysis executed at {datetime.now():%Y-%m-%d %H:%M:%S}\n")


def main():
    generate_log()
    stats = analyze()
    write_report(stats)
    append_audit()
    with open(REPORT_FILE) as f:
        print(f.read())
    print("Files created: server.log, report.txt, audit.txt")


if __name__ == "__main__":
    main()
