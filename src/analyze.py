import argparse
import csv
import os
from collections import Counter, defaultdict
from clean import clean_events, read_csv, write_cleaned_csv


def compute_dau(cleaned):
    date_users = defaultdict(set)
    for row in cleaned:
        date_users[row["date"]].add(row["user_id"])
    return {d: len(users) for d, users in sorted(date_users.items())}


def compute_pv(cleaned):
    counts = Counter(row["date"] for row in cleaned)
    return dict(sorted(counts.items()))


def write_summary_csv(path, data_dict, col_name):
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["date", col_name])
        for d, v in data_dict.items():
            writer.writerow([d, v])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="data/sample_events.csv")
    parser.add_argument("--outdir", default="outputs")
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"[ERROR] 输入文件不存在: {args.input}")
        return

    os.makedirs(args.outdir, exist_ok=True)
    rows = read_csv(args.input)
    cleaned, stats = clean_events(rows)

    dau = compute_dau(cleaned)
    pv = compute_pv(cleaned)

    write_cleaned_csv(os.path.join(args.outdir, "cleaned_events.csv"), cleaned)
    write_summary_csv(os.path.join(args.outdir, "dau.csv"), dau, "dau")
    write_summary_csv(os.path.join(args.outdir, "pv.csv"), pv, "pv")

    print("=== 清洗统计 ===")
    for k, v in stats.items():
        print(f"{k}: {v}")
    print("\n=== DAU ===")
    for d, v in dau.items():
        print(f"{d}: {v}")
    print("\n=== PV ===")
    for d, v in pv.items():
        print(f"{d}: {v}")

    try:
        from visualize import plot_dau
        plot_dau(dau, os.path.join(args.outdir, "dau_trend.png"))
    except Exception as e:
        print(f"[INFO] 跳过绘图: {e}")


if __name__ == "__main__":
    main()