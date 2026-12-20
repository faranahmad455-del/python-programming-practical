# Name: Farhan Ahmad Sidiqui
# Roll Number: RU-25-10501
# Unit: 4 - File Handling & Introduction to NumPy
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

import random
import re
from collections import Counter
from datetime import datetime, timedelta

LOG, REPORT, AUDIT = "server.log", "report.txt", "audit.txt"


def generate_log(path, lines=24):
    random.seed(42)
    templates = {
        "INFO": ["User login successful", "Request processed in 120ms", "Cache refreshed", "Backup completed"],
        "WARNING": ["Disk usage above 80 percent", "Slow database query detected", "Retry attempt for request"],
        "ERROR": ["Database connection failed", "Request timeout", "Null pointer in payment service"],
    }
    start = datetime(2026, 12, 18, 9, 0, 0)
    with open(path, "w") as f:  # write mode
        for i in range(lines):
            level = random.choices(list(templates), weights=[6, 3, 2])[0]
            stamp = (start + timedelta(minutes=7 * i)).strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"{stamp} {level} {random.choice(templates[level])}\n")


def analyse(path):
    total_lines = total_words = total_chars = 0
    levels = Counter()
    words = Counter()
    with open(path, "r") as f:  # read mode
        for line in f:
            total_lines += 1
            total_chars += len(line)
            total_words += len(line.split())
            for lvl in ("INFO", "WARNING", "ERROR"):
                if f" {lvl} " in line:
                    levels[lvl] += 1
            words.update(w.lower() for w in re.findall(r"[A-Za-z]+", line))
    return total_lines, total_words, total_chars, levels, words.most_common(5)


def main():
    generate_log(LOG)
    lines, words, chars, levels, top = analyse(LOG)

    with open(REPORT, "w") as f:
        f.write("SERVER LOG REPORT\n" + "=" * 30 + "\n")
        f.write(f"Total lines      : {lines}\n")
        f.write(f"Total words      : {words}\n")
        f.write(f"Total characters : {chars}\n\nSeverity counts:\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {lvl:<8}: {levels[lvl]}\n")
        f.write("\nTop 5 frequent words:\n")
        for i, (w, c) in enumerate(top, 1):
            f.write(f"  {i}. {w:<12} {c}\n")

    with open(AUDIT, "a") as f:  # append mode
        f.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

    with open(REPORT) as f:
        print(f.read())
    print(f"Files written: {LOG}, {REPORT}, {AUDIT}")


if __name__ == "__main__":
    main()
