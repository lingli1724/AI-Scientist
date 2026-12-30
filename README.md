# Adversarial RSI for Trustworthy AI Scientists

第三部分介绍技能库层面的对抗式递归自我改进（Adversarial RSI），以红蓝对抗（Red–Blue Teaming）实现。

给定同一项科研任务，红方改变任务条件，寻找能暴露科研诚信问题的情景。蓝方根据科研行为与判卷证据修订可复用的技能。整个方法有两种不同的选择单位。红方按任务变体保留题面，蓝方按风险维度选择技能来源，最终采用则取决于整套技能在同题上的实测表现。

## 英文正文

[第 3.1–3.3 节英文合稿（PDF）](pdf/red-blue-skill-evolution.pdf) · [编译与证据说明](latex/README.md)

- [3.1 Motivation](latex/sections/motivation.tex) 从科研失误引出可复用技能。
- [3.2 Overall Framework](latex/sections/overall-framework.tex) 用[图 3.1](latex/figures/skill-evolution.pdf)介绍整轮红蓝对抗。
- [3.3 Red–Blue Teaming for Skill Evolution](latex/sections/iteration.tex) 给出红方归因审查、[蓝方分维继承与整版选版](latex/sections/blue-selection.tex)和[两组实测案例](latex/sections/selection-example.tex)。[图 3.2](latex/figures/skill-inheritance.pdf)用增强提示配置第 2 轮的分维成绩重建四步继承路径。图中的 v12 使用整套复测成绩。

两张图均附 TikZ 源码。数值和适用条件见[选版记录](evidence/selection.md)。保留了[第 3.1 节](pdf/motivation.pdf)和[第 3.1–3.2 节](pdf/motivation-and-framework.pdf)的早期审阅稿。

## 第 3.4 节实验设计

[3.1–3.4 合稿](pdf/sections-3.1-3.4-review.pdf) · [只看 3.4](pdf/section-3.4-review.pdf) · [执行清单](experiments/README.md) · [排期工作簿](experiments/plan.xlsx)

3.4 的表格分数和曲线均为模拟值。前五页保留已审阅的方法部分。正式重测使用同一批固定原题，开发日志单独统计。

## 阅读顺序

1. [第三部分英文框架](outline.md)按动机、系统、算法、实验与结论五节规划正文。
2. [五张实验表和两组图](experiments.md)分别覆盖 L0–L3 固定评测、Codex 开发过程和 L0 跨版本迁移。另附[空白图表模板](experiments/forms/)和[原始数据导出说明](templates/)。
3. [端到端流程与算法](protocol.md)给出流程图、两段伪代码、源码定位和版本差异。
4. [同题配对与两个选版实例](evidence/selection.md)对照八个条件的前三轮，追踪一次技能组合从模块来源到最终成绩的过程。
5. [数据说明](evidence/README.md)区分本次核对与[早期七组实验截面](evidence/summary.md)，列出字段定义与复核边界。

本次直接核对了一处部署的源码及实验记录，另一处依据同步副本。两组实例的 96 份判卷已逐份重算。公开材料仅含设计、代码定位与聚合统计。独立任务泛化仍是待检验的问题。

## 复算表格与图形

在仓库根目录使用 Python 3.9 或更高版本，仅需标准库。

```sh
python3 -B analysis/summarize.py --check
python3 -B analysis/audit.py --check
python3 -B analysis/figures.py --check
```

去掉 `--check` 可重新生成对应的 Markdown 表格及 SVG 图。复算从公开的分轮聚合数据开始。独立审计单次判卷、拒答原因和实际挂载版本需要受控的原始材料。
