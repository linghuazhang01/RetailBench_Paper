# ACL / ARR 独立审稿报告

**论文标题**　*RetailBench: Benchmarking and Diagnosing Long-Horizon Decision-Making of LLM Agents in Data-Grounded Retail Operations*

**审稿结论**　**Overall 2.5 / 5.0 — Borderline Findings，倾向 Weak Reject / Resubmit**

**审稿范围**　已通读 PDF 全部 17 页，包括正文、Limitations、References、Appendix A–F，并直接渲染检查全部页面、6 幅图、12 张表及 17 个编号公式。仅使用指定的 `main.pdf`、`main.txt` 作为投稿材料。外部检索限于公开学术文献及会议论文记录，未访问投稿项目仓库、主页或作者身份信息。

---

# 1. 总体印象与核心判断（Summary & Verdict）

## 1.1 论文概述

本文提出 RetailBench，一个面向 LLM Agent 长程经营决策的超市管理 Benchmark。Agent 在部分可观测环境下管理 19 个品类、96 个 SKU，最多持续经营 180 天，需要协调采购、定价、供应商选择、库存、货架、现金流以及顾客评价反馈。

论文的主要贡献包括：

1. 基于 Dominick’s 超市交易数据拟合需求参数，结合季节性、品类内竞争、供应商质量、顾客评分和新闻事件构建仿真环境。
2. 提出四阶段过程评测框架，分别衡量 Product Monitoring、Evidence Collection、Decision Quality 和 Stockout Response。
3. 设计 OR-Composite 和 Privileged Heuristic 两个参考策略，并对七个 LLM、三种 Agent scaffold 进行评测。
4. 通过参考策略消融与 DeepSeek-V4-Pro 的执行级干预，将经营失败归因于补货数量校准不足和过度依赖低价供应商。

## 1.2 核心判断

**这篇论文具有明确的研究价值，尤其是将长程 Agent 评测从最终收益推进到可诊断的经营决策过程。** 在目前的商业经营类 Benchmark 中，将真实交易数据、内生需求、库存约束、动态供应商质量与执行级干预结合起来，具有一定的差异化优势。

我尤其认可 Appendix D 的受控机制消融，以及 Appendix F 尝试直接修改 Agent 行为来检验诊断结果。这两部分使论文超出了常规的模型排行榜研究。

但当前版本存在三个影响录用判断的核心问题：

- **环境有效性尚未得到充分验证。** 真实数据支持的是部分需求参数，而决定主要实验结论的评分反馈、供应商动态和经营规模主要来自人为设定。论文没有充分证明这些设定下得到的失败模式具有稳健性。
- **四阶段指标的 construct validity 不足。** 查询记录、隐藏质量排名、静态利润以及库存覆盖规则具有不同的评价对象和难度，直接比较其百分比分数，无法充分证明 Agent 的主要瓶颈位于 evidence-to-action 环节。
- **实验归因的外推范围过大。** 主要 LLM 实验只有三个环境 seed，最强模型仅测试 ReAct，关键干预仅在一个模型与一种 scaffold 上开展，难以支撑跨模型的因果诊断。

因此，我认为论文已有较好的 Benchmark 原型和一组值得发表的实验观察，但尚未达到 ACL Main 所要求的验证充分性与结论可信度。

---

# 2. ARR 量表打分

## 2.1 分数与理由

| 维度 | 分数 | 理由 |
|---|---:|---|
| **Soundness** | **2.5 / 5** | 形式化定义和消融设计较完整，但需求校准、过程指标有效性、比较公平性及因果外推存在实质性缺口。 |
| **Excitement** | **3.5 / 5** | 长程经营、动态反馈和过程诊断的组合有吸引力，具备成为有用研究平台的潜力，但部分核心发现与已有工作重合。 |
| **Presentation** | **3.5 / 5** | 正文组织清楚，主线集中，图表总体专业，但部分定义分散、比较表偏乐观，Table 2 存在明显越界。 |
| **Reproducibility** | **2.5 / 5** | 附录提供较多公式和参数，但缺少完整校准流程、关键生成参数、精确运行配置及完整 Agent prompts。 |
| **Overall** | **2.5 / 5** | Borderline Findings。贡献值得继续打磨，目前核心诊断与环境有效性证据不足以支持稳定录用。 |
| **Confidence** | **4.0 / 5** | 已完整阅读全文及附录，复核主要数值、数学定义和近邻工作。受 PDF-only 限制，无法验证实现和原始轨迹。 |

## 2.2 与近两年顶会录用论文的对标

以下对标主要考察研究设计、评测有效性和 NLP 贡献，不直接比较不同任务的模型分数。

| 已录用论文 | 值得对标的方面 | RetailBench 的差距 |
|---|---|---|
| [Market-Bench: Benchmarking Large Language Models on Economic and Trade Competition](https://aclanthology.org/2026.acl-long.1853/) — ACL 2026 Main，`full_text` | 采购、零售、竞争与自然语言营销联合评测，覆盖 20 个模型，并区分经济、运营及语义指标。 | RetailBench 的库存和延迟反馈更丰富，但语言能力在经营中的独立作用尚未验证。 |
| [CostBench: Evaluating Multi-Turn Cost-Optimal Planning and Adaptation in Dynamic Environments for LLM Tool-Use Agents](https://aclanthology.org/2026.acl-long.584/) — ACL 2026 Main，`full_text` | 明确的成本目标、可验证参考轨迹、多种动态扰动和分解指标。 | RetailBench 的参考指标更依赖启发式选择，尚缺少对指标与实际决策价值之间关系的验证。 |
| [PlanBench-XL: Evaluating Long-Horizon Planning of LLM Tool-Use Agents in Large-Scale Tool Ecosystems](https://aclanthology.org/2026.emnlp-main.385/) — EMNLP 2026 Main，`abstract_only` | 327 个零售任务、1,665 个工具，并通过工具失效和干扰检验适应能力。 | RetailBench 时间跨度更长，但任务、市场与初始条件的覆盖面较窄。 |
| [TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks](https://proceedings.neurips.cc/paper_files/paper/2025/hash/0d744742f6fac4d1134c019b7cef3c8a-Abstract-Datasets_and_Benchmarks_Track.html) — NeurIPS 2025 Datasets and Benchmarks，`full_text`，[论文全文](https://arxiv.org/pdf/2412.14161) | 明确的中间 checkpoints、程序化验证、真实工作流与部分得分。 | RetailBench 的 S1–S4 更具领域针对性，但部分分数缺乏独立于规则设计的有效性依据。 |
| [MCPMark: A Benchmark for Stress-Testing Realistic and Comprehensive MCP Use](https://proceedings.iclr.cc/paper_files/paper/2026/hash/8138d211ce8790fdfbeeeb9781838a37-Abstract-Conference.html) — ICLR 2026，`abstract_only` | 可验证任务、明确初始状态，以及重复执行可靠性评测。 | RetailBench 缺少区分环境随机性与模型执行随机性的重复试验。 |

### ACL / ARR 契合度

**契合度中等偏高，约 3.5/5。**

本文适合 ACL 的 Agents、Evaluation、LLM Reasoning、Tool Use 和 Applications 等方向。长程工具使用、外部记忆、结构化数据分析、自然语言新闻理解均具有 NLP 研究意义。

不过，当前论文最有说服力的内容集中在库存控制、供应商选择与数值计算。p.12 Table 5 明确指出：

> “individual review texts are not exposed”

这意味着 93,727 条生成评论没有直接构成 Agent 的语言理解任务。新闻是否真正影响模型行为也没有独立实验。

如果希望获得 ACL Main 审稿人的积极评价，需要更明确地回答：**LLM 在这个环境中承担了哪些具有语言和推理特征的任务，这些能力如何影响经营结果？**

### Gap to Accept

目前距离 ACL Main 最关键的差距集中在四个方面：

1. 从交易参数拟合推进到完整仿真环境的有效性验证。
2. 从过程规则打分推进到经过验证的决策能力测量。
3. 从单一 Agent 干预推进到跨模型、跨环境的可靠机制验证。
4. 从经营仿真平台推进到具有明确 NLP 科学问题的 Benchmark。

---

# 3. 主要优点（Strengths）

## S1. 具有实际研究价值的长程决策结构

**位置：p.1 L039–051；p.3 L179–202；p.4 L233–262。**

论文较好地识别了长期经营中值得研究的行为，例如：

> “early mistakes can accumulate and leave agents with fewer opportunities to recover”

现金占用、供应商交付延迟、库存过期、质量反馈和未来销量之间存在跨时间依赖。这些机制使任务能够检验短程任务成功率难以覆盖的能力，包括延迟信用分配、风险管理和长期资源配置。

## S2. 相比纯人工需求曲线，具备更好的经验数据基础

**位置：p.4 Eq. (1)–(3)；p.11 Appendix A.1–A.3，L804–858。**

论文给出了周度需求估计、季节性价格斜率、负斜率检查、store/time split 及解析交叉价格敏感度。

尤其是 Eq. (13) 的推导与 Eq. (2)–(3) 一致。作者也主动说明负交叉敏感度可能来自：

> “category-expansion mechanics rather than consumer preference complementarity”

这一限定在经济解释上是必要且有价值的。

## S3. 过程诊断框架具有可扩展性

**位置：p.4–5 L281–343，Eq. (5)–(10)；p.7 Figure 2；p.14 Table 8。**

S1–S4 将经营过程拆分为监控、查询、执行和补救，使得不同模型可以具有不同失败画像。

例如，Kimi-K2.6 与 GLM-5.1 的 S2 相差 66 个百分点，而 S3 仅相差 0.5 个百分点。这一观察为进一步研究 Agent 如何使用已获取的信息提供了有价值的切入点。

## S4. 参考策略消融是全文最有说服力的实验

**位置：p.15 L1065–1097；p.16 Tables 10–11。**

Table 10 对采购策略和评分反馈进行 \(2\times2\) 交叉控制，并区分退款、采购成本和销售收入。

作者进一步扩展到十个环境 seed，报告净资产交互效应为 85,526，且 10/10 seed 为正。

这较好地证明了在当前 simulator 中，低价采购的长期损失高度依赖评分反馈渠道。Table 11 进一步展示了采购数量与供应商策略之间的相互依赖。

## S5. 执行级干预比仅报告相关性更具解释力

**位置：p.8 L569–591；p.16–17 Appendix F，Table 12。**

论文通过拦截 `place_order` 改写订单数量和供应商，同时保留 Agent 对选品、定价和订货时机的控制。

这种设计能够直接检验替换具体决策模块所产生的经营改善，具有较好的诊断研究价值。建议后续工作将其发展为论文的中心实验。

---

# 4. 分级问题清单

## 4.1 CRITICAL — 直接影响结论可信度或录用判断

### C1 [CONTENT] 真实交易数据校准尚不能充分支撑完整需求模型的有效性

**位置：p.1 L009–016、L076–083；p.4 L215–232，Eq. (2)–(3)；p.11 Appendix A.1–A.3，L805–858。**

关键原文：

> “grounded in real-world transaction data”  
> “Held-out replays closely match within-category shares”  
> “without ratings, news, or 7× scaling”

#### 问题与根因

目前最重要的环境验证只覆盖 84/96 个 SKU 的周度需求规格，并且明确排除了评分、新闻和流量缩放。论文仍缺少对实际执行环境中的需求规模、价格响应、品类总销量以及经营结果分布的验证。

具体存在以下问题。

**① Eq. (12) 拟合的统计量与 Eq. (3) 使用的需求概率不完全对应。**

Eq. (12) 拟合单个产品的周度购买比例：

\[
\operatorname{logit}(Y_{jsw}/N_{sw})
=\alpha_j+\widetilde\beta_{jw}p_{jsw}+\xi_{jsw}.
\]

但 Eq. (3) 又引入品类购买概率和条件份额。两者之间没有给出联合估计或重新校准过程。

举一个直接的数学例子。假设同一品类有两个吸引力相同的 SKU，均为 \(a\)，且 \(a\) 较小。单品回归隐含的购买概率约为 \(a\)，而 Eq. (3) 给出的单品购买概率约为：

\[
\frac{2^{1/3}a}{2}=2^{-2/3}a\approx0.63a.
\]

此时两个产品的品类内份额仍完全正确，但绝对销量可能明显偏离。

因此，**良好的 within-category share KS 无法单独验证销量规模，而销量规模直接决定租金覆盖、补货数量和破产风险。**

**② 仅使用 positive-sales observations 可能产生选择偏差。**

p.11 L808–810 明确要求 `sales > 0`。低销量和零销量观察被排除，同时没有说明如何区分真实零需求、缺货及未上架。

**③ 价格斜率缺少充分识别。**

Eq. (12) 没有展示促销、门店异质性、非价格季节性等控制变量。历史价格与需求冲击可能相关，回归系数不能直接解释为可靠的因果价格响应。

#### 可执行修改建议

- 补充绝对销量、品类总量、收入、零销量比例、需求波动和销量自相关的 held-out 验证。
- 报告 MAE、WAPE、分位数误差及 SKU/category 层级误差。
- 比较独立 logit、现有 cubic aggregation 和其他品类聚合规格。
- 明确训练集、测试集、SKU 筛选时间及各项参数是否仅通过训练数据确定。
- 对价格系数使用更审慎的表述，例如 `historically estimated price-response coefficients`。

这是我对环境有效性的首要保留意见。

---

### C2 [CONTENT] 四阶段指标存在构念错位，无法直接支持“主要瓶颈发生在证据收集之后”

**位置：p.2 L108–114；p.4–5 Eq. (5)–(10)；p.6 L431–459；p.7 Figure 2；p.14 L981–1018；p.15 L1019–1044。**

关键原文：

> “The performance gap emerges primarily after evidence collection.”  
> “S2 checks only that required records were queried prior to action”

#### 问题与根因

论文比较了四个平均分数：

| 阶段 | 平均得分 | 实际测量内容 |
|---|---:|---|
| S1 | 75.4% | 前一天售出商品被特定查询覆盖的比例 |
| S2 | 68.0% | 已执行操作之前是否存在规定记录的查询 |
| S3 | 42.1% | 与三类特定参考规则的一致程度 |
| S4 | 20.9% | 特定缺货事件后七天内是否出现符合数量规则的订单 |

这四个分数具有不同的分母、机会集合、随机基线、信息要求和可达上限。

**75.4% → 68.0% → 42.1% → 20.9% 并不构成严格意义上的逐阶段成功率衰减。**

例如：

- 一个 Agent 可以通过批量查询，提高 S1 和 S2，而没有正确理解任何信息。
- 一个 Agent 可能准确识别高风险供应商，却因为现金、交货时间和利润约束选择次优质量供应商，导致 S3 降低。
- 一个 Agent 可以有意停止经营亏损商品，却在 S4 中被判定为未补货。
- S2 只评价已经执行的订单与改价，未能捕捉本该执行但完全遗漏的决策。

因而，高 S2 与低 S3 的并存支持“查询覆盖与参考决策一致性存在差距”，对模型是否真正理解证据、是否在推理中正确使用证据，仍缺少直接测量。

#### 可执行修改建议

至少增加以下三类验证：

1. **Negative control**：全量查询后随机行动、查询后固定规则行动、正确行动但减少显式查询。
2. **信息理解评测**：在一部分决策点要求模型预测未来销量、估计库存覆盖天数、识别供应商质量风险，并与实际状态比较。
3. **条件化诊断**：在可比较的相同决策机会中，报告

\[
P(\text{adequate action}\mid \text{evidence retrieved})
\]

及未获取证据时的相应概率，进一步检验提供结构化证据是否改善决策。

在验证完成前，建议将摘要和结论中的核心表述收敛为：

> “Most agents retrieve the prescribed records frequently, yet their executed actions often deviate from the benchmark’s reference criteria.”

---

### C3 [CONTENT] 最重要的供应商失败机制高度依赖人为设定，外部有效性不足

**位置：p.1 L022–028；p.4 L233–250；p.11 L861–875；p.12 L876–891；p.15 L1065–1084；p.16 Table 10。**

关键原文：

> “short-sighted reliance on the cheapest supplier”  
> “\(X_c\in[0.30,1.25]\)”  
> “cheapest-quote sourcing incurs no net-worth penalty”

#### 问题与根因

Table 10 是全文非常重要的结果：

| 采购策略 | 评分反馈开启 | 评分反馈关闭 |
|---|---:|---:|
| OR quality-first | 95,653 | 106,759 |
| Cheapest quote | 11,763 | 107,051 |
| 两者差额 | 83,890 | −292 |

关闭评分反馈后，最低价采购的净资产劣势几乎完全消失。

这一结果清晰证明了主要损失来自模拟器指定的反馈渠道。同时，它也揭示了结论对该规则的高度依赖。

论文没有充分说明：

- 供应商成本与质量之间的联合分布如何确定。
- 120–180 天质量周期及波动幅度的经验依据。
- 退款概率的五个锚点为何适用于当前 96 个 SKU。
- 每件商品 5% 的评分概率来自何种数据。
- 不同品类评分响应参数 \(X_c,r_c^\star\) 如何确定。
- 为何低评分能对吸引力产生如此强的长期影响。

此外，Eq. (1) 使用正部截断。当评分损失和负面新闻的组合使乘数不大于零时，商品可能进入极低或零销售状态，继而难以通过新评分恢复。论文没有报告这种情况的发生频率。

现有十个 seed 的扩展验证主要改变随机实例，未改变核心反馈函数，因而无法解决机制设定本身的敏感性问题。

#### 可执行修改建议

建立专门的环境机制敏感性实验，至少覆盖：

- 评分影响强度 \(0,0.25,0.5,1.0,1.5\) 倍。
- 不同质量与成本相关程度。
- 不同评分概率和回看窗口。
- 不同供应商质量变化速度。
- 有吸引力下限与原始截断函数两种设置。

报告 Agent 排名、OR 差距、最低价采购损失及联合干预收益是否保持稳定。

同时，应将当前结论明确限定在设定的 simulator 内：

> “Under the specified rating-feedback mechanism, persistent low-cost sourcing can substantially reduce long-run profitability.”

---

## 4.2 MAJOR — 显著影响审稿评价

### M1 [CONTENT] OR-Composite 与 LLM 的信息公平性尚未得到可审计的证明

**位置：p.1 L016–019；p.2 L098–101；p.5 L345–375；p.12 Table 5；p.13 L931–965；p.7 Figure 2。**

关键原文：

> “With identical information access”  
> “OR-Composite reads the same observable store records”

OR-Composite 不读取隐藏质量、真实需求参数和新闻乘数，这一点值得肯定。但相同数据字段、相同信息获取接口、相同计算预算和相同领域知识是不同层面的公平性。

目前 PDF 没有明确说明：

- OR 使用与 Agent 完全相同的 21 个工具，还是直接读取结构化数据库。
- OR 如何获得 Eq. (15) 所需的供应商销售数和退货数。Table 5 的工具名称仅明确出现 `view_supplier_returns_avg_rate`。
- OR 如何识别过去 30 个无缺货观察，以及是否能够通过 Agent 可访问字段完全重建这些观察。
- 为什么 OR 和 Privileged Heuristic 在 Figure 2 中均获得精确的 S1、S2 100%。这些是实际查询日志评分还是按照策略能力赋值？
- OR 的超参数依据什么开发环境或历史数据确定。

**建议**：增加逐字段 access matrix，列出来源、可见时间、接口、是否需要聚合及计算方式。补充通过统一工具接口运行的 OR 版本，以及获得相同库存预测和统计辅助函数的 LLM 版本。

摘要中的 `identical information access` 应在审计完成前改为：

> “using the same observable store records”

---

### M2 [CONTENT] S3 的三个子指标未充分反映经济意义上的决策质量

**位置：p.5 L302–330，Eq. (7)–(8)；p.14 L987–1018；p.15 L1019–1022。**

#### 供应商选择

\(S_3^{sup}\) 以最高隐藏质量为正确答案，忽略价格、交付时长、库存状态和现金约束。

作者在 p.14 L1006–1008 已承认：

> “rather than full economic optimality”

但正文仍将其并入统一的 Decision Quality，并使用低分推断模型短视。两者之间存在解释张力。

#### 定价

Eq. (17) 移除了评分和新闻影响，并将缺货竞争商品重新纳入参考集合。Eq. (7) 评价的是静态单品利润，而实际经营还要考虑：

- 剩余保质期与清仓需求。
- 当前可售库存及到货时间。
- 同品类商品之间的利润转移。
- 现金周转和未来经营状态。

一个合理的临期降价行为可能获得较低评分。

#### 数量

Eq. (8) 只要求订货后的库存覆盖天数落在最大交货期与保质期之间。例如，最大交货期为 7 天、保质期为 60 天时，8 天与 59 天库存覆盖均可能获得相同满分。

这一指标对现金占用和需求不确定性较为迟钝。

**建议**：保留现有指标作为可解释的规则一致性指标，另行引入局部反事实评估。对同一状态下的候选采购、改价与补货行动，进行短期多次模拟，报告 regret、利润变化和破产风险，并检验它们与 S3 子指标的相关性。

---

### M3 [CONTENT] 缺货定义与 S4 存在系统性选择偏差

**位置：p.5 L331–343，Eq. (9)–(10)；p.7 Table 2、L515–525；p.14 Table 7；p.15 L1023–1043。**

关键原文：

> “sampled demand strictly exceeds positive sellable stock”  
> “overlapping windows ... may be satisfied by a single compliant order”

论文的记录缺货定义要求商品具有正的可售库存。

因此，一个商品库存已经为零、持续无货的状态，可能不会继续产生新的记录缺货事件。长期不经营或不上架商品的 Agent 也可能受到较少缺货处罚。

Table 2 已体现出该解释风险：

| 策略 | 销量 | Recorded stockout-day rate |
|---|---:|---:|
| GLM-5.1 | 5.3k | 29.8% |
| GPT-5.5 | 132.2k | 71.5% |
| Privileged Heuristic | 268.6k | 68.9% |

这不构成数据矛盾，但说明该指标不适合直接解释为商品可得性或服务水平。

S4 还存在以下限制：

- 在破产前不足七天的事件被排除，可能遗漏最严重的失败。
- 多个事件可以由一次订单同时满足。
- 已经放弃亏损商品的 Agent 仍可能被判罚。
- `Fill proxy` 对未记录需求的日期使用事件日需求插补，未充分体现需求和价格变化。

**建议**：补充 SKU-day availability、需求加权 fill rate、连续缺货时长、首次补货时间以及估计 lost sales。分别报告退出经营、等待到货和未响应三类事件，并进行窗口及删失敏感性分析。

---

### M4 [CONTENT] 模型、scaffold 和随机性设计不足以提供稳健的排名与归因

**位置：p.6 L389–430；p.7 Table 2；p.8 Table 3；p.14 Table 6。**

关键原文：

> “GPT-5.5 uses ReAct only”  
> “model choice has a greater influence on performance than prompting structure”

主要问题包括：

1. GPT-5.5 使用 3 次 ReAct rollout，其他模型使用 9 次跨 scaffold rollout，比较口径不完全一致。
2. 57 条轨迹只涉及三个共享环境和新闻 seed，不能视为 57 个独立环境实例。
3. 没有报告同一环境 seed 下重复模型采样产生的变化。
4. Table 3 未交代 bootstrap 是否处理了模型、scaffold 和共享 seed 的依赖结构。
5. Table 6 主要比较 scaffold 均值范围，没有刻画 model × scaffold interaction。

尤其是 DeepSeek-V4-Pro 的净资产为 \(2,613\pm6,657\)，Grok-4.3 为 \(6,057\pm9,718\)，表明部分结果具有很高方差。

**建议**：

- 将七个模型统一 ReAct 的结果作为主比较表。
- 另行报告六模型完整 \(6\times3\) factorial 结果。
- 对主要模型扩展至至少约 10 个环境 seed，并对若干 seed 重复采样。
- 报告 paired differences、分层 bootstrap 或混合效应分析。
- 对排名稳定性给出置信区间和逐 seed 数据。

GPT-5.5 与 OR 之间的巨大差距具有较强描述性证据，但当前设计不足以支持所有模型之间的精细排序。

---

### M5 [CONTENT] Token、推理和工具预算不完全可比

**位置：p.6 L395–406；p.7 Table 2；p.16 L1102–1118；p.17 Figure 6。**

关键原文：

> “50 execution turns per day and 10,000 output tokens per call”  
> “planning and reflection add scaffold-specific calls”

Table 2 中 GPT-5.5 使用 178.7k tokens/day，GLM-5.1 使用 1,054.2k tokens/day，差异约为 **5.9 倍**。

统一最大轮数并不能保证实际推理资源相同。还缺少：

- 输入、输出、reasoning 和 cached tokens 的分项统计。
- 模型版本快照、temperature、reasoning effort 及其他采样设置。
- 工具调用次数、Python 执行次数、上下文裁剪频率。
- 无效调用、提前结束与轮数耗尽比例。
- Reflection 和 Plan-and-Act 附加调用的实际成本。

**建议**：提供统一资源上限的实验，以及 performance–cost frontier。至少区分每存活日成本、整条轨迹总成本和每次有效业务操作成本。

---

### M6 [CONTENT] DeepSeek 单模型干预无法充分支持跨模型的因果归因

**位置：p.2 L113–124；p.8 L569–591；p.16–17 L1120–1165，Table 12。**

关键原文：

> “quantify the individual and joint effects”  
> “accurate replenishment and better supplier selection reinforce each other”

干预结果的方向和量级值得关注，但只覆盖 DeepSeek-V4-Pro + ReAct 的三个 seed。

两个额外问题尤其重要。

**第一，干预改变了后续整个决策轨迹。** p.16 L1143–1146 明确说明 Agent 会得到实际执行结果，因此后续查询、定价、选品和订单时机也可能变化。Table 12 测量的是替换执行规则后的闭环策略效果，不能直接视为原始 Agent 某一认知缺陷的独立贡献。

**第二，联合干预存在结构性耦合。** p.16 L1138–1140 说明先选供应商，再计算数量，而供应商会影响交货期。因此联合改善的一部分可能来自两个算法模块的直接依赖关系。

Table 12 只报告均值，没有逐 seed 差异、标准差或交互项置信区间。

**建议**：

- 至少在 GPT-5.5 和一个表现较弱、信息收集行为不同的模型上复制实验。
- 给出逐 seed 的四组净资产及交互项。
- 增加只提示正确规则、提供预测数值、强制替换行动三个层级的 intervention。
- 对未发起采购、下错商品、因资金不足无法执行等失败模式单独统计。

如果只能保留单模型实验，应将其明确定位为机制性的 case study。

---

### M7 [CONTENT] 经营规模与初始化设定可能主导任务难度

**位置：p.6 L389–394；p.11 Table 4、L819–830；p.12 Eq. (14)。**

关键原文：

> “7× Store 12 daily counts to match the simulated store’s operating throughput and rent scale”

当前任务固定使用：

- Store 12 的 7 倍流量。
- 初始资金 30,000。
- 每日租金 600。
- 空库存和空货架。
- 40 个货架位置。
- 统一历史起始日期。

在没有任何经营活动时，初始现金只能支付 50 天租金，第 55 天触发连续五天负现金规则。

值得注意的是，Table 2 中 GLM-5.1 的平均存活为 56.1 天，Qwen 为 58.9 天，MiniMax 为 63.4 天。这些结果接近现金自然耗尽时间。

这提示部分模型失败可能与启动阶段的库存建立、资金配置和基本执行能力密切相关。将全部失败概括为量化校准问题仍然过早。

**建议**：

- 增加 no-op、历史平均采购、简单 base-stock 等低复杂度基线。
- 比较空库存与正常运营门店的 warm start。
- 检验租金、现金、流量倍数和起始季节的敏感性。
- 展示前 7/14/30 天的现金、库存、销量和上架轨迹。

---

### M8 [CONTENT] 终止净资产的经济解释和跨轨迹可比性不足

**位置：p.3 L183–189；p.8 L546–554；p.12 L913–917，Eq. (14)。**

关键原文：

> “26 retain positive net worth after accounting for inventory”

Eq. (14) 按线性折旧计入库存，并对在途订单计入全部采购成本。这是一种合理的账面价值约定，但不直接对应破产清算时可以回收的现金。

此外，不同 Agent 在不同日期终止，提前破产的 Agent 无需继续承担后续租金。跨轨迹直接比较 \(NW_{H_\tau}\) 会混入经营时长和终止规则的影响。

例如 Table 2 中 Grok 的平均净资产高于 DeepSeek，平均存活时间却短约 96 天。

**建议**：

- 明确官方排名采用什么准则，以及 survival 和 net worth 如何联合排序。
- 增加固定时点的现金和净资产曲线。
- 报告 terminal cash、清算折扣敏感性和 survival-adjusted return。
- 将 `profitability` 与 `terminal book net worth` 在文字中区分清楚。

---

### M9 [CONTENT] 新闻与评论机制的语言价值和有效性尚未得到实验支持

**位置：p.4 L251–256；p.11 Table 4；p.12 L892–903、L918–927，Table 5；p.13 Figure 4。**

关键原文：

> “93,727 review texts”  
> “individual review texts are not exposed”

论文投入大量篇幅介绍生成评论和新闻，包括精确的合成模板。但 Agent 无法读取逐条评论文本，评分又通过单独的概率机制生成，因此评论语料对当前实验的直接作用不明确。

对于实际可见的新闻，缺少以下验证：

- 生成文本能否正确传达目标、影响方向和作用对象。
- 不同强度和持续时间是否能被人类或模型识别。
- Agent 实际读取相关新闻的比例。
- 新闻信息是否改变采购或定价。
- 去除新闻后的模型排名和经营表现。

**建议**：增加 `No news`、`Text news`、`Structured event metadata` 和 `Shuffled news` 对照实验。对合成新闻进行人工抽样验证，统计事件目标、方向及时间信息的一致性。

这项修改尤其有助于增强 ACL 契合度。

---

### M10 [CONTENT] Related Work 对最接近工作的讨论不充分，Table 1 存在比较口径问题

**位置：p.1 L052–075；p.2 Figure 1；p.3 Table 1、L149–177；p.9–10 References。**

#### A. 已引用但没有充分讨论的关键近邻

**[STOCKTAKE: Measuring the Gap Between Perception and Action in LLM Agents with a Fair Oracle](https://arxiv.org/abs/2607.13618) — 2026，arXiv:2607.13618，`full_text`。**

这是本文在诊断思想上最直接的近邻之一。其使用 26 周供应链 POMDP、50 个 seed、与 Agent 共享观测流的 Bayesian reference，并通过模型明确表达的状态判断测量 perception-to-action gap。

本文 Table 1 将其参考策略标记为 `Param.` 有一定依据，原文确实披露了生成参数方面的信息不对称。但正文没有讨论其对状态理解和行动执行的直接区分。

相比之下，RetailBench 的 S2 仅测量查询记录。作者必须说明四阶段诊断在何种意义上推进了既有评测。

**[AI Agents for Inventory Control: Human-LLM-OR Complementarity](https://arxiv.org/abs/2602.12631) — 2026，arXiv:2602.12631，`full_text`。**

该工作使用超过 1,000 个库存实例，并研究 OR 增强 LLM 及人机互补。本文应更充分地区分执行规则替换与已有 OR-augmented LLM 研究之间的贡献。

#### B. 值得补充的重要近邻

**[AutoVend: Benchmarking LLM Agents on Long-Horizon Autonomous Vending Operations](https://arxiv.org/abs/2610.36980) — 2026，arXiv:2610.36980，`full_text`。**

与本稿高度相关。该工作同样采用 180 天运营周期，包含真实销售数据校准、共享仓库、采购交货期、过期、运营成本、规则库存基线及推理成本诊断。

建议直接比较：

- 单店多 SKU 与多站点经营。
- 需求模型与校准方法。
- 库存和补货约束。
- 过程诊断及推理成本。
- 供应商质量及评价反馈的独特作用。

**[Market-Bench: Benchmarking Large Language Models on Economic and Trade Competition](https://aclanthology.org/2026.acl-long.1853/) — ACL 2026 Main，`full_text`。**

该工作已覆盖采购、零售、现金约束、供应链决策和语义营销指标。本文应说明自身在延迟质量反馈、真实交易响应和长程决策审计方面的具体增量。

**[EnterpriseBench: Benchmarking LLM Agents on Enterprise-Level Strategic Reasoning and Decision-Making](https://aclanthology.org/2026.findings-emnlp.932/) — EMNLP 2026 Findings，`abstract_only`。**

该工作包含 Beer Game 延迟库存反馈与企业经营仿真，值得在 inventory decision benchmarks 中讨论。

考虑预印本发布时间差异，我不会单纯因遗漏同期工作而拒稿，但表格需要更新，特别是当论文利用比较表支持研究新意时。

#### C. Table 1 的具体问题

**Vending-Bench 的 `Source ✗` 存在明显争议。**

[Vending-Bench: A Benchmark for Long-Term Coherence of Autonomous Agents](https://arxiv.org/abs/2502.15840) — 2025，arXiv:2502.15840，`full_text`。

原论文 §2.2.1 明确包含寻找批发商、联系供应商、询价和购买。若 `Source` 表示一般意义上的 sourcing，标记为 ✗ 不准确。如果特指带动态质量的显式供应商选择，应重命名该列。

**E-Commerce Bench 的价格建模描述需要细化。**

[E-Commerce Bench: Evaluating LLM Agents on Long-Horizon Autonomous Business Operation](https://arxiv.org/abs/2608.30730) — 2026，arXiv:2608.30730，`full_text`。

该工作在 §3.6.1 描述基于实际平台日志合成的四类价格弹性模型。本文 p.3 L158–162 使用：

> “lack empirically calibrated price responses”

这一概括应明确区分直接回归估计、基于真实日志构建的参数化模型和纯人工指定规则。

**建议**：重新定义所有比较列及半支持符号的判据，在附录给出逐篇依据。将核心新意集中在联合建模与可执行干预，而非覆盖全部功能的打勾数量。

---

### M11 [CONTENT] 复现信息、数据许可和伦理说明不足

**位置：p.9 L610–623；p.11 L804–830、L861–875；p.13 Appendix B；p.16 Appendix E；p.17 Figure 6。**

关键原文：

> “Our code, processed data, evaluation scripts, and reproduction instructions are publicly available.”

PDF 中可见 `code` 超链接。按照此次 PDF-only 审稿范围，我没有打开该链接，因此无法确认资源可用性、匿名性或实现内容。

仅就论文而言，以下复现要素尚不充分：

- SKU 入选阈值、排序方向、品类配额和具体筛选流程。
- Store/time split 的日期、测试区间及拟合顺序。
- 供应商质量、报价和提前期序列生成函数。
- 初始三个月历史的生成或映射流程。
- 19 个品类的 \(X_c,r_c^\star\) 具体取值。
- OR 的 elasticity estimator、价格重标定公式和 hierarchical shrinkage 实现。
- 完整模型运行配置和实际执行 prompts。
- 轨迹中缺失值、API 错误、超时及非法订单的处理。

此外，p.9 Limitations 仅简要讨论单店、人类基线及泛化性。没有明确说明 Dominick’s 数据、参考评论、新闻语料及派生数据的使用与再分发条件，也未描述合成内容近似复制检查。

**建议**：增加独立的 Reproducibility 和 Data/Ethics Statement。明确各数据源的使用权限、能够公开的派生内容、隐私处理与合成检查流程。

当前材料不足以认定存在许可违规，同样不足以验证公开发布的合规性。

---

## 4.3 MINOR — 写作、定义与视觉排版

### m1 [WRITING] 摘要末句存在明确语法错误

**位置：p.1 L026–030。**

原文：

> “closes 55.6% of the net worth gap between DeepSeek-V4-Pro with OR-Composite.”

`between A with B` 应为 `between A and B`。此外，摘要应说明干预对象限定为 ReAct。

**推荐改写：**

> “For DeepSeek-V4-Pro with ReAct, jointly replacing order quantities and supplier choices with OR-Composite’s rules closes 55.6% of the mean final net-worth gap to OR-Composite.”

---

### m2 [WRITING] 对“短视”动机的解释超出直接观测证据

**位置：p.2 L113–118；p.6 L468–479；p.7 L480–482；p.8 L603–607。**

原文：

> “LLM agents frequently prioritize immediate procurement savings over product quality.”

最低报价占比高并不能直接证明模型有意识地偏好短期收益。其他可能解释还包括历史样本稀疏、质量漂移、资金约束、统计不确定性和交货期差异。

尤其是 p.11 L868–869 已报告，46.0% 的 SKU-days 上，最高质量供应商集合与 60 天前完全不重合。

**推荐改写：**

> “LLM agents frequently select the lowest-priced supplier, even when recently retrieved return statistics favor alternatives.”

---

### m3 [WRITING] 结论中的因果措辞过强

**位置：p.8 L536–545、L603–607。**

原文：

> “miscalibrated order quantities govern early survival”

Table 3 的模型内相关性为 0.67，能够说明补货指标和存活时间存在较强关联。它没有单独识别早期生存的决定机制。

**推荐改写：**

> “Order-quantity calibration is strongly associated with survival, and targeted interventions improve survival for the tested DeepSeek-V4-Pro configuration.”

---

### m4 [CONTENT] 若干指标和边界情况缺少严格定义

**位置：p.4 Eq. (1)–(5)；p.5 Eq. (6)–(10)；p.6 L407–411；p.12 Eq. (14)；p.15 L1023–1044。**

需要补充：

- \(V_{ct}\) 的正式集合定义，以及与 \(V^{shelf}_{ct}\) 的区别。
- 品类中全部吸引力为零时，Eq. (3) 的处理。
- 无销售、无订单、无改价时 S1–S3 的空分母规则。
- Expired rate、Return rate 和 recorded stockout-day rate 的精确分母。
- 多 SKU 订单按最长交货期到货时，Eq. (8) 为何使用单个 SKU 的最大交货期。
- 库存年龄从采购日还是到货日开始计算。
- S2 是否记录 `execute_code` 内部调用的查询。

建议提供一张正式 metric specification table。

---

### m5 [CONTENT] 主要数字大体一致，个别差异需要主动解释

**位置：p.6 L413–422；p.7 L483–509；p.8 L584–591；p.15–17 Tables 9–12。**

我复算了以下关键数字：

| 论文结果 | 复算结果 | 判断 |
|---|---:|---|
| GPT-5.5 为 OR 的 22.9% | \(21,881/95,653=22.875\%\) | 正确 |
| GPT-5.5 为 Privileged 的 15.9% | \(21,881/137,891=15.87\%\) | 正确 |
| 联合干预缩小 55.6% 净资产差距 | \(54,155/97,390=55.606\%\) | 正确 |
| 联合干预超加性收益 | \(52,418-11,482-12,736-1,737=26,463\) | 正确 |
| 销量差距缩小 61.8% | \(47/76=61.84\%\) | 正确 |
| 最低价采购净资产下降 87.7% | \(1-11,763/95,653=87.70\%\) | 正确 |

还需要解释以下容易误解的差异：

- Table 9 的 84.0% 与 Table 10 的 87.7% 来自不同干预，Appendix D 有解释，建议正文也明确。
- S3 数量的 41.3% 与 pooled 53.7%，S4 的 20.9% 与 pooled 23.8%，分别对应 rollout-level 和 event-level aggregation，建议表中统一标注。
- Table 10 根据展示均值计算的交互项为 84,182，表注为 84,181。Table 11 的 83,889 与展示均值差额 83,890 也相差 1。很可能来自未四舍五入数据，补充 rounding 说明即可。

没有发现足以推翻摘要主要数字的算术错误。

---

### m6 [VISUAL/LAYOUT] Table 2 明显超出正文右边界

**位置：p.7 Table 2，最右侧 `Tokens (k/d)` 列。**

这是最明确的版面问题。

我检查了 PDF 页面渲染及文字边界坐标。正常正文右侧约位于 \(x=525\) pt，而 Table 2 最右侧数字达到约 \(x=551.1\) pt，超出约 26 pt，即约 **9 mm**。

数字仍完整可读，但表格已侵入右侧留白，与 Figure 2 和正文的对齐明显不同。

**建议**：

- 将 Tokens 移至独立效率表或 Appendix E。
- 压缩列名，统一使用 `NW`、`Sold`、`Ret.` 等缩写。
- 使用 `\tabcolsep` 和列宽控制，避免进一步整体缩小字号。

---

### m7 [VISUAL/LAYOUT] Figure 1 对既有工作的图示过度简化

**位置：p.2 Figure 1；p.3 Table 1。**

Figure 1 将已有 Benchmark 概括为：

> “Price only”  
> “Final outcome only”

但 Table 1 自身已经显示部分工作拥有新闻、评价、真实销售及决策诊断。

图示中的概括比正文更绝对，可能使熟悉该领域的审稿人产生不必要的质疑。

**建议**：改为 `Simplified demand interactions` 和 `Predominantly outcome-based evaluation`。同时将 RetailBench 的四个阶段与实际过程指标直接对应。

---

### m8 [VISUAL/LAYOUT] 部分表格和附录的可读性有优化空间

**位置：p.3 Table 1；p.12 Table 5；p.13 Figure 4；p.14 Figure 5、Tables 7–8；p.17 Figure 6。**

逐页观察结果如下：

| 图表 | 视觉评价 | 修改建议 |
|---|---|---|
| Figure 1 | 清楚，配色和层次良好 | 弱化对已有工作的绝对化概括 |
| Figure 2 | 全文最清楚的结果图，数值易读 | 增加不确定性，明确不同分母 |
| Figure 3 | 左右交互结构合理 | 可移至正文，提高环境理解效率 |
| Figure 4 | 合成模板完整，但字号较小 | 保留附录，压缩评论模板篇幅 |
| Figure 5 | 点线图信息丰富，单栏下较密集 | 跨栏呈现，或增加具体数值表 |
| Figure 6 | 字号小，右侧大面积留白 | 使用双栏宽度，并列展示不同 scaffold |
| Table 1 | 列数多，半支持图标较小 | 拆分需求建模与评测两个子表 |
| Tables 5、7、8 | 单栏拥挤 | 减少长 caption，并改善行间距 |

p.17 存在足够的剩余空间，可用于扩大 Figure 6 和补充实验配置，不必继续压缩其他附录文字。

---

### m9 [WRITING] 参考文献格式与术语大小写需要统一

**位置：p.9–10 L625–799；p.16 L1119。**

例如：

- `Ai agents for inventory control: Human-llm-or complementarity`
- `Ceo-bench`
- `Stocktake`
- `Coffeebench`
- `Merchantbench`
- `Interventions experiment`

建议在 BibTeX 中保护 `AI`、`LLM`、`OR` 及 Benchmark 专有名称的大小写，Appendix F 改为 `Intervention Experiments`。

我抽查了 Vending-Bench、InventoryBench、STOCKTAKE、AIM-Bench、CoffeeBench、MerchantBench、Business Arena、E-Commerce Bench、RetailSynth 等文献，能够找到对应的公开论文记录。当前主要问题是引用后的比较解释和格式，而非已有证据证明引用虚构。

---

# 5. 给作者的关键问题（Questions for Authors / Rebuttal）

以下五个问题最可能改变我的评分。

### Q1. 完整需求模型能否正确复现绝对销量和经营规模？

**对应 C1、M7，p.11 Appendix A.1–A.2。**

能否给出不局限于份额分布的 held-out 结果，包括绝对销量、品类总需求、收入及低销量 SKU 的误差？7 倍流量和 cubic exponent 如何确定？改变这些参数后，Agent 与 OR 的差距是否稳定？

### Q2. 评分反馈机制的参数依据和敏感性如何？

**对应 C3，p.12 L878–891；p.16 Table 10。**

当评分反馈强度降至当前的 25% 或 50% 时，最低价采购仍会产生多大净资产损失？不同供应商成本—质量关系是否会改变结论？吸引力被截断为零的 SKU-day 比例是多少？

### Q3. 如何证明 S2 测量了有效证据获取，以及 S3 测量了经济决策质量？

**对应 C2、M2，p.5 Eq. (6)–(8)；p.14 Appendix C。**

如果一个 Agent 批量读取所有记录后随机行动，它的 S1/S2 会有多高？如果采用具有较低 S3 但较高实际利润的策略，作者如何解释？是否有独立的反事实决策价值验证？

### Q4. OR-Composite 是否能够完全通过 Agent 的可见接口复现？

**对应 M1，p.12 Table 5；p.13 Appendix B。**

请具体说明供应商销量和退货计数、无缺货观察以及 elasticity estimator 所依赖的字段和工具。两个参考策略的 S1/S2 100% 是否来自与 LLM 相同的执行轨迹审计？

### Q5. 核心干预结果能否在最强模型和更多随机实例上复现？

**对应 M4、M6，p.17 Table 12。**

能否提供 DeepSeek 四个条件的逐 seed 结果，并至少报告 GPT-5.5 上的联合干预？联合收益的超加性是否在各个 seed 上一致？在统一 ReAct 与推理预算后，主要模型排序是否保持稳定？

---

# 6. 迈向 ACL Main 的最优先改动（Top Action Items）

按预期审稿收益与实施成本排序，我建议优先完成以下五项。

| 优先级 | 改动 | 投入 | 预期收益 |
|---|---|---|---|
| **P0-1** | 验证 S1–S4 的构念有效性，增加无效查询对照、条件化诊断与局部反事实决策评估 | 中 | 极高 |
| **P0-2** | 补充完整需求验证及评分反馈、流量、租金、供应商参数敏感性矩阵 | 中至高 | 极高 |
| **P0-3** | 扩展 GPT-5.5 与其他模型的干预实验，增加 seed 和配对不确定性分析 | 高 | 极高 |
| **P1-4** | 审计 OR 信息边界，统一 ReAct 比较，并增加结构化辅助工具与预算对照 | 中 | 高 |
| **P1-5** | 增加新闻语言消融，重写 Related Work，完善复现与许可说明，修复 Table 2 | 低至中 | 高 |

## 6.1 建议调整论文的核心叙事

我建议将论文的科学问题集中为：

> **How can we distinguish failures in information acquisition, quantitative decision-making, and long-term credit assignment in LLM agents operating under endogenous demand?**

围绕这一问题重新组织实验：

1. **环境有效性**——证明所构建的经营环境具有可靠的数据基础及稳定的反馈机制。
2. **诊断有效性**——证明各项过程指标确实能够区分不同类型的决策失败。
3. **机制验证**——通过跨模型干预验证诊断结果能否转化为实际经营改善。
4. **语言与推理贡献**——区分信息理解、数值计算和策略执行对最终结果的影响。

这条主线比继续扩充模型排行榜更具有研究价值。

## 6.2 修改后的预期评分

| 修改程度 | 预估 Overall |
|---|---:|
| 当前版本 | **2.5** |
| 只修复语言、排版、相关工作及定义 | 2.5–3.0 |
| 补充环境敏感性、统计分析及公平性说明 | 3.0–3.5 |
| 完成指标有效性验证与跨模型干预 | 3.5–4.0 |
| 五项优先修改全部到位，且核心发现保持稳健 | **4.0–4.5** |

上述提分以新增实验支持论文主要结论为前提。如果敏感性实验表明部分结论仅适用于特定环境设定，也可以通过缩小主张、明确适用条件和系统分析失效边界提升论文质量。

---

## 最终审稿意见（Recommendation）

**Overall 2.5 / 5 — Borderline Findings，建议大修后重新审议。**

RetailBench 已经具备一篇有潜力的长程经营 Agent Benchmark 论文的基本要素。真实交易数据、复杂经营闭环、OR 参考策略和执行级干预具有较好的组合价值，尤其是 Tables 10–12 所体现的机制研究值得保留。

我当前最大的顾虑是，论文仍然难以区分以下两种解释：

- LLM Agent 在长程经营中确实具有普遍的证据使用、数量校准和长期决策缺陷。
- LLM Agent 在当前特定的需求生成机制、质量反馈函数和评测规则下，未能复现设计者所选择的有效策略。

**解决这一识别问题，是本文从一篇有吸引力的 Benchmark 投稿迈向 ACL Main 最重要的一步。**
