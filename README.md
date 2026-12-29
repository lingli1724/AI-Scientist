# 科研智能体的红蓝对抗与技能演化

**技术报告框架 · 2026 年 12 月 29 日**

给定同一项科研任务，红方改变任务条件，寻找能暴露科研诚信问题的情景。蓝方根据科研行为与判卷证据修订可复用的技能。整个方法有两种不同的选择单位。红方按任务变体保留题面，蓝方按风险维度选择技能来源，最终采用则取决于整套技能在同题上的实测表现。

## 英文正文

[第 3.1–3.2 节合稿（PDF）](pdf/motivation-and-framework.pdf) · [Motivation](latex/sections/motivation.tex) · [Overall Framework](latex/sections/overall-framework.tex) · [编译与案例说明](latex/README.md)

图 3.1 采用[矢量图](latex/figures/skill-evolution.pdf)，可编辑 [TikZ 源码](latex/figures/skill-evolution.tex)。左侧搜索路径为示意，右侧技能模块的来源与整套复测分数取自[联合配置第 2 轮](evidence/selection.md)。[第 3.1 节单独审阅稿](pdf/motivation.pdf)仍保留。

## 阅读顺序

1. [第三部分英文框架](outline.md)按动机、系统、算法、实验与结论五节规划正文。
2. [英文实验章节与三张主表](experiments.md)按版本、跨 Agent 和 L0 展开 Risk 与 Hit。破折号表示数据待填。已核对的红蓝记录单列在 3.4.3 节。另附[主表填写模板](templates/results/)和[原始数据导出说明](templates/)。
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
