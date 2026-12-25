import csv
from datetime import datetime

ALLOWED_TYPES = {"view", "click", "login", "logout"}
TIME_FORMAT = "%Y-%m-%d %H:%M:%S"


def parse_time(s):
    if s is None:
        return None
    s = s.strip()
    if not s:
        return None
    try:
        return datetime.strptime(s, TIME_FORMAT)
    except ValueError:
        return None


def clean_events(rows):
    stats = {
        "total": len(rows),
        "empty_id": 0,
        "bad_time": 0,
        "bad_type": 0,
        "dup_event_id": 0,
        "kept": 0,
    }
    seen = set()
    cleaned = []

    for row in rows:
        event_id = (row.get("event_id") or "").strip()
        user_id = (row.get("user_id") or "").strip()
        event_type = (row.get("event_type") or "").strip()

        if not event_id or not user_id:
            stats["empty_id"] += 1
            continue

        dt = parse_time(row.get("event_time"))
        if dt is None:
            stats["bad_time"] += 1
            continue

        if event_type not in ALLOWED_TYPES:
            stats["bad_type"] += 1
            continue

        if event_id in seen:
            stats["dup_event_id"] += 1
            continue

        seen.add(event_id)
        new_row = dict(row)
        new_row["event_id"] = event_id
        new_row["user_id"] = user_id
        new_row["event_type"] = event_type
        new_row["date"] = dt.strftime("%Y-%m-%d")
        cleaned.append(new_row)

    stats["kept"] = len(cleaned)
    return cleaned, stats


def read_csv(path):
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_cleaned_csv(path, rows):
    fieldnames = ["event_id", "user_id", "event_time", "event_type", "page_id", "device_id", "date"]
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for r in rows:
            writer.writerow({k: r.get(k, "") for k in fieldnames})