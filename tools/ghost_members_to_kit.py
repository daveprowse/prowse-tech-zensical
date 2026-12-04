#!/usr/bin/env python3
"""
ghost_members_to_kit.py - Turn a Ghost members.csv export into a Kit import CSV.

Keeps only members who are subscribed to emails and not deleted, drops
invalid and duplicate addresses, and writes two columns Kit maps on import:
  email, first_name

Usage:
  python3 tools/ghost_members_to_kit.py members.csv kit-import.csv
"""
import csv
import re
import sys

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def main(src, dest):
    seen = set()
    kept, dropped = [], {"unsubscribed": 0, "deleted": 0, "invalid": 0, "duplicate": 0}
    with open(src, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            email = (row.get("email") or "").strip().lower()
            if (row.get("deleted_at") or "").strip():
                dropped["deleted"] += 1
                continue
            if (row.get("subscribed_to_emails") or "").strip().lower() != "true":
                dropped["unsubscribed"] += 1
                continue
            if not EMAIL_RE.match(email):
                dropped["invalid"] += 1
                continue
            if email in seen:
                dropped["duplicate"] += 1
                continue
            seen.add(email)
            name = (row.get("name") or "").strip()
            first = name.split()[0] if name and "@" not in name else ""
            kept.append({"email": email, "first_name": first})

    with open(dest, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["email", "first_name"])
        w.writeheader()
        w.writerows(kept)

    print(f"Wrote {len(kept)} subscribers to {dest}")
    print("Dropped: " + ", ".join(f"{k} {v}" for k, v in dropped.items()))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
