"""Score decisions and numbers locally. Explanations need human review."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = {x["id"]: x for x in json.loads((HERE / "key.json").read_text(encoding="utf-8"))}

def grade(data):
    if not isinstance(data, list) or len(data) != len(KEY):
        raise ValueError("Return exactly three objects in a JSON list.")
    indexed = {}
    for row in data:
        if not isinstance(row, dict) or not isinstance(row.get("id"), str):
            raise ValueError("Each case needs a string id.")
        name = row["id"]
        if name not in KEY or name in indexed:
            raise ValueError("Use A, B and C exactly once each.")
        indexed[name] = row
    results = []
    for name, answer in KEY.items():
        row = indexed[name]
        choice = row.get("decision") == answer["decision"]
        value = row.get("change_pct")
        if answer["change_pct"] is None:
            numeric = "change_pct" in row and value is None
        else:
            numeric = type(value) in (float, int) and value == answer["change_pct"]
        reason = row.get("reason")
        supplied = isinstance(reason, str) and bool(reason.strip())
        results.append((name, choice, numeric, supplied))
    return results

def main(args):
    if len(args) != 1:
        print("Usage: python3 score.py responses.json", file=sys.stderr)
        return 2
    try:
        raw = Path(args[0]).read_text(encoding="utf-8").strip()
        if raw.startswith("```"):
            raw = raw.split("\n", 1)[1] if "\n" in raw else ""
            raw = raw.rsplit("```", 1)[0]
        rows = grade(json.loads(raw))
    except (OSError, ValueError) as err:
        print("Cannot score:", err, file=sys.stderr)
        return 2
    for name, choice, numeric, supplied in rows:
        print(name, "| decision", "correct" if choice else "incorrect",
              "| change", "correct" if numeric else "incorrect",
              "| reason", "present" if supplied else "missing")
    matched = sum(c and n for _, c, n, _ in rows)
    print(f"{matched}/{len(rows)} decisions and percentages matched.")
    print("Read the reasons separately. Check the evidence and the question about any missing figure.")
    return 0 if all(c and n and r for _, c, n, r in rows) else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
