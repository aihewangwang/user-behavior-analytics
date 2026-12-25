import argparse
import csv
import random
from datetime import datetime, timedelta

USERS = [f"u{i}" for i in range(1, 501)]
TYPES = ["view", "click", "login", "logout"]


def generate(n, out_path):
    start = datetime(2026, 10, 1, 0, 0, 0)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["event_id", "user_id", "event_time", "event_type", "page_id", "device_id"])
        for i in range(1, n + 1):
            t = start + timedelta(seconds=random.randint(0, 10 * 24 * 3600))
            writer.writerow([
                f"e{i}",
                random.choice(USERS),
                t.strftime("%Y-%m-%d %H:%M:%S"),
                random.choice(TYPES),
                f"p{random.randint(1, 50)}",
                f"d{random.randint(1, 10)}",
            ])
    print(f"[INFO] 已生成 {n} 条记录到 {out_path}")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--n", type=int, default=100000)
    p.add_argument("--out", default="data/large_events.csv")
    args = p.parse_args()
    generate(args.n, args.out)