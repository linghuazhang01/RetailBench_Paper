# RetailBench 英文措辞与证据审计

2026-12-29 · 按当前工作区行号 · 仅审计，未改动稿件

主稿的防御语气集中在附录 B–D 和 Limitations。最影响可信度的是 Appendix D 的逐 seed 断言和 Figure 2 的计分解释。最值得在摘要和结论突出的发现是干预结果，它直接检验了四阶段诊断能否找到可改善的决策。

## 一、先处理能被读者直接核对的问题

### 1. Table 11 的全称断言有反例

[appendix_d.tex L74–78](../capter/appendix_d.tex#L74) 写 “All paired deltas hold in sign on 3/3 seeds.” [数据总表 L220](../paper_data.md#L220) 记录 0.25× 下按质量优先减最低价计算的净资产差为 −22.91、−411.74、+667.65。均值 +78 掩盖了方向变化。1.00× 下存活天数差均为 0。另据[实验定义 L209](../paper_data.md#L209)，缩放的是封顶前的目标，保质期上限保持不变。建议替换表注后半段。

> We scale the reorder point and the uncapped order-up-to target by 0.25, 0.45, or 1.00 and round each up to the nearest integer. The shelf-life cap and pricing rule remain fixed. Quality-first sourcing yields higher final net worth on all three seeds at 0.45× and 1.00× and on one of three seeds at 0.25×.

### 2. Figure 2 的 100% 需要解释

[experiment.tex L39–42](../capter/experiment.tex#L39) 的图注把所有柱子概括为实测均值。[图中](../figures/four_stage_scores.pdf)两条参考策略的 S1 和 S2 均为 100%，[数据总表 L145](../paper_data.md#L145) 明确这是计分约定。建议补入图注，同时在 [environment_construction.tex L129–133](../capter/environment_construction.tex#L129) 标明轨迹查询计分适用于 LLM。

> LLM scores are averaged across seeds 41–43 and the scaffolds evaluated for each model. Both reference policies read store records directly and receive 100% on S1 and S2 by construction.

[abstract.tex L14–17](../capter/abstract.tex#L14)、[introduction.tex L97–108](../capter/introduction.tex#L97)、[experiment.tex L13–16](../capter/experiment.tex#L13) 的 “identical information constraints/access” 容易被理解为工具调用、预算和访问方式均相同。保留可见记录范围一致这一重要比较条件。GPT-5.5 仅运行 ReAct，其他模型跨三个 scaffolds 汇总。按[逐次数据](../paper_data.md#L64)分成 19 个配置重新计算，GPT-5.5 with ReAct 的平均期末净资产确实最高。可以直接点出指标。

> GPT-5.5 with ReAct achieved the highest mean final net worth among the 19 LLM configurations, reaching 22.9% of OR-Composite’s mean with access to the same observable store records.

### 3. 两个最低价实验需要分清

[appendix_d.tex L6–11、32–46、98–112](../capter/appendix_d.tex#L6) 和 [analysis.tex L39–49](../capter/analysis.tex#L39) 并列引用两张表，却只给 87.7%。Table 9 屏蔽退货记录并改用最低报价，84.0% 是逐 seed 相对降幅的均值。Table 10 固定定价和补货规则，在执行时更换供应商，87.7% 是按两组平均净资产计算的降幅。正文解释评分机制时应直接引用 Table 10。

> In the OR-Composite ablation, switching to the cheapest quote at order execution reduced mean final net worth by 87.7% with rating feedback enabled. With feedback disabled, mean final net worth was similar under the two rules (107,051 for cheapest-quote sourcing and 106,759 for quality-first sourcing).

“procurement savings largely offset additional refunds” 对应关闭反馈时的 34.2k 与 34.3k。写明该条件，避免读者误用开启反馈时的数据。用 “mean net worth was similar” 替换 “incurs no net-worth penalty”，均值接近不足以证明等效。

**需核实**　Table 9 表注的 “independent ablation batch” 与[总表 L180](../paper_data.md#L180) 所述共享原始对照存在歧义。可能是变体独立运行、对照复用。需根据运行记录确认哪些轨迹复用，确认前可写 “Paired changes compare each variant with its policy’s original run on the same seed.”

### 4. 来源列与校准范围

[appendix_a.tex L17–37](../capter/appendix_a.tex#L17) 的 Source 列 11 行中 10 行为空，表题与前文仍承诺列出 provenance。补齐来源，或将表题改为 “Environment configuration”，将合成语料来源放入表注并同步改 L11–13。

[environment_construction.tex L61–64](../capter/environment_construction.tex#L61) 的 KS 结果可加上 [appendix_a.tex L77–85](../capter/appendix_a.tex#L77) 的样本范围。周度回放未覆盖评分、新闻和日流量缩放。避免让 “closely match” 充当整个模拟器的验证结论。

> In held-out weekly replays covering 84 of the 96 SKUs, the KS distance between observed and simulated within-category share distributions was 0.063 under both store and temporal splits.

## 二、优先改写的防御性表达

| 位置 | 原文片段与问题 | 建议英文 |
|---|---|---|
| [Appendix B L5–8](../capter/appendix_b.tex#L5) | “not tuned on …” 与前半句重复，括号像预先答辩。保留隐藏信息边界和固定参数事实。 | OR-Composite uses the store records available to LLM agents. Supplier quality, demand parameters, and news multipliers remain hidden. We fixed all hyperparameters before evaluation on seeds 41–43. |
| [Appendix C L47–48](../capter/appendix_c.tex#L47) | “checks only” 把可复核的检索指标写成能力缺陷。 | S2 records whether the agent queried every required record within its freshness window before the action. |
| [Appendix C L95–99](../capter/appendix_c.tex#L95) | “rather than full economic optimality” 主动引入没有设定的目标。保留并列最高质量和退款概率截断说明。 | The sourcing score measures how often the selected supplier has the highest current quality among valid quotes, allowing ties. |
| [Appendix D L44–46](../capter/appendix_d.tex#L44) | “rather than isolating a pure information effect” 有重要实验边界，宜直接说明改动。 | The cheapest-quote variant changes both the available quality signal and the supplier selection rule. |
| [Appendix D L99–103](../capter/appendix_d.tex#L99) | “To remove pricing-rule confounding” 像在解释前一实验的缺陷。 | The factorial experiment varies supplier choice at order execution and the effect of ratings on demand while keeping the pricing and replenishment rules fixed. |
| [Limitations L1–8](../capter/limitations.tex#L1) | “without … lacks … may not fully generalize” 连续列缺口，且重复单店范围。保留人类基线缺失这一事实。 | RetailBench models a single supermarket and compares LLM agents with two rule-based policies. Comparisons with human retail managers remain open. Multi-store experiments could test how competition and product shelf life affect the relative importance of sourcing and replenishment. |

## 三、让主张和证据一一对应

**摘要、引言和结论。** [abstract.tex L18–24](../capter/abstract.tex#L18)、[introduction.tex L109–121、139–144](../capter/introduction.tex#L109)、[conclusion.tex L8–12](../capter/conclusion.tex#L8) 反复出现 “short-sighted” 和 “govern early survival”。轨迹能观察到报价选择，无法据此确定模型动机。跨模型分析给出关联，OR-Composite 消融检验评分通道，DeepSeek-V4-Pro with ReAct 干预直接检验诊断的用途。建议摘要结尾突出后者，结论再补机制。

> Five of seven models scored above 70% on both monitoring and evidence collection. For DeepSeek-V4-Pro with ReAct, jointly adjusting order quantities and supplier choice closed 55.6% of the mean final net worth gap to OR-Composite.

> Order quantity accuracy showed the strongest association with survival among the three decision components. In OR-Composite ablations, cheapest-quote sourcing reduced subsequent sales when customer ratings influenced demand.

**文献对比。** [introduction.tex L42–66](../capter/introduction.tex#L42) “Existing benchmarks fall short in both respects” 和 [related_work.tex L3、7–8](../capter/related_work.tex#L7) 的整类断言容易被单个反例推翻。[对比表 L18–32](../table/benchmark_comparison.tex#L18) 已列出若干有部分过程评价的工作。把贡献落在组合覆盖上。Figure 1 原图写有 “Price only” 和 “Final outcome only”，应同步限定为示意情形。

> Among the benchmarks in Table 1, RetailBench combines transaction-fitted demand, within-category price interactions, and rating feedback with diagnostics for evidence collection, decisions, and stockout response.

**模型与 scaffold。** [experiment.tex L20–31](../capter/experiment.tex#L20) “accounts for” 容易被读成方差分解。按六个共同模型计算的边际均值范围支持描述性比较，仍可呈现模型内差异。

> Mean survival ranged from 43.3 to 139.0 days across models and from 67.9 to 85.0 days across scaffolds. For DeepSeek-V4-Pro, mean survival ranged from 90 days with Reflection to 180 days with Plan-and-Act.

**订单行为。** [analysis.tex L23–37](../capter/analysis.tex#L23) “overlook” 推断了模型没有注意到证据，“just” 代替读者判断成本。可写以下两句。

> In 44.0% of the 3,666 eligible order lines, agents selected a supplier with a higher recorded return rate than an available alternative. The median cost of switching to a lower-return supplier was 0.14% of available cash.

**缺货与汇总。** [analysis.tex L63–72、83–96](../capter/analysis.tex#L83) 的 41.3% 按 rollout 平均，40.5% 和 5.8% 按订单行汇总，应明确分母并复核订单行筛选。S4 的 20.9% 是 55 条有效轨迹的均值，23.8% 是 1,514 个事件的比例。[Appendix C L20–27](../capter/appendix_c.tex#L20) 的 “fully LLM trajectories” 可一并修正。用分组比较替换 “raises”，保留 fill proxy 的估算性质。

> Adequate orders followed 23.8% of the 1,514 actionable stockouts pooled across LLM rollouts. The estimated seven-day fill rate was 12.6% after no order, 16.5% after an inadequate order, and 42.2% after an adequate order.

**其他局部修订。** [Appendix D L127](../capter/appendix_d.tex#L127) 用 “reduces mean final net worth by” 替换 “destroys”。[Appendix E L46](../capter/appendix_e.tex#L46) 保留日志来源并与正文的摘要口径一致，可写 “Summary of the execution prompt and scaffold-specific instructions from run logs.” [Appendix F L1](../capter/appendix_f.tex#L1) 的 “Interventions experiment” 改为 “Interventions on LLM Ordering Decisions”。[主表 L9](../table/aggregate_main_results.tex#L9) 和 [干预表 L19](../capter/appendix_f.tex#L19) 建议统一写 “Units sold (k)”，避免与 Table 10 的销售金额混淆。

## 四、保留的边界与核查范围

- 保留 stockout 的正库存条件、无有效事件时排除 S4、价格网格的数值误差、干预仅改变指定决策及 prompt 原文中的否定指令。这些限制直接影响指标含义或复现。
- 主实验统一使用 seeds 41–43。入稿文件未见单一种子限定。[Appendix D L113–115](../capter/appendix_d.tex#L113) 的十种子扩展有[总表 L205](../paper_data.md#L205)记录，属于额外分析。若正文和附录严格只保留统一三种子结果，可将扩展移至独立补充记录，不能给十种子统计量改贴三种子标签。
- 逐一阅读 arxiv_main.tex、capter/ 的 16 个文件和 table/ 的 3 个文件。入口、evaluation_protocol、code_availability、scaffold_results 未见需优先处理的防御措辞。temp/ 下 19 个历史或未引用文件另做关键词筛查，未计入投稿问题。
- 对照 paper_data.md，按 57 条经营记录复算模型、scaffold 和配置层面的关键均值，核对 Figure 1 和 Figure 2 的文字。未重跑模拟器，未独立核验外部文献、发布链接及实验批次来源。英文建议为可读文本，写回 LaTeX 时须处理百分号、数学符号和交叉引用。
