# Name: Sagar Raj
# Roll Number: RU-26-02335
# Unit: 4
# Question Number: 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML, HTML)

import csv
import html
import json
import os
import xml.etree.ElementTree as ET
from collections import defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
path = lambda name: os.path.join(BASE, name)

THRESHOLD = 60

SAMPLE = [
    ("ID", "Name", "Branch", "Score", "Status"),
    (101, "Aarav Mehta", "CSE", 88, "Pass"),
    (102, "Diya Sharma", "ECE", 72, "Pass"),
    (103, "Kabir Singh", "CSE", 45, "Pass"),
    (104, "Isha Verma", "ME", 91, "Pass"),
    (105, "Rohan Das", "ECE", 35, "Fail"),
    (106, "Sneha Iyer", "CE", 67, "Pass"),
    (107, "Vikram Rao", "ME", 58, "Pass"),
    (108, "Anaya Gupta", "CSE", 94, "Pass"),
    (109, "Manav Patel", "CE", 29, "Fail"),
    (110, "Tanvi Joshi", "ECE", 80, "Pass"),
    (111, "Yash Kumar", "ME", 62, "Pass"),
    (112, "Pooja Nair", "CSE", 76, "Pass"),
]


def create_csv():
    with open(path("students.csv"), "w", newline="") as f:
        csv.writer(f).writerows(SAMPLE)


def read_csv():
    with open(path("students.csv"), newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["ID"] = int(r["ID"])
        r["Score"] = float(r["Score"])
    return rows


def summary(rows):
    scores = [r["Score"] for r in rows]
    groups = defaultdict(list)
    for r in rows:
        groups[r["Branch"]].append(r["Score"])
    return {
        "mean": round(sum(scores) / len(scores), 2),
        "min": min(scores),
        "max": max(scores),
        "count_per_branch": {b: len(v) for b, v in groups.items()},
        "avg_per_branch": {b: round(sum(v) / len(v), 2) for b, v in groups.items()},
    }


def export_json(rows, stats):
    with open(path("students_filtered.json"), "w") as f:
        json.dump({"threshold": THRESHOLD, "summary": stats, "records": rows}, f, indent=4)


def export_xml(rows):
    root = ET.Element("students", threshold=str(THRESHOLD))
    for r in rows:
        s = ET.SubElement(root, "student", id=str(r["ID"]))
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(s, key.lower()).text = str(r[key])
    tree = ET.ElementTree(root)
    ET.indent(tree, space="    ")
    tree.write(path("students_filtered.xml"), encoding="utf-8", xml_declaration=True)


def export_html(rows, stats):
    head = ["ID", "Name", "Branch", "Score", "Status"]
    body = "".join(
        "<tr>" + "".join(f"<td>{html.escape(str(r[h]))}</td>" for h in head) + "</tr>\n"
        for r in rows)
    page = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Student Report</title>
<style>
  body {{ font-family: Arial, sans-serif; margin: 30px; background: #f4f6f8; }}
  h1 {{ color: #2c3e50; }}
  table {{ border-collapse: collapse; width: 70%; background: white; }}
  th {{ background: #2c3e50; color: white; padding: 10px; }}
  td {{ padding: 8px; border-bottom: 1px solid #ddd; text-align: center; }}
  tr:nth-child(even) {{ background: #eef2f5; }}
</style>
</head>
<body>
<h1>Students scoring {THRESHOLD}+</h1>
<p>Mean: {stats['mean']} | Min: {stats['min']} | Max: {stats['max']}</p>
<table>
<tr>{"".join(f"<th>{h}</th>" for h in head)}</tr>
{body}</table>
</body>
</html>"""
    with open(path("students_report.html"), "w", encoding="utf-8") as f:
        f.write(page)


def main():
    create_csv()
    rows = read_csv()
    stats = summary(rows)
    print("Summary statistics:")
    print(json.dumps(stats, indent=4))
    filtered = [r for r in rows if r["Score"] >= THRESHOLD]
    print(f"\n{len(filtered)} of {len(rows)} records have Score >= {THRESHOLD}")
    export_json(filtered, stats)
    export_xml(filtered)
    export_html(filtered, stats)
    print("Created: students.csv, students_filtered.json, students_filtered.xml, students_report.html")


if __name__ == "__main__":
    main()
