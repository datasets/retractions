"""Build data/*.csv from the Retraction Watch database in raw/ (run scripts/fetch.sh first).

Counts are of notices by the year of the notice. A paper with authors in several countries counts once for
each country; a notice with several reasons counts once for each reason.
"""
import csv, os
from collections import Counter
from datetime import datetime

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
RAW, D = os.path.join(ROOT, "raw", "retraction_watch.csv"), os.path.join(ROOT, "data")
NATURES = {"Retraction": "retraction", "Expression of concern": "expression_of_concern", "Correction": "correction", "Reinstatement": "reinstatement"}


def date(s):
    return datetime.strptime(s.split(" ")[0], "%m/%d/%Y").date()


def items(s):
    out = []
    for x in s.split(";"):
        x = x.strip().lstrip("+").strip()
        if x and x not in out:
            out.append(x)
    return out


def doi(s):
    s = s.strip()
    return "" if s.lower() in ("", "unavailable") else s


with open(RAW, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
assert len(rows) > 50000, len(rows)

records = []
for r in rows:
    nature = NATURES[r["RetractionNature"].strip()]
    rd = date(r["RetractionDate"])
    od = date(r["OriginalPaperDate"]) if r["OriginalPaperDate"].strip() else None
    records.append({"record_id": int(r["Record ID"]), "nature": nature, "notice_date": rd.isoformat(),
                    "original_date": od.isoformat() if od and od.year > 1900 else "", "title": r["Title"].strip(),
                    "journal": r["Journal"].strip(), "publisher": r["Publisher"].strip(), "countries": "; ".join(items(r["Country"])),
                    "article_type": "; ".join(items(r["ArticleType"])), "reasons": "; ".join(items(r["Reason"])),
                    "original_doi": doi(r["OriginalPaperDOI"]), "notice_doi": doi(r["RetractionDOI"]), "paywalled": r["Paywalled"].strip()})
records.sort(key=lambda x: (x["notice_date"], x["record_id"]), reverse=True)
with open(os.path.join(D, "notices.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(records[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(records)

latest = max(x["notice_date"] for x in records)
per_year = Counter()
by_country, by_publisher, by_reason = Counter(), Counter(), Counter()
for x in records:
    y = int(x["notice_date"][:4])
    if y < 1980:
        continue  # a handful of undated notices are coded 1970
    per_year[(y, x["nature"])] += 1
    if x["nature"] != "retraction":
        continue
    for c in x["countries"].split("; ") if x["countries"] else ["Unknown"]:
        by_country[(y, c)] += 1
    by_publisher[(y, x["publisher"] or "Unknown")] += 1
    for reason in x["reasons"].split("; ") if x["reasons"] else []:
        by_reason[(y, reason)] += 1

years = sorted({y for y, _ in per_year})
with open(os.path.join(D, "notices-per-year.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "retractions", "expressions_of_concern", "corrections", "reinstatements", "complete_year"])
    for y in years:
        w.writerow([y] + [per_year[(y, n)] for n in NATURES.values()] + ["true" if f"{y}-12-31" <= latest else "false"])
for name, counter, col in [("retractions-by-country", by_country, "country"), ("retractions-by-publisher", by_publisher, "publisher"),
                           ("retractions-by-reason", by_reason, "reason")]:
    with open(os.path.join(D, f"{name}.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", col, "retractions"])
        for (y, k), v in sorted(counter.items(), key=lambda kv: (kv[0][0], -kv[1], kv[0][1])):
            w.writerow([y, k, v])
print(len(records), "notices; latest", latest)
