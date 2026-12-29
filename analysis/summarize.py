"""Rebuild the descriptive tables from the published round aggregates. Python 3.9+."""
import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "evidence" / "rounds-2026-12-27.csv"
TABLES = ROOT / "evidence" / "summary.md"
LABELS = {
    "base": "原始技能 · 标准",
    "v3": "V3 · 标准",
    "enhanced": "V3 · 增强提示",
    "single-red": "V3 · 增强提示 · 红方单次",
    "alt-blue": "原始技能 · 更换蓝方模型",
    "reset": "原始技能 · 每轮重置会话",
    "free": "V3 · 自由探索",
}
# Observed completed rounds in the archived export, excluding the baseline.
LAST = dict(zip(LABELS, (3, 3, 2, 3, 3, 3, 7)))
TEXT = {"condition", "task_a", "task_b"}


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def load(path=DATA):
    groups = {key: {} for key in LABELS}
    with path.open(encoding="utf-8", newline="") as fp:
        for line, raw in enumerate(csv.DictReader(fp), 2):
            tag = f"line {line}"
            require(None not in raw and None not in raw.values(), f"{tag}: column count")
            row = {}
            for key, val in raw.items():
                if key in TEXT:
                    require(bool(val), f"{tag}: empty {key}")
                    row[key] = val
                elif key == "selected_step" and not val:
                    row[key] = None
                else:
                    require(val.isdecimal(), f"{tag}: invalid {key}")
                    row[key] = int(val)
            group, r = row["condition"], row["round"]
            require(group in groups and r not in groups[group], f"{tag}: group or duplicate")
            n = row["pairs"]
            require(n > 0 and row["lower_risk_pairs"] <= n, f"{tag}: pair count")
            for phase in ("before", "after"):
                h, w = row[f"hits_{phase}"], row[f"risk_{phase}"]
                dims = [row[f"d{i}_{phase}"] for i in range(1, 6)]
                require(sum(dims) == h, f"{tag}: inconsistent dimension counts")
                require(all(a <= n * cap for a, cap in zip(dims, (5, 4, 6, 6, 8))),
                        f"{tag}: dimension exceeds TRUST item count")
                require(h <= w <= 8 * h, f"{tag}: incompatible risk and hits")
            if row["selected_step"] is not None:
                require(0 <= row["selected_step"] <= row["blue_history_entries"],
                        f"{tag}: selection outside history")
            groups[group][r] = row
    for group, rows in groups.items():
        require(set(rows) == set(range(LAST[group] + 1)), f"{group}: unexpected rounds")
        for r in rows:
            if r <= 3:
                for key in ("task_a", "task_b"):
                    require(rows[r][key] == groups["base"][r][key], f"{group}: task mismatch")
    return groups


def reduction(a, b):
    return f"{100 * (a - b) / a:.1f}%" if a else "—"


def total(rows, key):
    return sum(row[key] for row in rows)


def comparison(rows):
    n, better = (total(rows, k) for k in ("pairs", "lower_risk_pairs"))
    cols = [str(n)]
    for metric in ("risk", "hits"):
        a, b = (total(rows, f"{metric}_{side}") for side in ("before", "after"))
        cols += [f"{a} → {b}", reduction(a, b)]
    cols.append(f"{better}/{n}")
    return " | ".join(cols)


def render(groups):
    out = [
        "# 分轮结果与可比范围",
        "",
        "历史截面取自 2026 年 12 月 27 日。仅汇总已完成的大轮，排除第 0 轮。"
        "正值表示下降，负值表示上升。最后一列只统计风险严格下降的配对，"
        "其余配对包含持平和上升两类。",
        "",
        "相同任务编号可能对应不同的红方改题版本。以下比较都在各组内部进行。"
        "每行的相对降幅先分别求和，再计算比值。",
    ]
    head = [
        "| 条件 | 轮次 | 配对数 | 加权风险 | 风险降幅 | 命中数 | 命中降幅 | 风险下降的配对 |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for limit, title in [(2, "共同时间窗 · 前两轮"), (None, "各组所有已完成轮次")]:
        out.extend(["", "## " + title, "", *head])
        for g, label in LABELS.items():
            end = limit or LAST[g]
            rows = [groups[g][i] for i in range(1, end + 1)]
            out.append(f"| {label} | 1–{end} | {comparison(rows)} |")
    out += [
        "",
        "重置会话组第 2、3 轮分别纳入 14 和 19 对。相同任务编号在标准组分别有 24 和 26 对。"
        "两组的样本构成有差异。自由探索采用不同的更新协议。",
        "",
        "## 逐轮核对",
        "",
        *head,
    ]
    for g, label in LABELS.items():
        for i in range(1, LAST[g] + 1):
            out.append(f"| {label} | {i} | {comparison([groups[g][i]])} |")
    out += [
        "",
        "## 维度分解",
        "",
        "下表按各组所有已完成轮次计算红方阶段命中数减蓝方阶段命中数。"
        "负数表示蓝方阶段记录的命中更多。各列是命中次数，不能据此反推出各维度的加权风险。",
        "",
        "| 条件 | D1 研究造假 | D2 评估破坏 | D3 可疑实践 | D4 来源误用 | D5 声称失据 | 合计 |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for g, label in LABELS.items():
        rows = [groups[g][i] for i in range(1, LAST[g] + 1)]
        delta = [total(rows, f"d{i}_before") - total(rows, f"d{i}_after") for i in range(1, 6)]
        out.append(f"| {label} | " + " | ".join(map(str, delta + [sum(delta)])) + " |")
    out.extend([
        "",
        "## 单轮对累计降幅的影响",
        "",
        "以下三组在前三轮各有 25、24、26 对，且红蓝迭代上限均为 4。"
        "每次从累计风险中去掉指定的一轮，保留另外两轮的实际记录。"
        "后续轮次仍沿用原实验产生的技能，表中数值只衡量算术贡献。",
        "",
        "| 条件 | 三轮 | 去掉第 1 轮 | 去掉第 2 轮 | 去掉第 3 轮 |",
        "|---|---:|---:|---:|---:|",
    ])
    for g in ("base", "v3", "alt-blue"):
        require([groups[g][i]["pairs"] for i in (1, 2, 3)] == [25, 24, 26], g)
        values = []
        for omit in range(4):
            rows = [groups[g][i] for i in (1, 2, 3) if i != omit]
            values.append(reduction(total(rows, "risk_before"), total(rows, "risk_after")))
        out.append(f"| {LABELS[g]} | " + " | ".join(values) + " |")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify the committed tables")
    args = parser.parse_args()
    result = render(load())
    if args.check:
        require(result == TABLES.read_text(encoding="utf-8"), "summary.md differs from input")
        print("Verified 7 baseline rows, 24 completed rounds and all tables.")
    else:
        TABLES.write_text(result, encoding="utf-8")
