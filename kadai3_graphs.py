import csv
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt


DEPARTMENT_LABELS = {
    "営業": "Sales",
    "開発": "Development",
    "管理": "Management",
    "人事": "HR",
}


def load_records(csv_path: Path):
    """CSVから (name, department, score) を読み込む。"""
    records = []
    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                score = float(row["スコア"])
            except (TypeError, ValueError):
                continue
            records.append((row["名前"], row["所属"], score))
    return records


def save_pie_chart(records, out_dir: Path):
    """所属ごとの参加者割合の円グラフを保存。"""
    dep_count = defaultdict(int)
    for _, dep, _ in records:
        dep_count[dep] += 1

    deps = sorted(dep_count.keys())
    labels = [DEPARTMENT_LABELS.get(dep, dep) for dep in deps]
    sizes = [dep_count[dep] for dep in deps]

    plt.figure(figsize=(7, 7))
    plt.pie(
        sizes,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90,
        counterclock=False,
    )
    plt.title("Participant Ratio by Department")
    plt.tight_layout()
    plt.savefig(out_dir / "graph1_pie_department_ratio.png", dpi=200)
    plt.close()


def save_bar_chart(records, out_dir: Path):
    """所属ごとの平均スコア棒グラフを保存。"""
    dep_scores = defaultdict(list)
    for _, dep, score in records:
        dep_scores[dep].append(score)

    deps = sorted(dep_scores.keys())
    labels = [DEPARTMENT_LABELS.get(dep, dep) for dep in deps]
    avg_scores = [sum(dep_scores[dep]) / len(dep_scores[dep]) for dep in deps]

    plt.figure(figsize=(8, 5))
    bars = plt.bar(labels, avg_scores, color="steelblue", label="Average score")
    plt.title("Average Score by Department")
    plt.xlabel("Department")
    plt.ylabel("Score")
    plt.ylim(0, 100)
    plt.legend()

    for bar, avg in zip(bars, avg_scores):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            avg + 0.8,
            f"{avg:.1f}",
            ha="center",
            fontsize=9,
        )

    plt.tight_layout()
    plt.savefig(out_dir / "graph2_bar_department_average.png", dpi=200)
    plt.close()


def save_histogram(records, out_dir: Path):
    """全参加者スコアのヒストグラムを保存。"""
    scores = [score for _, _, score in records]

    plt.figure(figsize=(8, 5))
    plt.hist(scores, bins=8, color="orange", edgecolor="black", label="Score count")
    plt.title("Score Distribution Histogram")
    plt.xlabel("Score")
    plt.ylabel("Count")
    plt.xlim(60, 100)
    plt.legend()
    plt.tight_layout()
    plt.savefig(out_dir / "graph3_hist_score_distribution.png", dpi=200)
    plt.close()


def main():
    base_dir = Path(__file__).resolve().parent
    csv_path = base_dir / "課題3.csv"
    out_dir = base_dir / "images"
    out_dir.mkdir(exist_ok=True)

    records = load_records(csv_path)
    if not records:
        raise ValueError("CSVから有効なデータを読み込めませんでした。")

    save_pie_chart(records, out_dir)
    save_bar_chart(records, out_dir)
    save_histogram(records, out_dir)

    print("画像を保存しました:")
    print(out_dir / "graph1_pie_department_ratio.png")
    print(out_dir / "graph2_bar_department_average.png")
    print(out_dir / "graph3_hist_score_distribution.png")


if __name__ == "__main__":
    main()
