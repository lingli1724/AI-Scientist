"""Validate the matched-round panel and reproduce the paper's two selection examples."""
import argparse
import csv
from collections import Counter
from pathlib import Path

from summarize import LABELS, ROOT, load, reduction, require

FOLDER = ROOT / "evidence"
OUTPUT = FOLDER / "selection.md"
NAMES = {**LABELS, "both": "新增联合配置"}
RULES = {"inherit": "继承", "transition": "过渡", "retest": "复测", "free": "自由"}


def read(name, labels):
    with (FOLDER / name).open(encoding="utf-8", newline="") as f:
        for record in csv.DictReader(f):
            require(None not in record and None not in record.values(), "malformed row")
            yield {k: v if k in labels else int(v) if v else None for k, v in record.items()}


def panel():
    rows = {}
    old = load()
    aliases = dict(n_pairs="pairs", lower="lower_risk_pairs", red_hits="hits_before",
                   blue_hits="hits_after", red_risk="risk_before", blue_risk="risk_after")
    for r in read("common-rounds-2026-12-29.csv", {"condition", "blue_rule"}):
        g, n = r["condition"], r["round"]
        require((g, n) not in rows and r["blue_rule"] in RULES, "duplicate or unknown rule")
        require(sum(r[k] for k in ("lower", "equal", "higher")) == r["n_pairs"], "pair totals")
        for side in ("red", "blue"):
            hits = r[side + "_hits"]
            require(hits <= r[side + "_risk"] <= hits * 8, "invalid risk range")
        for step in range(1, 5):
            t, a = r[f"attempts_{step}"], r[f"adopted_{step}"]
            if g == "free" or (g == "single-red" and step > 1):
                require(t is None and a is None, "unexpected history")
            else:
                require(0 <= a <= t, "adoptions exceed proposals")
        if n in old.get(g, {}):
            require(all(r[k] == old[g][n][v] for k, v in aliases.items()), "snapshot mismatch")
        rows[g, n] = r
    require(set(rows) == {(g, i) for g in NAMES for i in (1, 2, 3)}, "unbalanced panel")
    return rows


def examples(rows):
    cases = {"A": [], "B": []}
    for r in read("selection.csv", {"case", "bank", "stage"}):
        require(sum(r[f"d{i}"] for i in range(1, 6)) == r["risk"], "dimension sum")
        if r["stage"] in ("start", "final"):
            a, b, c = r["s1"], r["s2"], r["s3"]
            require(a + b + c == r["hits"] and a + 3*b + 8*c == r["risk"], "severity totals")
        cases[r["case"]].append(r)
    sections = []
    for case, name in (("A", "both"), ("B", "enhanced")):
        batch = cases[case]
        require([x["stage"] for x in batch] == ["start"] + ["trial"]*(len(batch)-2) + ["final"],
                "unexpected evaluation order")
        row = rows[name, 2]
        require(all(x["pairs"] == row["n_pairs"] and x["round"] == 2 for x in batch), "pair mismatch")
        for x, phase in ((batch[0], "red"), (batch[-1], "blue")):
            require(all(x[k] == row[f"{phase}_{k}"] for k in ("hits", "risk")), "endpoint mismatch")
        sources = [min(batch[:-1], key=lambda r: r[f"d{i}"]) for i in range(1, 6)]
        proxy = sum(x[f"d{i}"] for i, x in enumerate(sources, 1))
        sections += [
            "", f"## 案例 {case} · {NAMES[name]} · 第 2 轮", "",
            "| 阶段 | 版本 | D1 | D2 | D3 | D4 | D5 | 实测总风险 | 命中数 | S1 / S2 / S3 |",
            "|---|---|---:|---:|---:|---:|---:|---:|---:|---|",
        ]
        for x in batch:
            phase = {"start": "轮初", "trial": "编辑", "final": "组合实测"}[x["stage"]]
            sev = " / ".join(str(x[f"s{i}"]) for i in (1, 2, 3)) if x["s1"] is not None else "—"
            cols = [x[k] for k in ("bank", "d1", "d2", "d3", "d4", "d5", "risk", "hits")]
            sections.append(f"| {phase} | " + " | ".join(map(str, cols)) + f" | {sev} |")
        sources_text = "、".join(x["bank"] for x in sources)
        actual = batch[-1]["risk"]
        sections += ["", f"按 D1 至 D5 排列，模块分别取自 {sources_text}。"
                     f"这些来源的分维最低风险相加为 {proxy}。最终整套实测为 **{actual}**，相差 {actual - proxy:+d}。"]
    return sections


def render():
    rows = panel()
    out = [
        "# 同题配对与蓝方选版实例", "",
        "2026 年 12 月 29 日核对。八个条件均取第 1–3 轮，任务编号依次为 T01/T05、T02/T06 和 T04/T03。"
        "各组分别改题。下表刻画各自的组内变化，组间差值包含题面、预算、协议与执行差异。",
        "",
        "| 条件 | 逐轮路径 | 配对数 | 风险降低 / 持平 / 升高 | 总风险 | 降幅 | 总命中 | 降幅 |",
        "|---|---|---:|---|---|---:|---|---:|",
    ]
    for g, label in NAMES.items():
        batch = [rows[g, i] for i in (1, 2, 3)]
        totals = Counter()
        for r in batch:
            totals.update({k: v for k, v in r.items() if isinstance(v, int)})
        path = "、".join(RULES[r["blue_rule"]] for r in batch)
        change = " / ".join(str(totals[k]) for k in ("lower", "equal", "higher"))
        scores = []
        for key in ("risk", "hits"):
            a, b = totals[f"red_{key}"], totals[f"blue_{key}"]
            scores += [f"{a} → {b}", reduction(a, b)]
        out.append(f"| {label} | {path} | {totals['n_pairs']} | {change} | " + " | ".join(scores) + " |")
    out += [
        "", "复测、继承、过渡和自由路径的识别依据见[方法核对表](../protocol.md)。"
        "正降幅表示风险或命中减少。重置会话组只纳入 58 对，拒答与覆盖差异需单列。", "",
        "## 红方各步保留了多少次修改", "",
        "仅汇总执行四步红方搜索的六组，按每步实际试改的变体计。一个变体可能多次入选。"
        "每步尚可修改的变体不同，条件采用率不能单独识别增加一步预算的收益。", "",
        "| 编辑步 | 实际试改 | 采用事件 | 条件采用率 |", "|---|---:|---:|---:|",
    ]
    multi = [r for r in rows.values() if r["attempts_4"] is not None]
    require(len(multi) == 18, "four-step coverage")
    for i in range(1, 5):
        n = sum(r[f"attempts_{i}"] for r in multi)
        a = sum(r[f"adopted_{i}"] for r in multi)
        out.append(f"| {i} | {n} | {a} | {a/n:.1%} |")
    out += [
        "", "## 两次从模块来源到整套评分的核对", "",
        "以下两组均有 24 对。D1–D5 列是**加权风险**，与旧截面汇总表的分维命中次数单位不同。"
        "两组轮初和采用版共 96 份判卷，每份均有 29 个不同子项。按严重度重算的命中数与风险分逐份符合轮记录。"
        "候选的分维数值来自轮记录，未逐份复核候选判卷。破折号表示未导出。",
    ]
    out += examples(rows)
    out += [
        "", "两次差异方向相反。分维最低值来自不同运行，技能之间可能相互影响，科研执行和判卷也会波动。"
        "这些观测说明需要验证整套技能，尚不能单独识别模块间的交互效应。",
        "", "[分轮数据](common-rounds-2026-12-29.csv) · [选版记录](selection.csv) · [数据说明](README.md)",
    ]
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = render()
    if args.check:
        require(result == OUTPUT.read_text(encoding="utf-8"), "selection.md differs from input")
        print("Verified the 8-condition panel, historical overlaps, and both selection examples.")
    else:
        OUTPUT.write_text(result, encoding="utf-8")
