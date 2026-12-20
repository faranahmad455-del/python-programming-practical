# Name: Farhan Ahmad Sidiqui
# Roll Number: RU-25-10501
# Unit: 4 - File Handling & Introduction to NumPy
# Question: 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML & HTML)

import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

CSV_FILE = "students.csv"
THRESHOLD = 60

ROWS = [
    (1, "Aarav", "CSE", 82, "Pass"), (2, "Diya", "ECE", 55, "Pass"),
    (3, "Kabir", "CSE", 91, "Pass"), (4, "Meera", "ME", 38, "Fail"),
    (5, "Rohan", "ECE", 67, "Pass"), (6, "Sana", "ME", 74, "Pass"),
    (7, "Vivek", "CSE", 45, "Fail"), (8, "Isha", "ECE", 88, "Pass"),
    (9, "Tanvi", "ME", 59, "Pass"), (10, "Yash", "CSE", 63, "Pass"),
    (11, "Zoya", "ECE", 29, "Fail"), (12, "Arjun", "ME", 80, "Pass"),
]


def write_csv():
    with open(CSV_FILE, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Name", "Branch", "Score", "Status"])
        w.writerows(ROWS)


def read_csv():
    with open(CSV_FILE, newline="") as f:
        records = list(csv.DictReader(f))
    for r in records:
        r["ID"], r["Score"] = int(r["ID"]), float(r["Score"])
    return records


def summarise(records):
    scores = [r["Score"] for r in records]
    groups = defaultdict(list)
    for r in records:
        groups[r["Branch"]].append(r["Score"])
    return {
        "mean": round(sum(scores) / len(scores), 2),
        "min": min(scores),
        "max": max(scores),
        "count": len(scores),
        "per_branch": {b: {"count": len(v), "mean": round(sum(v) / len(v), 2)} for b, v in groups.items()},
    }


def export_json(data, summary):
    with open("output.json", "w") as f:
        json.dump({"summary": summary, "records": data}, f, indent=4)


def export_xml(data):
    root = ET.Element("students")
    for r in data:
        s = ET.SubElement(root, "student", id=str(r["ID"]))
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(s, key.lower()).text = str(r[key])
    ET.indent(root)
    ET.ElementTree(root).write("output.xml", encoding="utf-8", xml_declaration=True)


def export_html(data, summary):
    rows = "".join(
        f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td><td>{r['Score']}</td><td>{r['Status']}</td></tr>\n"
        for r in data
    )
    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>
body {{ font-family: Arial, sans-serif; margin: 30px; }}
table {{ border-collapse: collapse; width: 70%; }}
th, td {{ border: 1px solid #999; padding: 8px; text-align: left; }}
th {{ background: #2c5282; color: white; }}
tr:nth-child(even) {{ background: #edf2f7; }}
</style></head><body>
<h2>Students with Score &gt;= {THRESHOLD}</h2>
<p>Overall mean: {summary['mean']} | Min: {summary['min']} | Max: {summary['max']} | Count: {summary['count']}</p>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
{rows}</table></body></html>"""
    with open("output.html", "w") as f:
        f.write(html)


def main():
    write_csv()
    records = read_csv()
    summary = summarise(records)
    filtered = [r for r in records if r["Score"] >= THRESHOLD]

    print("Summary:", json.dumps(summary, indent=2))
    print(f"Records with Score >= {THRESHOLD}: {len(filtered)}")
    export_json(filtered, summary)
    export_xml(filtered)
    export_html(filtered, summary)
    print("Exported: output.json, output.xml, output.html")


if __name__ == "__main__":
    main()
