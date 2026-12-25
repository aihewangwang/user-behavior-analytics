def plot_dau(dau_dict, out_path):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("[INFO] 未安装 matplotlib，跳过 DAU 趋势图")
        return

    dates = list(dau_dict.keys())
    values = list(dau_dict.values())
    plt.figure(figsize=(8, 4))
    plt.plot(dates, values, marker="o")
    plt.title("DAU Trend")
    plt.xlabel("Date")
    plt.ylabel("DAU")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()
    print(f"[INFO] 已保存趋势图: {out_path}")