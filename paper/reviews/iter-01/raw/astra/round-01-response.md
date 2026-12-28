# RetailBench 独立审稿报告

**Reviewer**：Codex 6.3 Astra  
**Round**：`iter-01`，首轮全面审稿  
**Venue**：ACL Rolling Review，Long Paper，Benchmark / Environments & Evaluation

## 一、总体评价

| 评分维度 | 当前评分 | ACL Main 目标 |
|---|---:|---:|
| Soundness | 2.5 / 5 | 4 |
| Excitement | 3.5 / 5 | 4 |
| Presentation | 3 / 5 | 4 |
| Reproducibility | 2.5 / 5 | 4 |
| **Overall** | **2.5 / 5** | **4** |
| Confidence | 4 / 5 | — |

**当前档位为 Borderline Findings，收敛状态为 `NEEDS_REVISION`。**

RetailBench 研究了一个有价值的问题。长期经营任务中的失败，究竟发生在信息获取、决策制定，还是后续纠错阶段？这比单独报告 Agent 能否经营一家商店更有研究价值。

本文已经具备一篇有竞争力的 Benchmark 论文的基本构件，包括真实交易数据拟合、具有延迟反馈的模拟环境、可执行的参考策略、细粒度轨迹指标，以及针对供应商选择和补货策略的干预实验。特别是 Appendix D 中关闭 rating-to-demand channel 的实验，有潜力成为全文最有解释力的科学发现。

目前影响录用的核心问题有三个。

1. **四阶段指标尚不能支撑全文最重要的诊断结论。** 四个分数使用不同分母、不同难度的判据和不同信息集合，分数逐级降低不能证明信息向决策的转化失败。
2. **LLM 轨迹上的相关性与 OR-Composite 上的干预结果被合并为同一个因果结论。** 现有证据能够分别支持行为描述和模拟器机制分析，尚不足以确定 LLM 破产的原因。
3. **环境的交易数据拟合与实际经营实验之间仍有显著距离。** 特别是模拟销量仅达到真实销量的 42%–45%，正式实验又使用七倍客流，直接影响租金压力、库存周转和生存难度。

本轮我检查了审稿包中的 `paper.txt`、全部章节和表格 LaTeX 源码，并核对了公开论文全文。遵守只读和双盲约束，没有访问匿名代码链接、作者项目或审稿包外的本地文件。图表审查依据编译稿的文字层与 LaTeX 排版信息，未对配图 PDF 进行额外图像渲染，因此涉及字号、颜色和实际视觉重叠的判断保留这一限制。

未发现 `\tbd{}` 或其他待填实验结果占位符。

---

# 二、值得保留的贡献

### 1. 联合经营环境具有明确的研究价值

`tex/sections/environment_construction.tex:L14-104`

本文把价格、同品类需求竞争、库存、供应商动态质量、退款、评分和后续需求连接起来。这个组合允许研究单个决策如何通过库存和顾客反馈影响数周后的经营结果。

例如，低价采购可能提高即时现金余额，同时通过商品质量降低未来销售。这种跨时间的权衡适合检验长期 Agent 能力。

### 2. 将普通参考策略与特权参考策略分开是正确方向

`tex/sections/appendix_b.tex:L4-133`

OR-Composite 使用历史退货信息、需求估计和补货规则，privileged heuristic 可以读取当前隐藏质量。二者能够帮助研究者区分可观测信息条件下的经营表现和额外状态信息所能带来的收益。

目前需要进一步证明信息公平性，并控制两者同时改变的策略组件。

### 3. Rating feedback 消融比主文强调的相关性更有说服力

`tex/sections/appendix_d.tex:L68-107,L168-198`

在 OR-Composite 中开启评分反馈时，质量优先策略的净资产为 94,333，最低报价策略为 10,334。关闭该反馈后，两者分别为 106,177 和 108,008。

这个实验提供了明确的机制对照。十个环境种子的扩展结果也增强了证据。

建议把这一结果提升到正文核心位置，减少对其他未经干预验证的因果解释的依赖。

---

# 三、相关工作与新意核查

## 3.1 最接近的已有工作

以下文献均已打开论文全文并阅读有关环境、方法、指标或实验的段落。

| 工作 | 已经覆盖的内容 | RetailBench 的实际增量 |
|---|---|---|
| [AI Agents for Inventory Control: Human-LLM-OR Complementarity](https://arxiv.org/pdf/2602.12631)，arXiv 2026，首次公开 2026-02-13 | 多周期库存控制、真实与合成需求、OR 对照、LLM 与 OR 分工实验 | 多 SKU、内生价格需求、供应商质量、现金生存和易腐库存的联合控制 |
| [CoffeeBench: Benchmarking Long-Horizon LLM Agents in Heterogeneous Multi-Agent Economies](https://arxiv.org/pdf/2606.16613)，arXiv 2026，首次公开 2026-06-15 | 易腐库存、供应差异、价格弹性、天气事件、顾客忠诚度、经营约束和规则策略 | 同一商店内部的商品需求交互、交易拟合的价格响应、批次质量和评分反馈 |
| [STOCKTAKE: Measuring the Gap Between Perception and Action in LLM Agents with a Fair Oracle](https://arxiv.org/pdf/2607.13618)，arXiv 2026，首次公开 2026-07-15 | 隐状态库存控制、可观测证据、诊断与行动的区分、Bayes-filter reference、正确诊断条件下的缺货率 | 多产品定价、信息获取日志、供应商选择和补货行为的联合审计 |
| [MerchantBench: Benchmarking LLM Agents for Long-Term Coherence in E-Commerce Operations](https://arxiv.org/pdf/2607.28956)，arXiv 2026，首次公开 2026-07-31 | 真实商品需求记录、供应商异常、价格控制、资金管理、延迟订单结果和评分影响未来需求 | 预先持有库存、主动补货、易腐损耗及店内商品竞争 |

四篇均为 `full_text`。没有发现一篇已核查工作完整覆盖本文全部设计，因此我不判定存在 `subsumes_ours`。

但本文关于过程诊断、真实数据经营、供应商反馈的多个单独贡献，已经分别存在非常直接的近邻。当前最值得主张的新意是这些机制的联合设计，以及联合设计允许开展哪些既有 Benchmark 难以开展的实验。

## 3.2 顶会锚点选择

### Anchor A — Market-Bench，ACL 2026 Main

[Market-Bench: Benchmarking Large Language Models on Economic and Trade Competition](https://aclanthology.org/2026.acl-long.1853/)  
[论文全文](https://aclanthology.org/2026.acl-long.1853.pdf) · [官方 Main 录用名单](https://2026.aclweb.org/program/accepted_papers/)

该文首次于 [2026-04-07 公开](https://arxiv.org/abs/2604.05523)，与本文直接共享零售采购、定价、资金限制、经营轨迹和多维评价问题。

- Introduction 明确提出语言行为和数值决策如何共同影响销售。
- §3.1–3.6 分别定义采购、购买、信息结构、策略目标和轨迹。
- §4.1–4.3 提供环境初始化、重复实验和经营指标分析。
- Appendix C–D 解释指标定义及替换不稳定传统指标的原因。

该工作也存在局限，例如主实验环境配置比较单一，对部分模型差异的解释偏强。因此不应作为满分样板。

### Anchor B — INVESTORBENCH，ACL 2025 Main

[INVESTORBENCH: A Benchmark for Financial Decision-Making Tasks with LLM-based Agent](https://aclanthology.org/2025.acl-long.126/)  
[论文全文](https://aclanthology.org/2025.acl-long.126.pdf) · [官方 Main 录用名单](https://2025.aclweb.org/program/main_papers/)

该文同样研究真实数据驱动、部分可观测、具有持续状态的 Agent 经济决策。

- §2.1–2.2 区分观察、记忆、行动和评价目标。
- §3.2–3.3 交代数据来源、时间划分与评价指标。
- §4.1 给出模型版本、重复实验和结果选择规则。
- Appendix A、G 展示记忆参数与具体决策实例。

其经营环境的内生反馈弱于 RetailBench，适合作为实验协议清晰度与任务形式化的锚点。

| 论文 | Soundness | Excitement | Presentation | Reproducibility | Overall |
|---|---:|---:|---:|---:|---:|
| Market-Bench | 3.5 | 4 | 3.5 | 4 | 4 |
| INVESTORBENCH | 3.5 | 3.5 | 3.5 | 4 | 4 |
| **RetailBench** | **2.5** | **3.5** | **3** | **2.5** | **2.5** |

以上为我使用 ARR 尺度给出的独立锚点评分。官方来源确认了两篇均为 Main Conference 长文，未核实到具体公开审稿分数或 oral / poster 分类，因此不推断这些信息。

---

# 四、CRITICAL 问题

## C1 · CRITICAL [CONTENT] 四个阶段的分数差异不能证明信息到行动的转化失败

**位置**

- `tex/sections/environment_construction.tex:L130-240`
- `tex/sections/experiment.tex:L40-68`
- `tex/sections/abstract.tex:L13-23`
- `tex/sections/analysis.tex:L1-6`
- `tex/sections/conclusion.tex:L7-9`

**根因**

全文最重要的经验结论来自以下分数序列。

| 指标 | LLM 均值 | 实际统计单位 |
|---|---:|---|
| \(S_1\) | 75.4% | 前一日售出商品的次日查询覆盖率 |
| \(S_2\) | 68.0% | 已执行订单或价格更新的记录检索合规率 |
| \(S_3\) | 42.1% | 三种异质决策评分的等权平均 |
| \(S_4\) | 20.9% | 满足筛选条件的缺货事件中的合规补货率 |

这四个分数具有不同的：

- 统计对象；
- 条件事件；
- 评分难度；
- 随机基线；
- 可用信息；
- 缺失值处理方式。

因此，不能把 75.4% 到 20.9% 的变化解释为同一条决策链上逐步流失的能力。

例如，一个 Agent 可以查询所有商品并取得很高的 \(S_1\)，而供应商选择评分要求其命中无法直接观察的最高实时质量。即使 Agent 合理使用全部可见信息，两个分数也可能存在很大差距。

这里尤其需要对照 STOCKTAKE。其 §4、Equation (2) 和 §5 的分析直接计算正确识别风险条件下仍然缺货的概率，并讨论风险严重程度带来的混淆。[STOCKTAKE 全文](https://arxiv.org/pdf/2607.13618)

本文目前缺少同样关键的条件化分析。

**修改建议**

优先使用已有完整轨迹进行联合统计。

对同时满足 \(S_2\) 和某一 \(S_3\) 组件评价条件的动作，分别报告：

\[
\Pr(Q_a=1\mid E_a=1),\qquad
\Pr(Q_a=1\mid E_a=0),
\]

其中 \(E_a\) 表示动作前检索了所有必要信息，\(Q_a\) 表示该动作满足对应决策判据。

价格组件使用条件均值：

\[
\mathbb E[S_{3,a}^{\mathrm{price}}\mid E_a=1].
\]

至少按模型、动作类型、库存压力和现金区间分层，并报告有效动作数和 rollout 聚类的不确定性。

若有条件，再增加信息直接提供实验，衡量绕过检索后决策质量的变化。**[NEED-NEW-EXPERIMENT]**

在补齐分析前，建议将核心结论改为：

> Several agents retrieved most required records but achieved substantially lower scores on sourcing and replenishment. These scores measure different aspects of agent behavior and motivate an action-level analysis of how agents use retrieved information.

同时将 *four-stage* 在不涉及实际流程顺序的地方改为 *four process metrics*，避免暗示四个条件概率能够直接串联。

---

## C2 · CRITICAL [CONTENT] 将 OR 策略干预结果外推为 LLM 破产与盈利的因果解释

**位置**

- `tex/sections/abstract.tex:L19-23`
- `tex/sections/introduction.tex:L95-101,L117-122`
- `tex/sections/analysis.tex:L25-46,L61-68,L114-152`
- `tex/sections/appendix_d.tex:L168-231`

**根因**

摘要和 Introduction 使用了非常强的因果动词：

> miscalibrated order quantities govern early survival

> Order-sizing errors determine whether agents stay solvent

现有证据分别是：

1. LLM 轨迹中订单数量评分与生存天数相关，整体 \(\rho=0.66\)，模型内 \(\rho=0.67\)。
2. 使用 OR-Composite 的 \(2\times3\) 干预实验，同时缩放 reorder point 和 order-up-to target。
3. 使用 OR-Composite 的 \(2\times2\) 干预实验，改变供应商规则和评分反馈。

这些结果能够证明模拟器内某些 OR 策略对补货阈值和采购规则敏感。

尚未证明 LLM 的早期破产主要由补货数量错误造成。

LLM 的失败还可能来自：

- 商品选择和货架利用率；
- 低销量商品长期占用资本；
- 价格导致的需求不足；
- 过度采购导致的现金不足；
- 无效工具调用和错过营业日；
- 初期销售不足与固定租金的交互。

此外，\(0.25\times\) 和 \(0.45\times\) 实验同时改变补货触发时间和补货数量。因而当前消融甚至无法在 OR 内部完全区分这两个机制。

**修改建议**

提供一个最小的 Agent 干预实验。

| 条件 | 保留的 LLM 决策 | 替换的部分 |
|---|---|---|
| Original | 全部 | 无 |
| Quantity correction | 商品、价格、采购时点、供应商 | 合规且可负担的订单数量 |
| Supplier correction | 商品、价格、时点、数量 | 基于可见退货记录的供应商 |
| Both corrections | 其他决策 | 数量与供应商 |

所有条件匹配模型、scaffold、初始环境与外生随机过程，并继续让 Agent 根据变化后的经营状态交互。

**[NEED-NEW-EXPERIMENT]**

若暂时无法增加实验，必须区分两个层次的结论。

> Order-quantity compliance correlates strongly with survival across LLM rollouts. In controlled experiments with OR-Composite, reducing replenishment targets leads to earlier bankruptcy, while the effect of supplier selection on net worth depends on customer rating feedback.

该改写能够完整保留已有实证价值。

---

# 五、MAJOR 问题

## M1 · MAJOR [CONTENT] 真实交易拟合与实际模拟环境之间缺少关键验证

**位置**

- `tex/sections/environment_construction.tex:L14-18,L45-66`
- `tex/sections/appendix_a.tex:L51-89,L140-177`
- `tex/sections/limitations.tex:L4-13`

**根因**

正文报告销量仅达到真实销量的 42%–45%。这一重要数字在其引用的 Appendix A.2 和 Table 5 中没有直接对应的统计行、计算定义或分割结果。

Table 5 实际还显示出显著的绝对尺度误差。

| 统计量 | Store split，S–R | Temporal split，S–R |
|---|---:|---:|
| Log weekly units KS | 0.227 | 0.198 |
| Log units per customer KS | 0.216 | 0.233 |
| SKU mean log units KS | 0.547 | 0.529 |
| Within-category share KS | 0.063 | 0.063 |
| Own-price coefficient Spearman | 0.738 | 0.542 |

这些结果支持相对份额分布有一定拟合效果，但对绝对销量、单品规模与跨时间价格敏感度的支持明显较弱。

尤其值得关注的是，正式模拟将 Store 12 客流乘以七倍，而验证实验关闭了这一缩放。固定日租金 600、现金 30,000 和仓储容量 15,000 均以绝对尺度发挥作用。

因此客流缩放直接改变 benchmark difficulty。

**修改建议**

1. Table 5 增加 simulated-to-observed volume ratio，列出两个划分及其计算方法。
2. 明确七倍客流来自何种经营难度设定，解释 2 单位提升到 16 单位的统计口径。
3. 区分历史交易形状拟合、模拟器经营尺度校准和 benchmark 难度设计。
4. 在不同客流与租金组合下检验主要策略排序、存活率及采购规则效应。**[NEED-NEW-EXPERIMENT]**

若没有稳健性实验，将 *data-grounded simulator* 的具体含义限定为交易拟合的价格响应和历史客流模式。

---

## M2 · MAJOR [CONTENT] 从单品 weekly logit 到联合需求模型的参数迁移缺乏论证

**位置**

- `tex/sections/appendix_a.tex:L51-85,L155-175,L182-218`
- `tex/sections/environment_construction.tex:L23-58`

**根因**

Equation (11) 单独拟合每个商品的购买比例：

\[
\operatorname{logit}(Y_{jsw}/N_{sw})
=\alpha_j+\tilde\beta_{jw}p_{jsw}+\xi_{jsw}.
\]

但模拟器实际使用：

\[
\frac{\bar D_{jt}}{N_t}
=
\frac{G_{ct}}{1+G_{ct}}
\frac{A_{jt}}{\sum_i A_{it}}.
\]

当一个品类中包含多个商品时，两个模型对应的购买概率一般不同。

取两个吸引力相等的商品，令各自的吸引力为 \(A\)。联合模型下每个商品的购买概率为：

\[
\frac{2^{1/3}A}{2(1+2^{1/3}A)}.
\]

单独 logit 模型给出的概率为：

\[
\frac{A}{1+A}.
\]

在低吸引力区域，前者约为后者的 \(2^{-2/3}\)，即约 63%。

这说明结构转换本身就可能系统性降低销量。若品类中存在更多接近的商品，该效应还会变化。

另外，作者只保留正销售记录，可能引入截断选择偏差。论文也没有说明多件购买导致 \(Y/N\geq1\) 时如何处理，或者是否实际存在这种观测。

**修改建议**

- 给出从单品 logit 参数构造联合模型的理论或经验依据。
- 说明估计器、权重、零销量处理、极端比例处理和 SKU 筛选阈值。
- 明确 SKU 选择及历史价格上下界是否完全来自每个训练划分。
- 比较单品模型与联合模型在相同 held-out 输入上的销量和价格响应。
- 如需主张联合模型改善真实性，增加 aggregation exponent 与品类截距校准实验。**[NEED-NEW-EXPERIMENT]**

另需肯定，Equation (12) 的 cross-price elasticity 微分在固定可售集合和其他状态的条件下与 Equations (2)–(3) 一致。主要问题在于经验拟合和验证。

---

## M3 · MAJOR [CONTENT] Cross-price interaction 的数学存在性与真实市场验证被混淆

**位置**

- `tex/sections/environment_construction.tex:L55-66`
- `tex/sections/appendix_a.tex:L179-218`
- `tex/sections/limitations.tex:L9-13`

**根因**

Appendix A.3 证明该模型允许正负交叉价格弹性，并在两个参考策略的模拟轨迹上观察到这些符号。

这只能支持模型具备产生该现象的能力。

Limitations 中的：

> reproduce cross-price relationships only partially

则暗示进行了真实交易数据上的交叉价格关系验证。Table 5 没有相关指标，Appendix A.3 也没有展示真实交叉弹性与模拟交叉弹性的比较。

正负两种弹性同时出现，与真实商品对是否具有合理的符号及幅度，是两个不同的问题。

**修改建议**

若要保留经验真实性主张，应在 held-out 交易数据上报告稳定商品对的交叉价格系数符号、相对排序和不确定性。**[NEED-NEW-EXPERIMENT]**

否则直接写：

> The attraction model permits both substitution and category expansion. The weekly validation evaluates sales distributions and own-price responses. Empirical validation of cross-price effects remains open.

---

## M4 · MAJOR [CONTENT] 供应、评分、新闻与库存机制未达到可独立重建的程度

**位置**

- `tex/sections/appendix_a.tex:L223-269`
- `tex/sections/environment_construction.tex:L68-104`
- `tex/sections/appendix_b.tex:L103-133`

**根因**

Appendix A.4 有较充分的退款概率和星级生成描述，但以下参数仍然决定整个环境的行为。

| 机制 | 论文仍缺少的信息 |
|---|---|
| Supplier cycles | 采购成本与质量的周期函数、幅度、相位、相关性和采样方法 |
| Supplier quality | 低报价与低质量关联有多强，是否由生成机制预先规定 |
| Rating feedback | 各品类 \(r_c^\star,X_c\) 的具体值及选择依据 |
| News | 事件方向、强度、持续时间和目标商品的联合采样规则 |
| Historical records | 预模拟三个月中的订单、供应商、评分和退货记录如何生成 |
| Shelf life | 96 个 SKU 的保质期分配、生产日与到货日的关系 |
| Waiting queue | 仓库溢出时的接收顺序、老化与过期判定 |

这些内容中最关键的是采购价与质量之间的相关程度。如果便宜的商品在模拟器中通常具有较差质量，并且评分曲线很陡，那么最低报价规则表现差在一定程度上由环境生成过程决定。

**修改建议**

增加明确的参数表和 supplier generator 伪代码，报告：

\[
\operatorname{corr}(c_{jkt},\theta_{jkt}),
\]

以及同一 SKU、同一日期内最低报价供应商的质量分布。

进一步改变报价与质量关联以及评分曲线强度，报告采购策略差距是否稳定。**[NEED-NEW-EXPERIMENT]**

另需解释 Equation (18) 为什么将 supply-side news multiplier 直接乘入需求预测，而 Appendix A.4 中供给新闻实际改变的是采购报价。该策略属于启发式设计，需要给出经济直觉。

---

## M5 · MAJOR [CONTENT] OR-Composite 的信息公平性尚未得到充分证明

**位置**

- `tex/sections/environment_construction.tex:L242-250`
- `tex/sections/appendix_a.tex:L346-360`
- `tex/sections/appendix_b.tex:L7-41,L69-99`
- `tex/sections/experiment.tex:L13-16,L40-45`
- `tex/sections/appendix_e.tex:L31-57`

**根因**

OR-Composite 需要以下信息：

- SKU–supplier 层面的销售量 \(M_{jkt}\)；
- 同一层面的退货数量 \(R_{jkt}\)；
- 过去未断货的 30 条销售观察；
- 成本、历史价格范围和历史 contribution。

Table 6 提供工具名称，例如 `view_supplier_returns_avg_rate`，但并未说明工具是否返回计算 Jeffreys upper bound 所需的分子、分母及时间窗口。

只拿到退货率，无法恢复二项分布的后验不确定性。

执行工具返回的信息是否足以识别历史断货，也没有明确说明。

另外，Figure 3 中两个参考策略的 \(S_1,S_2\) 均为人为设定的 100%。参考策略无需执行检索操作，LLM 则受到调用、上下文和记忆限制。

**修改建议**

增加一张信息访问矩阵。

| 字段 | LLM 工具与返回字段 | OR-Composite 输入 | Privileged 输入 |
|---|---|---|---|
| Supplier sold count | 明确字段 | 明确来源 | 明确来源 |
| Supplier returned count | 明确字段 | 明确来源 | 明确来源 |
| Historical stockout | 明确字段 | 明确来源 | 明确来源 |
| Current quality | 不可见 | 不可见 | 可见 |

若无法证明字段完全一致，将 *identical information access* 收缩为经过验证的具体信息范围。

建议将 Figure 3 中参考策略的检索指标标为 `N/A`，或者单独标明为结构性参考值，并增加一个真正通过相同工具接口执行的 OR 策略。**[NEED-NEW-EXPERIMENT]**

最后，privileged heuristic 同时改变货架选择、价格策略、补货和供应商选择，不能将二者净资产差解释为隐藏信息的纯收益。它也没有经过最优性证明，应继续称为 privileged reference，避免称为严格 upper bound。

---

## M6 · MAJOR [CONTENT] \(S_3\) 混合了隐藏状态命中率、静态价格代理和库存区间合规率

**位置**

- `tex/sections/environment_construction.tex:L165-215`
- `tex/sections/appendix_c.tex:L92-210`
- `tex/sections/analysis.tex:L11-68`

### 供应商评分

当前供应商评分要求命中实时隐藏质量最高的供应商，忽略成本、交付时间和可用预算。

假设质量最高者的采购价格使预期利润为负，Agent 选择次优质量供应商可能是正确经营行为，却只能得到零分。

与此同时，只要存在质量并列或并非五个有效报价，随机基线便不是固定的 20%。

正确的动作级随机命中概率为：

\[
b_a=
\frac{|\arg\max_{k\in K_a}\theta_{j_akt_a}|}{|K_a|}.
\]

应报告实际 \(b_a\) 的平均值，并定义当前仅在正文出现的 continuous normalized quality。

### 价格评分

Equation (21) 定义的退款调整成本为：

\[
\kappa_a=
\frac{\sum_b n_b c_b/(1-r_b)}{\sum_b n_b}.
\]

对于单批商品，忽略库存约束时，预期单位利润为：

\[
(1-r_b)p-c_b.
\]

单批条件下，两种目标相差一个与价格无关的比例因子。但在多批次库存和 FIFO 销售下，实际售出批次的构成取决于销售量，进而可能依赖价格。

因此，Equation (22) 不能一般性地解释为真实预期利润。

Equation (23) 还只有下界截断。Agent 的价格未必属于搜索网格，理论上存在分数超过 1 的可能。

### 补货评分

Equation (8) 的可接受区间可能极宽。

正文自己的例子中，30 单位和 280 单位均为满分，尽管两者现金消耗相差九倍以上。

此外，当前库存位置包含 waiting、pending 和 on-hand，但没有区分到达日期与剩余寿命。多 SKU 订单实际按最大交付时间共同到达，而评分使用单条订单的 lead time。

**修改建议**

- 将三项明确命名为 sourcing quality hit rate、reference pricing score、inventory coverage compliance。
- 报告每个组件的零分、满分和随机策略分布。
- 价格评分的参考集合加入 Agent 实际价格，并明确价格合法区间。
- 补货评价增加到货前库存覆盖、现金风险和剩余寿命指标。
- 提供不同组件权重下的排序稳定性分析。
- 给出无合格价格更新、无订单等情况下 \(S_3\) 的缺失值规则。

在完成 construct validation 前，避免将三者的平均值描述为全面的经营决策质量。

---

## M7 · MAJOR [CONTENT] 断货指标系统性遗漏持续无货状态，恢复分析存在选择偏差

**位置**

- `tex/sections/environment_construction.tex:L42-44,L217-240`
- `tex/sections/evaluation_protocol.tex:L26-34`
- `tex/sections/appendix_c.tex:L19-48,L212-279`
- `tex/sections/analysis.tex:L70-85`

**根因**

当前断货事件要求：

\[
I^{\mathrm{sell}}_{jt}>0,\qquad
D_{jt}>I^{\mathrm{sell}}_{jt}.
\]

商品已经完全无库存时，模型不会为其生成正常需求，因而无法记录新的断货事件。

这会产生不符合常规直觉的结果。一个 Agent 让商品持续无货，可能比另一个努力维持供货、偶尔售罄的 Agent 获得更低的 recorded stockout-day rate。

Table 1 已出现值得解释的实例：

- GLM-5.1 销售仅 5.3k，断货日率 29.8%。
- Privileged heuristic 销售 262.6k，断货日率 70.7%。

此外，\(S_4\) 还要求未来七天完整可观察，因此破产前的缺货事件被系统性排除。

最后，Appendix C 允许一笔补货同时解决多个重叠窗口。事件并非独立观察，不能把 1,514 个事件解释为 1,514 个独立证据。

**修改建议**

1. 将现有指标明确命名为 demand-truncation day rate。
2. 同时报告上架商品无货日占比和 demand-weighted availability。
3. 将连续缺货合并为 episode，补充 episode-level recovery。
4. 报告由于终止、需求阈值、库存位置过滤而被排除的事件数。
5. 对 fill proxy 的事件日需求插补进行敏感性分析。
6. 使用 rollout 聚类的置信区间。

若要声称合规补货导致恢复改善，应对相同缺货状态施加不同补货干预。**[NEED-NEW-EXPERIMENT]**

---

## M8 · MAJOR [CONTENT] 57 条主实验轨迹与 19 条完整轨迹之间的数据覆盖关系不透明

**位置**

- `tex/sections/evaluation_protocol.tex:L19-24`
- `tex/sections/analysis.tex:L19-33,L52-68,L73-85`
- `tex/sections/appendix_c.tex:L35-46`
- `tex/sections/appendix_e.tex:L23-27,L51-57`

**根因**

论文中存在多个不同的分析总体：

| 分析 | 样本数量 |
|---|---:|
| 主实验 | 57 rollouts |
| \(S_4\) | 55 rollouts |
| 完整行为日志 | 19 trajectories |
| 供应商行为审计 | 5,172 order lines |
| 定价行为审计 | 3,341 price updates |
| 缺货恢复 | 1,514 events |

19 恰好等于 19 个模型与 scaffold 配置，但论文没有明确说明是否每个配置只有一个完整种子，或这 19 条轨迹通过其他规则获得。

也没有说明 57 条轨迹如何计算需要详细查询日志的 \(S_1,S_2\)，而只有 19 条轨迹被称为 fully archived。

另一个明显影响解释的差异是：

- 53.7% 的合格订单满足数量条件；
- rollout 平均仅为 41.3%。

长轨迹和高频订货策略在第一种口径中会获得更大的权重。

**修改建议**

增加一张数据覆盖表，列出每项指标的：

- 原始轨迹数；
- 模型和 scaffold 覆盖；
- 种子；
- 选择规则；
- 排除条件；
- 动作数；
- 聚合单位。

对于 19 条完整轨迹，比较其生存天数、净资产和四项指标与其他 38 条轨迹的分布。

如果无法证明子集代表性，将行为统计限定在该子集，并避免直接推广至全部 57 条轨迹。

---

## M9 · MAJOR [CONTENT] 生存相关性存在时间依赖、重复测量和方向性混淆

**位置**

- `tex/sections/analysis.tex:L89-152`
- `tex/sections/appendix_d.tex:L207-215`

**根因**

Table 2 存在四个统计问题。

**第一，解释变量使用完整轨迹。**

生存 180 天的 Agent 有更多机会积累记录、改善策略和调整订单。生存天数本身也决定了指标的观测长度。

因此，完整轨迹上的 \(S_3\) 与生存的相关性不能识别早期指标对后续生存的预测能力。

**第二，模型内中心化不等价于完全控制模型质量。**

六个模型分别在三个 scaffold 和三个种子上运行。同一模型、相同配置和相同环境种子的结果可能相关。

先减去模型均值再计算 Spearman correlation，也需要明确处理顺序。先 rank 后 residualize 与先 residualize 后 rank 并不等价。

**第三，bootstrap 未说明重采样单位。**

如果直接将 57 条轨迹作为独立同分布样本重采样，置信区间可能低估依赖性。

**第四，Seeds 列含义不充分。**

0.74–0.94 看起来衡量跨种子的指标排名稳定性，但正文容易让读者理解为四个分数与生存之间的关联在不同种子上均稳定。

另外，Appendix D:L212-215 将相关性描述为 *among bankrupt LLM trajectories*，而 Table 2 实际统计的是所有 LLM 轨迹。

**修改建议**

- 定义一个固定早期窗口，例如前 14 或 30 天。
- 使用窗口内指标关联后续生存，并明确窗口前已破产的处理方法。
- 报告每个模型和每个种子的结果及 leave-one-model-out 分析。
- 说明 bootstrap 单位、重复次数、置信区间算法和 ties 的处理。
- 在表注中明确 Seeds 对哪些配置进行排名。
- 将 \(H=180\) 的完成轨迹视为达到评价上限，避免解释为已知的最终破产时间。

若没有足够重复运行支持可靠推断，应保留描述性排名结果，并相应收缩统计结论。

---

## M10 · MAJOR [CONTENT] Scaffold 实验不足以证明模型能力是主要瓶颈

**位置**

- `tex/sections/evaluation_protocol.tex:L13-24`
- `tex/sections/experiment.tex:L24-32`
- `tex/tables/scaffold_results.tex:L7-17`
- `tex/sections/appendix_e.tex:L31-45`

**根因**

正文比较六个模型的均值极差 95.7 天，与三个 scaffold 的均值极差 17.1 天，然后得出：

> confirming that bottlenecks lie in base model decisions rather than scaffolding.

这个推断没有得到实验设计支持。

六组极差与三组极差并非可直接比较的效应量。不同模型可能对 scaffold 有相反的响应，汇总均值会抵消这些差异。

Table 7 中 Plan-and-Act 的平均净资产为 4,050，ReAct 为 651，差距值得进一步分析。

此外：

- GPT-5.5 只有 ReAct；
- Reflection 和 Plan-and-Act 有额外调用；
- 模型实际 Token 消耗差异显著；
- 最多 50 execution turns 并没有统一总推理预算。

**修改建议**

报告完整的 \(6\times3\) 模型与 scaffold 结果矩阵，给出同模型、同环境种子下的配对差异。

补充一个模型、scaffold 和交互项的效应分解，并将 GPT-5.5 的跨模型比较限制在统一的 ReAct 子集。

如要证明严格预算公平性，增加 matched-token 或 matched-call 实验。**[NEED-NEW-EXPERIMENT]**

当前可接受的表述为：

> Mean survival varied more across the six models than across the three scaffolds. The aggregate comparison leaves open how individual models respond to each scaffold.

---

## M11 · MAJOR [CONTENT] 最低报价行为可能受到 Prompt 与工具示例诱导

**位置**

- `tex/sections/analysis.tex:L25-46`
- `tex/sections/appendix_e.tex:L8-27,L51-57`
- `tex/sections/limitations.tex:L18-21`

**根因**

主文指出 Prompt 和工具示例同时包含质量提醒与最低报价代码。

然而 Figure 6 展示的系统 Prompt 未给出该代码示例，完整 JSON schema 也未出现在论文中。

这直接影响论文最重要的行为诊断之一。

如果 Agent 复制了工具说明中展示的最低报价逻辑，那么观察到的 55.7% 最低报价率可能部分来自示例遵循。

同样，现金充足和检索过退货率也不足以证明 Agent 已正确识别质量差异及其未来价值。退货率具有观测误差和滞后性，而供应商质量本身随时间变化。

**修改建议**

- 在 Appendix E 原样展示涉及供应商选择的示例和可见字段。
- 明确示例适用的模型、scaffold 和种子范围。
- 报告实际使用该示例对应操作模式的统计。
- 对比原始示例、中立示例和质量感知示例。**[NEED-NEW-EXPERIMENT]**

在此之前，保留 *cheapest-quote selection frequency* 作为行为发现，删除推断 Agent 具有短视偏好或明确忽视已有证据的强表述。

---

## M12 · MAJOR [CONTENT] 消融实验的配对关系、随机性和信息来源存在缺口

**位置**

- `tex/sections/appendix_d.tex:L13-64,L77-105,L119-164,L194-198`
- `tex/sections/appendix_e.tex:L48-49`
- `tex/sections/analysis.tex:L34-42,L132-145`
- `tex/tables/aggregate_main_results.tex:L17-21`

**根因**

同一 OR-Composite 参考策略在相同标称种子下出现以下不同净资产均值。

| 来源 | OR-Composite 净资产 |
|---|---:|
| Table 1 | 96,383 |
| Table 10 | 98,154 |
| Table 11 | 94,333 |
| Table 12 | 96,007 |

独立实验批次产生差异本身可以接受。Table 10 也明确指出使用独立批次中的匹配对照。

问题是 Appendix E 同时披露 NumPy 随机数无法保证跨批次复现。当前尚不清楚不同策略是否真正共享了相同的外生随机过程。

如果供应商选择改变订单数量，随后改变随机数调用顺序，则相同标称种子并不能保证政策间的一一配对。

另外存在两项具体问题：

1. Table 10 的 supplier-rating proxy 使用供应商聚合评分，而 Table 6 只明确列出 SKU 平均评分与供应商退货率。该 proxy 是否需要额外特权信息尚未说明。
2. `analysis.tex:L139-141` 称两个策略均存活，但 Table 12 的最低报价策略仅有 2/3 完成，均值为 179.7 天。

**修改建议**

- 报告每组实验的独立批次和随机过程控制方式。
- 区分供应商、新闻、需求、交付、退款和评级随机流。
- 给出十种子 interaction effect 的置信区间估计方法。
- 定义 supplier-rating proxy 的可见性、阈值、平滑与空样本处理。
- 若目前未实现稳定配对，采用独立重复实验分析，或重新运行受控参考策略消融。**[NEED-NEW-EXPERIMENT]**

Table 12 对应的正文应直接改为：

> At the original replenishment targets, all three quality-first runs and two of the three cheapest-quote runs completed 180 days.

---

## M13 · MAJOR [CONTENT] Related Work 对最近邻工作的区分不足，遗漏直接相关的 ACL Main 工作

**位置**

- `tex/sections/introduction.tex:L29-54`
- `tex/sections/related_work.tex:L8-19`
- `tex/tables/benchmark_comparison.tex:L12-33`

**根因**

Related Work 目前使用三段概括大量工作。虽然 Table 3 包含较丰富的横向维度，但正文没有充分解释几个最容易被审稿人质疑的新意边界。

### 应补引 Market-Bench

[Market-Bench，ACL 2026 Main](https://aclanthology.org/2026.acl-long.1853.pdf)，首次公开 2026-04-07，`full_text`。

其 §3.2–3.6 已经耦合零售商采购、定价、库存、有限资金、竞争和经营轨迹，并在 §4.3 分析采购成功、供货率、利润之间的关系。

RetailBench 的差别在于长期单店经营、拟合的同店商品需求、易腐库存和供应商质量反馈。应在正文和 Table 3 中定位。

### STOCKTAKE 应从罗列式引用提升为重点对比

[STOCKTAKE，arXiv 2026](https://arxiv.org/pdf/2607.13618)，首次公开 2026-07-15，`full_text`。

其 §3–5 已经直接研究 perception–action gap，且使用基于 rationale 的状态识别和条件缺货指标。

本文的差别在于观察实际工具检索行为，以及同时评价价格和供应商选择。应明确检索记录与正确理解隐状态之间的区别。

### MerchantBench 已经包含真实需求与评分反馈

[MerchantBench，arXiv 2026](https://arxiv.org/pdf/2607.28956)，首次公开 2026-07-31，`full_text`。

其 Equation (3) 明确将商品需求记录、价格弹性、商店评分和商品曝光耦合。论文随后说明 dropshipping 商家无需预先持有库存。

因此本文更独特的部分是预先补货、库存老化与供应商质量反馈共同产生的决策问题。

### CoffeeBench 的需求机制应更精确地表述

[CoffeeBench，arXiv 2026](https://arxiv.org/pdf/2606.16613)，首次公开 2026-06-15，`full_text`。

其 §3.4 与 Appendix D.2 已经包含价格、品牌忠诚、天气、节庆、两家零售商之间的销售分配，以及缺货后的需求转移。

本文可以准确强调其缺少同店 SKU 间的交易拟合竞争模型。Figure 1 中的泛化标签 *Price only* 容易遮蔽这些细节。

**修改建议**

将 Related Work 的核心段落重写为按机制对比：

> CoffeeBench models price-sensitive competition between retailers, while MerchantBench links store ratings and listing exposure to order arrivals. Market-Bench evaluates procurement and pricing under competitive supply constraints. RetailBench studies how replenishment, supplier quality, and pricing interact within a store that holds perishable inventory. STOCKTAKE evaluates whether agents act on correctly identified disruptions. Our evaluation instead records which information agents retrieve before individual retail actions.

---

## M14 · MAJOR [WRITING] Introduction 与 Abstract 提前重复结论，主线推进缓慢

**位置**

- `tex/sections/abstract.tex:L1-23`
- `tex/sections/introduction.tex:L11-123`
- `tex/sections/conclusion.tex:L1-11`

**根因**

正文 Introduction 从 PDF 审稿行 033 延续到 152，贡献列表跨入第 3 页。

信息重复次数较多：

- 真实交易拟合与经营交互在摘要、Introduction 方法段和贡献第一点重复。
- 四项指标在摘要、Introduction 方法段和贡献第二点重复。
- 定量决策和短视采购在摘要、Introduction 结果段、贡献第三点和 Conclusion 重复。

这种重复占用了本可用于阐明指标必要性和实验归因的空间。

摘要首句：

> Large language model (LLM) agents are increasingly studied for autonomous business management.

没有提供论文特有的信息。

**建议的摘要改写**

> A retailer can lose sales after overlooking a stockout or after placing an inadequate order despite checking inventory. Aggregate operating outcomes cannot distinguish these behaviors. We introduce RetailBench, a supermarket simulation in which large language model (LLM) agents manage 96 perishable products for up to 180 days. Weekly supermarket transactions inform seasonal price responses, while supplier quality affects future demand through customer ratings. Four trajectory metrics measure product monitoring, evidence retrieval, decision compliance, and stockout response. Across 57 rollouts with seven LLMs, six runs completed the full horizon. GPT-5.5 achieved a mean final net worth of 21,881, compared with 96,383 for an operations research policy. Order-quantity compliance correlated with survival across LLM rollouts. In controlled experiments with the reference policy, disabling rating feedback largely removed the net-worth difference between quality-first and cheapest-quote sourcing.

此版本没有加入新的实验数字，并明确区分 LLM 观察与参考策略干预。

---

## M15 · MAJOR [WRITING] Analysis 段落过度压缩，多个论证步骤被塞进同一句

**位置**

- `tex/sections/analysis.tex:L25-46,L58-68,L126-152`

**根因**

Supplier selection 段中，从 *Auditing all 5,172 logged order lines* 起的一句话同时承载现金分组、信息覆盖率、采购比例、模型差异、更换供应商的成本与现金比例。

紧随其后的句子又包含消融设置、净资产、存活、交互效应、采购成本、退款和销售额。

读者必须自行重新建立统计口径与逻辑关系。

**建议改写**

> The archived trajectories contain 5,172 order lines. Agents selected the cheapest supplier on 51.1% of lines when cash exceeded 20,000. Fresh return rates distinguished at least two suppliers by one percentage point on 3,666 lines. Agents chose the cheapest quote on 56.5% of these lines. On 44.0%, another supplier had a lower observed return rate. Switching to that supplier would have cost a median of 14.10.

另起一段转向干预：

> The sourcing experiment tests how these choices affect store performance under OR-Composite. With rating feedback enabled, mean final net worth fell from 94,333 under quality-first sourcing to 10,334 under cheapest-quote sourcing. Disabling the feedback channel reduced the difference to 1,831 in favor of cheapest-quote sourcing. The interaction reached 85,830 across three seeds.

这样的段落顺序使读者先理解观察事实，再理解控制实验。

---

## M16 · MAJOR [WRITING] 两张大型示意图的信息增量不足，且 Figure 2 章节引用错误

**位置**

- `tex/sections/introduction.tex:L1-9`
- `tex/sections/related_work.tex:L1-6`
- `paper.txt:L68-92,L222-236`
- `tex/sections/experiment.tex:L37-47`
- `tex/sections/appendix_c.tex:L6-17`

**根因**

Figure 1 使用 *Existing benchmarks*、*Price only*、*Final outcome only* 和 *Poor decisions* 等抽象概念，更接近研究动机提纲。现有近邻已经拥有供应商、需求转移、评分反馈与过程评价，因此概括过宽。

Figure 2 展示环境与 Agent 的模块划分，但缺乏单次实际决策、结算和未来反馈的数值过程。

此外，Figure 2 在编译稿中的标签为：

- Data-Grounded Environment §3.2；
- Agent Interface §3.3。

实际章节分别为 §3.1 和 §3.2。

**修改建议**

将 Figure 1 的左半部分改为一个完整的商品决策示例，展示两家供应商的可见报价、历史退货率、不同交付时间和隐藏质量。右半部分展示采购、到货、销售、评分变化与后续需求。

Figure 2 可以缩减为单栏时序图，明确标出：

> Morning observations → Tool queries → Business actions → Sales and refunds → Deliveries and rent → Next-day observations

建议给 Figure 3 增加误差线和有效样本数，将 Figure 5 的 \(S_3\) 分解提升至正文。

推荐图注：

> A retail decision and its delayed consequences. The agent observes supplier quotes and historical returns before ordering. The simulator records batch quality at purchase and uses subsequent customer ratings to update demand.

---

# 六、MINOR 问题与逐节文风检查

以下意见同时覆盖数学记号、叙事衔接、首现解释与用户指定的八条文风规范。

## m1 · MINOR [WRITING] 标题存在名词堆叠，LLM 首次出现未展开

**位置**：`tex/main.tex:L73`

现标题中的 *Benchmarking and Diagnosing Long-Horizon Decision-Making of LLM Agents in Data-Grounded Retail Operations* 同时包含多个抽象名词。

建议缩短为：

> RetailBench: Evaluating Long-Horizon Retail Decisions by Language Model Agents

如果希望突出过程评价：

> RetailBench: Diagnosing Long-Horizon Retail Decisions by Language Model Agents

---

## m2 · MINOR [WRITING] 摘要对价格响应重复解释

**位置**：`tex/sections/abstract.tex:L10-12`

原句已经引入 seasonal item-level price responses，随后再次描述 prices affect current demand。

建议：

> The simulator estimates seasonal price responses from supermarket transactions and links supplier quality to future demand through customer ratings.

---

## m3 · MINOR [WRITING] Introduction 开头依赖泛泛的研究趋势陈述

**位置**：`tex/sections/introduction.tex:L11-27`

*have attracted growing interest*、*potential to autonomously manage* 与 *The consequences of these decisions often take time to emerge* 提供的信息较少。

建议直接从经营冲突切入：

> A low procurement price immediately preserves cash. If the supplier delivers lower-quality products, subsequent refunds and ratings can reduce sales weeks later. Evaluating a retail agent therefore requires tracing its decisions across several trading days.

---

## m4 · MINOR [WRITING] Introduction 中需求与商品质量之间的因果方向写反

**位置**：`tex/sections/introduction.tex:L47-54`

原文：

> ignore the effects of retail prices and customer feedback on product quality

这会被理解为零售价和顾客反馈影响商品质量，而本文实际机制是商品质量影响评分，评分影响需求。

建议：

> These inventory benchmarks treat demand as exogenous to retail prices and customer ratings. This assumption limits the evaluation of joint pricing, sourcing, and replenishment decisions.

---

## m5 · MINOR [WRITING] Introduction 连续目的状语与第一人称主语形成机械节奏

**位置**：`tex/sections/introduction.tex:L56-80`

相邻结构包括：

- To address these limitations, we introduce ...
- To model customer demand, we estimate ...
- To identify where agents struggle ..., we evaluate ...

三组句子虽然被其他句子隔开，深层句法仍然重复。

建议：

> RetailBench places an agent in charge of 96 perishable products across 19 categories. Weekly scanner records provide product-level demand parameters. A two-stage attraction model couples products within each category. The evaluation then traces information retrieval, individual decisions, and responses to stockouts.

---

## m6 · MINOR [WRITING] 贡献部分使用模板化总结，重复同一语义主语

**位置**：`tex/sections/introduction.tex:L82-123`

*Our evaluation ...*、*Our contributions are threefold*、*We introduce ...* 和 *Our evaluation ...* 在有限篇幅内反复出现。

建议删除 *Our contributions are threefold*，将贡献列表压缩为三个对象明确的句子。

> RetailBench combines transaction-estimated demand with inventory and supplier feedback.  
> Four process metrics connect observable agent actions to operational outcomes.  
> Controlled policy experiments quantify how replenishment targets and customer ratings affect store performance.

---

## m7 · MINOR [WRITING] Related Work 连续使用类别概述和 whereas 转折

**位置**：`tex/sections/related_work.tex:L8-19`

三个小段落分别以 *Interactive benchmarks evaluate*、*Recent benchmarks evaluate* 和 *Classical inventory control balances* 开始，随后反复使用 *whereas* 与本文形成对照。

建议围绕具体邻近机制组织内容：

> InventoryBench isolates order quantities under uncertain demand and lead times. STOCKTAKE adds hidden disruptions and evaluates agents’ diagnoses. RetailBench introduces pricing and supplier choices that change the demand agents subsequently face.

---

## m8 · MINOR [CONTENT] 缺少正式的任务目标与多指标优先级

**位置**：`tex/sections/environment_construction.tex:L1-9,L109-134`；`tex/sections/appendix_e.tex:L21-22`

正文任务目标是增长净资产并保持偿付能力，Prompt 则要求 *earn more profit while keeping the store operating stably*。

利润、最终净资产、存活天数和避免破产并非等价目标。

应说明：

- 主排名依据；
- 生存与净资产发生冲突时的优先级；
- 是否允许通过持有高价值库存提高终局分数；
- Prompt 是否明确告知评价规则。

可采用明确的目标定义，例如：

> The primary outcome is net worth at termination. Survival days and the four process metrics characterize how each policy reaches that outcome.

如果实际排名有不同规则，应按真实规则写明。

---

## m9 · MINOR [CONTENT] 状态、批次与时间索引存在符号歧义

**位置**

- `tex/sections/environment_construction.tex:L19-21,L69-79,L198-229`
- `tex/sections/appendix_a.tex:L263-277`
- `tex/sections/appendix_b.tex:L38-64`

建议统一处理以下问题。

| 符号 | 当前歧义 | 修改建议 |
|---|---|---|
| \(x_t\) | 开盘、操作后还是结算状态 | 明确定义开盘和收盘快照 |
| \(M_t\) | turn 数还是 tool call 数 | 分开定义 |
| \(\sigma_j\) | 需求拟合残差和 OR 销量标准差复用 | 区分 \(\sigma_j^{\mathrm{fit}}\) 与 \(\sigma_j^{\mathrm{sales}}\) |
| \(L^{\max}_{jke}\) | \(e\) 是事件还是日期 | 改为 \(L^{\max}_{jk,t_e}\) |
| \(c_j\) | 当前报价、历史成本还是有效库存成本 | 首次使用时定义 |
| \(\bar Y_j\) | 特权策略基础需求缺少统计窗口 | 给出计算方法 |
| \(b\in\mathcal I_t\) | 批次或单件商品 | 若为批次，Equation (13) 需要数量系数 |

---

## m10 · MINOR [CONTENT] 结算顺序与保质期边界需要明确

**位置**：`tex/sections/appendix_a.tex:L263-269`

当前先销售，再移除满足 \(t>\mathrm{expiry}\) 的库存。

如果销售集合没有提前排除过期商品，就可能在规定过期日后继续销售。

应直接说明 \(I_{jt}^{\mathrm{sell}}\) 是否已经剔除过期商品，给出 day of order、day of arrival、first sellable day 和 last sellable day 的例子。

---

## m11 · MINOR [CONTENT] \(S_1,S_2\) 对批量工具与缺失动作的评价存在未定义情形

**位置**：`tex/sections/environment_construction.tex:L136-163`；`tex/sections/appendix_c.tex:L50-88`

需要说明：

- 查询全部商品与显式传入全部 SKU 的差异；
- `execute_code` 内部查询是否被完整记录；
- 工具返回记录是否等价于 Agent 实际读取；
- 没有已售商品、订单或价格更新时如何计算指标；
- 当日被拒绝的订单是否被排除后造成选择偏差；
- freshness window 的 1 day 是否包含前一日。

特别是 \(S_2\) 允许 SKU 评分或供应商退货记录作为质量证据，但二者的信息粒度不同，应分别统计。

---

## m12 · MINOR [WRITING] 明确存在三处正文斜体，建议全部移除

**位置**：`tex/sections/environment_construction.tex:L169,L175-176`

发现：

- `\textit{Top-quality sourcing}`
- `\textit{pricing}`
- `\textit{replenishment quantity}`

建议：

> The sourcing score measures the fraction of eligible orders placed with a supplier of maximum current quality. The pricing and replenishment scores use a common reference demand estimate.

正文未发现其他 `\emph{}` 或 `\textit{}`。

---

## m13 · MINOR [WRITING] 分号、冒号及密集插入语影响正文流畅度

以下是正文中最值得逐一处理的位置。

| 精确位置 | 问题 | 示范改写 |
|---|---|---|
| `environment_construction.tex:L25-30` | 公式前长句以冒号结尾 | The fitted price response determines baseline attraction. Ratings and news modify this attraction through Equation (1). |
| `environment_construction.tex:L45-50` | 多重前置成分和括号 | Daily customer traffic determines the number of potential purchases. A category attraction score determines the purchase probability. |
| `environment_construction.tex:L55-58` | 分号连接两个机制 | A price cut can expand category demand. Its effect on competing products depends on their relative attraction. |
| `environment_construction.tex:L98-101` | 订单和过期规则由分号连接 | Orders reduce cash immediately and arrive after a stochastic delay. Unsold units expire at the end of their shelf life. |
| `environment_construction.tex:L130-134` | 冒号后接长对照从句 | The evaluator reconstructs tool queries and business actions from each trajectory. The first two metrics use these records directly. |
| `environment_construction.tex:L161-163` | 分号连接证据规则 | Orders require fresh inventory, quote, sales, and quality records. Price updates require sales, price, cost, and quality records. |
| `environment_construction.tex:L169-173` | 分号后继续提供原因 | Historical returns provide a delayed signal because supplier quality changes over time. |
| `evaluation_protocol.tex:L27-34` | 一个句子定义全部结果指标 | The endpoint metrics are survival and final net worth. Operational metrics cover sales, refunds, expiration, and demand truncation. |
| `experiment.tex:L18-22` | 分号及括号堆叠 | GPT-5.5 sold 132,200 units and recorded a return rate of 6.5%. Demand exceeded available inventory on 71.5% of trading days. |
| `analysis.tex:L25-33` | 多冒号与括号堆叠 | The archived orders reveal similar sourcing patterns across cash levels. |
| `analysis.tex:L34-42` | 多个分号混合不同实验条件 | Disabling rating feedback reduced the net-worth gap to 1,831. Lower procurement costs offset most additional refunds. |
| `analysis.tex:L52-55` | 冒号引出单模型举例并推断因果 | GLM-5.1 scored 80.7% on pricing and 15.8% on order quantity. Its mean survival was 56.1 days. |
| `analysis.tex:L61-65` | 否定式自辩、冒号、分号 | Under-ordering occurred on 59.6% of eligible lines when available cash exceeded 20,000. |
| `analysis.tex:L132-145` | 一个长句报告三档消融和多个指标 | At the smallest replenishment scale, all six runs ended in bankruptcy. At the intermediate scale, all three quality-first runs completed the horizon. |
| `analysis.tex:L147-152` | 因果从句和分号混合 | Stockout response correlated moderately with survival. Twenty-six of the 51 bankrupt runs retained inventory with positive book value. |
| `limitations.tex:L9-13` | 多重并列与分号 | Weekly validation shows substantial volume error. Daily dynamics and policy rankings may change after recalibration. |

上述缩写文件名均位于 `tex/sections/`。

---

## m14 · MINOR [WRITING] 防御性表达和超出证据的排他式解释

**位置与建议**

| 位置 | 原表述或语义 | 建议改写 |
|---|---|---|
| `experiment.tex:L28-32` | confirming that bottlenecks lie in base model decisions | The six models differed more in mean survival than the three scaffolds. |
| `analysis.tex:L25-26` | rules out cash distress and missing records | Cheapest-quote selection remained frequent among orders placed with high cash balances and recent return records. |
| `analysis.tex:L43-46` | we report this behaviorally ... without separating ... | The prompts include both quality guidance and examples that select the cheapest supplier. |
| `analysis.tex:L61-62` | not merely a by-product of insolvency | Under-ordering also occurred when available cash exceeded 20,000. |
| `analysis.tex:L126-131` | reflects floor compression and solvency priority rather than irrelevance | Supplier scores concentrated between 12% and 24% in 42 of 57 rollouts, limiting variation in the observed sample. |
| `analysis.tex:L134-135` | directly reproduces this pattern | A separate experiment varies sourcing rules and replenishment targets in OR-Composite. |
| `appendix_d.tex:L210-215` | This finding is consistent with ... among bankrupt LLM trajectories | Both sourcing policies failed under the smallest replenishment targets. |
| `appendix_e.tex:L48-49` | Legacy random-number wiring ... | Independent evaluation batches can produce different NumPy draws under the same nominal environment seed. |

应保留真实的局限性和复现风险。修改重点是将其写成直接、可核查的事实。

---

## m15 · MINOR [WRITING] 首次出现的缩写和技术名称需要补充解释

| 位置 | 名称 | 建议 |
|---|---|---|
| `introduction.tex:L75-80` | OR-Composite | *OR-Composite, a rule-based operations research (OR) policy,* |
| `evaluation_protocol.tex:L14-18` | ReAct | *ReAct, a reasoning-and-acting scaffold,* |
| `evaluation_protocol.tex:L15-18` | Reflection | 明确是受 Reflexion 启发的自定义 daily reflection variant |
| `evaluation_protocol.tex:L17-18` | Plan-and-Act | *a daily planning and execution scaffold adapted from Plan-and-Act* |
| `analysis.tex:L29` | pp | 第一次直接写 *percentage point* |
| `analysis.tex:L95-110` | CI | *95% confidence interval (CI)* |
| `appendix_b.tex:L18-29` | Jeffreys upper bound | 简述其为 *a posterior upper bound on the supplier’s return probability* |
| `appendix_d.tex:L30-38` | SD | *standard deviation (SD)* |
| `appendix_e.tex:L37` | API | *application programming interface (API)*，或直接使用 *model call* |
| `appendix_e.tex:L54` | JSON | *JavaScript Object Notation (JSON) tool schemas* |

LLM、SKU、FIFO、KS 在正文中已有展开或明确说明，这些部分处理合格。

---

## m16 · MINOR [WRITING] 附录存在连续 We、被动句和公式说明模板重复

**位置**

- `tex/sections/appendix_a.tex:L155-177`
- `tex/sections/appendix_b.tex:L14-46,L69-87`
- `tex/sections/appendix_c.tex:L92-135,L137-210`
- `tex/sections/appendix_d.tex:L42-66,L168-192,L200-231`

典型形式包括：

- We evaluate ...
- The evaluation uses ...
- We assess ...
- We construct ...
- For product ..., we define ...
- Setting ..., we compute ...
- We reconstruct ...
- We define ...
- We refine ...

这些句子中的主语经常没有承担新的语义信息。

建议将定义对象直接作为主语。

**Appendix A**

> The weekly replay uses historical prices and traffic from 38 stores. Store and temporal splits test whether fitted demand parameters transfer to unseen observations.

**Appendix B**

> A one-sided Jeffreys bound estimates supplier return risk from the preceding 60 days. The policy ranks suppliers by this bound and breaks ties using procurement price and lead time.

**Appendix C**

> Reference demand uses the focal product and all shelved products in its category. A 30-day traffic average determines the customer count. The calculation sets demand noise, rating drift, and news shocks to zero.

**Appendix D**

> The experiment crosses two sourcing rules with three replenishment scales. Both the reorder point and the target inventory level change proportionally.

---

## m17 · MINOR [WRITING] 正文和附录的强调格式缺乏必要性

**位置**

- `tex/sections/introduction.tex:L4`
- `tex/sections/related_work.tex:L4`
- `tex/sections/experiment.tex:L40`
- `tex/sections/analysis.tex:L106`
- `tex/tables/aggregate_main_results.tex:L21`
- `tex/tables/benchmark_comparison.tex:L29`
- `tex/sections/appendix_a.tex:L38,L140,L341,L359`
- `tex/sections/appendix_c.tex:L9,L35,L85`
- `tex/sections/appendix_d.tex:L30,L95,L156`
- `tex/sections/appendix_e.tex:L27`

目前几乎每个图表 caption 的首句都使用粗体。

没有发现大范围的正文句内加粗。表格最优值的粗体具有合理的信息功能，但 caption 首句普遍加粗会造成不必要的视觉强调。

建议统一普通 caption，保留数值排名中有实际作用的格式。

例如：

> Figure 3 reports mean process scores for each model across its evaluated scaffolds and environment seeds.

---

## m18 · MINOR [WRITING] 大写名称与术语使用不统一

**位置**

- `tex/sections/environment_construction.tex:L242-250`
- `tex/sections/appendix_b.tex:L103-106`
- `tex/tables/aggregate_main_results.tex:L17-18`
- `tex/sections/appendix_d.tex:L13-27`

`Privileged Heuristic`、`privileged heuristic`、`OR quality-first`、`Original (return upper bound)` 多次指代相关策略，可能让读者误认为是不同方法。

建议：

- `RetailBench` 和 `OR-Composite` 作为正式名称保留。
- 一般性名称统一为 *the privileged heuristic*。
- 消融策略以 *return-risk sourcing* 和 *cheapest-quote sourcing* 区分。
- 首次说明 OR quality-first 实际使用的是退货风险上界，避免暗示它能直接观察质量。

没有发现严重的独立伪专有名词泛滥问题。

---

## m19 · MINOR [WRITING] Conclusion 缺乏新的综合判断，Future Work 过于笼统

**位置**：`tex/sections/conclusion.tex:L1-11`

当前 Conclusion 再次重复摘要中的 22.7%，结束于通用的 process-level training 和 forecasting tools。

建议用一个明确的研究问题收尾：

> RetailBench evaluates how agents manage inventory, pricing, and supplier selection over repeated trading days. Six of 57 LLM rollouts completed the horizon. Replenishment compliance tracked survival, while controlled reference-policy experiments showed that customer ratings amplified the cost of cheapest-quote sourcing. A useful next step is to test whether targeted order-sizing assistance improves survival under the same information constraints.

---

## m20 · MINOR [WRITING] 破折号与特殊符号专项检查

**位置**：`tex/sections/environment_construction.tex:L16,L64-65,L69,L77,L96`；`tex/sections/appendix_a.tex:L25-27,L104,L147-150,L225`；`tex/sections/analysis.tex:L27,L35,L129`

本次源码检查没有发现正文使用 `---` 进行插叙，也没有发现明确的正文 em dash 滥用。

出现的多数 `--` 属于数值区间、复合关系或统计检验名称，例如：

- `21--60 days`
- `41--43`
- `Kolmogorov--Smirnov`
- `SKU--supplier`

它们与插叙性破折号用途不同，不应机械地全部判为错误。若严格执行零破折号文风，可将区间写为：

> Shelf lives range from 21 to 60 days.

以及：

> The experiments use seeds 41, 42, and 43.

统计检验的标准名称建议保留。

---

## m21 · MINOR [CONTENT] 合成评论文本在当前任务中的作用需要交代

**位置**

- `tex/sections/environment_construction.tex:L74-91`
- `tex/sections/appendix_a.tex:L282-343`

本文合成了 93,727 条评论文本，并用较大篇幅展示评论生成模板。

但正文明确说明 Agent 无法看到评论文本，实际需求由数值评分驱动。

需要说明这些生成文本是否参与评分、评价、环境状态或其他实验。

若当前实验完全不使用评论文本，建议明确该资源的用途，并将 Appendix A.5 的主要篇幅留给会实际影响 Agent 决策的新闻和供应商信息。

---

## m22 · MINOR [WRITING] Equation (20) 的指示函数在文字层出现错误符号

**位置**：`tex/sections/appendix_c.tex:L143-151`；PDF 第 15 页，审稿行 1101；`paper.txt:L1125`

Equation (20) 使用 `\mathbb{1}`，文字层中显示为异常符号 `⊮`。

建议统一为正文已经使用的 `\mathbf{1}`：

\[
S_{3,a}^{\mathrm{sup}}
=
\mathbf{1}\left\{
\theta_{j_ak_at_a}
\geq
\max_{k\in K_a}\theta_{j_akt_a}-10^{-9}
\right\}.
\]

并在最终渲染稿中确认字形。

---

# 七、篇幅分配与叙事结构

## 7.1 当前正文满足八页上限

根据编译稿审稿行号，Conclusion 在第 8 页结束，Limitations 从第 8 页审稿行 620 开始。

**没有发现正文超页。**

但当前篇幅分配存在明显改善空间。

| 部分 | PDF 审稿行 | 当前判断 |
|---|---|---|
| Abstract | 002–032 | 结论过密，机制重复 |
| Introduction | 033–152 | 偏长，贡献列表跨页 |
| Related Work | 153–200 | 总长度合适，近邻讨论不足 |
| Environment & Evaluation | 201–389 左右 | 公式密度高，部分指标缺少直觉 |
| Experimental Setup & Results | 390–474 左右 | 预算公平性和样本说明不足 |
| Analysis | 475–605 左右 | 统计数字过密，机制实验依赖附录 |
| Conclusion | 606–619 | 重复摘要 |
| Limitations | 620 起 | 有价值，但若干关键事实应提前说明 |

## 7.2 推荐的正文重排

| 部分 | 建议篇幅 | 主要调整 |
|---|---:|---|
| Abstract | 0.25 页 | 明确区分观察与干预 |
| Introduction | 1.05 页 | 一个具体经营案例，压缩贡献重复 |
| Related Work | 0.55 页 | 高密度对比四个最近邻 |
| Environment | 1.45 页 | 保留需求模型和反馈机制，增加校准范围 |
| Evaluation | 1.20 页 | 解释四个指标的构造与信息条件 |
| Experiments | 1.45 页 | 主结果、预算、样本覆盖及公平性 |
| Analysis | 1.75 页 | 动作条件分析、反馈消融、早期生存分析 |
| Conclusion | 0.20 页 | 综合发现及明确的下一步研究问题 |
| **总计** | **7.90 页** | 预留少量排版空间 |

最优先的版面调整是压缩 Figure 1、Figure 2 和 Introduction 重复内容，为主文腾出足够的实证空间。

---

# 八、证据与主张的最终核对

| 当前主张 | 审稿判断 | 处理方式 |
|---|---|---|
| GPT-5.5 净资产为 OR-Composite 的 22.7% | **支持**。21,881 / 96,383 与表述一致 | 保留 |
| 只有 6/57 条 LLM 轨迹完成 180 天 | **有正文支持** | 增加配置级完成率 |
| 五个模型的信息获取指标超过 70% | **支持**，Figure 3 可核对 | 保留并明确指标含义 |
| 证据收集到校准决策是主要能力瓶颈 | **证据不足** | C1，补充动作级联合分析 |
| 补货数量错误决定 LLM 生存 | **因果证据不足** | C2，Agent 干预或缩小主张 |
| 最低报价通过评分反馈损害 OR-Composite 净资产 | **较强支持** | 将 Table 11 提至正文 |
| 最低报价是 LLM 长期亏损的主要原因 | **尚未识别** | 区分 Agent 行为与参考策略干预 |
| 模型能力比 scaffold 更重要 | **现有比较不足** | M10，报告配对分析和交互 |
| 可见信息完全相同 | **尚未证明** | M5，补充工具字段矩阵 |
| 真实交易拟合验证了商品交叉价格响应 | **未验证** | M2–M3，增加验证或限定范围 |
| 适量补货改善缺货恢复 | **观察关联有支持** | M7，处理选择和重叠窗口 |
| 两种原始规模下的采购策略全部完成 | **与 Table 12 不一致** | 修正为 3/3 与 2/3 |

---

# 九、达到 ACL Main 的优先修改路径

### Priority 1：修复四项过程指标的构念效度

关联 C1、M6、M7、M8。

利用已有完整轨迹，回答一个能够真正支撑全文动机的问题：

> 在已经获得必要信息的动作中，有多少仍然出现可明确识别的决策错误？

这是当前最值得优先完成的分析。

### Priority 2：建立可归因的经营干预

关联 C2、M9、M11、M12。

将供应商规则、补货时点、数量修正和评分反馈分开。若没有新的 LLM 干预，必须放弃对 LLM 破产原因的确定性结论。

### Priority 3：证明环境设计与参考策略的可信度

关联 M1–M5。

补齐需求模型迁移、客流缩放、供应商参数、评分曲线、信息字段和随机过程说明，并对关键设计进行有限且有针对性的敏感性验证。

### Priority 4：重写新意定位和核心分析

关联 M13–M16。

正面承认邻近工作已经覆盖的内容，围绕本文能够研究的联合经营问题建立新意。将最有解释力的 rating feedback 实验移至正文。

### Priority 5：完成语言与排版收敛

关联 m1–m22。

重点清除重复起句、过长数据句、防御性表述、错误图号、斜体和非必要强调。

---

# 十、最终审稿决定

**Overall 2.5 / 5，Borderline Findings。**

**收敛状态：`NEEDS_REVISION`。**

这篇论文已经体现了较多有价值的 Benchmark 工程和实验工作，但目前研究方法与中心结论之间仍存在两处关键断裂。四项指标的横向分数差不能识别信息利用失败，而参考策略的干预结果不能直接确定 LLM 的失败原因。

我认为本文具备达到 ACL Main 的潜力。最有希望的研究主线是利用可审计的长期经营环境，区分信息获取、实际订单行为和模拟器反馈机制，并用控制实验验证这些机制在什么条件下改变经营结果。

仅完成文字润色预计不足以达到目标线。完成必要的动作级诊断、公平性验证、因果边界修正和环境稳健性研究后，Overall 才有合理机会进入 4 分档。

<!-- SCORECARD_BEGIN -->
```json
{
  "scale": "arr",
  "anchors": [
    {
      "key": "market-bench",
      "venue": "ACL 2026 Main, Long Papers",
      "source": "https://aclanthology.org/2026.acl-long.1853.pdf",
      "acceptance_evidence": "https://aclanthology.org/2026.acl-long.1853/",
      "why_comparable": "直接相邻的零售经营 Agent Benchmark，包含受限资金、采购、零售定价、交易轨迹及经营指标。官方论文集和 Main Conference 名单确认录用，未核实到公开审稿分数或 oral、poster 细分类别。其环境定义、指标设计和经营分析具有直接可比性。评分为本轮独立校准分。",
      "evidence": [
        "https://aclanthology.org/2026.acl-long.1853.pdf#page=1 Introduction，经济限制下的数值与语言决策问题",
        "https://aclanthology.org/2026.acl-long.1853.pdf#page=3 Sections 3.1–3.4，状态、采购、零售与信息结构",
        "https://aclanthology.org/2026.acl-long.1853.pdf#page=5 Sections 3.5–4.1，经营目标、轨迹与实验设置",
        "https://aclanthology.org/2026.acl-long.1853.pdf#page=7 Section 4.3，采购、供货率和利润关联及低活动度混淆",
        "https://aclanthology.org/2026.acl-long.1853.pdf#page=13 Appendices C–D，评价指标定义与数值稳定性",
        "https://aclanthology.org/2026.acl-long.1853.pdf#page=14 Appendices E–H，购买机制和默认实验配置"
      ],
      "scores": {
        "soundness": 3.5,
        "excitement": 4,
        "presentation": 3.5,
        "reproducibility": 4,
        "overall": 4
      }
    },
    {
      "key": "investorbench",
      "venue": "ACL 2025 Main, Long Papers",
      "source": "https://aclanthology.org/2025.acl-long.126.pdf",
      "acceptance_evidence": "https://aclanthology.org/2025.acl-long.126/",
      "why_comparable": "真实数据驱动的长期经济决策 Agent Benchmark，包含部分可观测环境、信息处理、连续决策、参考策略和多种经营结果指标。官方论文集和 Main Conference 名单确认录用，未核实到公开审稿分数或 oral、poster 细分类别。主要用于校准任务形式化、实验协议及复现说明。",
      "evidence": [
        "https://aclanthology.org/2025.acl-long.126.pdf#page=1 Introduction，长期金融决策与信息时效性",
        "https://aclanthology.org/2025.acl-long.126.pdf#page=3 Section 2.1，观察、记忆和行动处理",
        "https://aclanthology.org/2025.acl-long.126.pdf#page=4 Sections 2.2–3.2，决策过程与环境组成",
        "https://aclanthology.org/2025.acl-long.126.pdf#page=5 Sections 3.2–4.1，数据来源、时间划分、模型版本和实验规则",
        "https://aclanthology.org/2025.acl-long.126.pdf#page=6 Section 4，结果分析与任务时间窗口",
        "https://aclanthology.org/2025.acl-long.126.pdf#page=11 Appendix A，记忆与检索参数",
        "https://aclanthology.org/2025.acl-long.126.pdf#page=16 Appendix G，实际输入、提示和输出案例"
      ],
      "scores": {
        "soundness": 3.5,
        "excitement": 3.5,
        "presentation": 3.5,
        "reproducibility": 4,
        "overall": 4
      }
    }
  ],
  "comparisons": [
    {
      "title": "STOCKTAKE: Measuring the Gap Between Perception and Action in LLM Agents with a Fair Oracle",
      "venue_year": "arXiv 2026, first public 2026-07-15",
      "source": "https://arxiv.org/pdf/2607.13618",
      "access": "full_text",
      "overlap": "部分可观测库存控制、隐藏供应链状态、Agent 信息识别与实际行动的差距、参考策略和缺货诊断。其 Equation (2) 计算正确识别风险条件下的缺货概率。",
      "our_delta": "扩展到多 SKU 联合经营，增加工具检索日志、内生定价需求、供应商质量和评分反馈。本文的检索覆盖率没有直接测量对隐状态的正确认识。",
      "relation": "partial_overlap",
      "dims_affected": [
        "soundness",
        "excitement",
        "presentation"
      ],
      "evidence": [
        "https://arxiv.org/pdf/2607.13618#page=3 Section 3，库存决策和隐藏过程",
        "https://arxiv.org/pdf/2607.13618#page=6 Section 4，Bayes-filter reference 与信息假设",
        "https://arxiv.org/pdf/2607.13618#page=7 Equation (2)，条件化的 knowing-doing rate",
        "https://arxiv.org/pdf/2607.13618#page=8 Section 5，正确诊断与行动以及严重程度混淆",
        "tex/sections/environment_construction.tex:L130-240",
        "tex/sections/experiment.tex:L49-68"
      ]
    },
    {
      "title": "AI Agents for Inventory Control: Human-LLM-OR Complementarity",
      "venue_year": "arXiv 2026, first public 2026-02-13",
      "source": "https://arxiv.org/pdf/2602.12631",
      "access": "full_text",
      "overlap": "多周期库存管理、需求与交付时间不确定性、真实数据实例、数据驱动 OR 策略和 LLM 订单校准问题。论文已包含 LLM、OR、OR-to-LLM 和 LLM-to-OR 对照。",
      "our_delta": "将单品外生需求控制扩展到同店多商品竞争、定价、持续现金压力、易腐库存和供应商反馈，并增加行动前证据审计。",
      "relation": "partial_overlap",
      "dims_affected": [
        "soundness",
        "excitement",
        "reproducibility"
      ],
      "evidence": [
        "https://arxiv.org/pdf/2602.12631#page=2 Introduction，四类 LLM 与 OR 组合方案",
        "https://arxiv.org/pdf/2602.12631#page=6 Section 3，单产品有限期问题",
        "https://arxiv.org/pdf/2602.12631#page=7 Section 3，需求、交付、丢失销售和 capped base-stock policy",
        "https://arxiv.org/pdf/2602.12631#page=8 Section 3，Agent 可见信息及组合方法",
        "tex/sections/appendix_b.tex:L4-101",
        "tex/sections/analysis.tex:L57-68"
      ]
    },
    {
      "title": "CoffeeBench: Benchmarking Long-Horizon LLM Agents in Heterogeneous Multi-Agent Economies",
      "venue_year": "arXiv 2026, first public 2026-06-15",
      "source": "https://arxiv.org/pdf/2606.16613",
      "access": "full_text",
      "overlap": "长周期经营、异质供应、商品采购、可过期库存、价格敏感需求、天气及节庆冲击、消费者忠诚度、固定经营成本和规则策略。",
      "our_delta": "注重单店商品之间的选择与竞争，使用交易记录拟合商品价格响应，并将批次质量联系到顾客评分和后续需求。",
      "relation": "partial_overlap",
      "dims_affected": [
        "excitement",
        "presentation",
        "reproducibility"
      ],
      "evidence": [
        "https://arxiv.org/pdf/2606.16613#page=5 Sections 3.3–3.5，交易、消费者需求、库存和财务约束",
        "https://arxiv.org/pdf/2606.16613#page=17 Appendix D.2，商品价格、零售商份额、忠诚度和事件参数",
        "tex/sections/related_work.tex:L12-15",
        "tex/sections/environment_construction.tex:L23-104",
        "tex/tables/benchmark_comparison.tex:L16-19"
      ]
    },
    {
      "title": "MerchantBench: Benchmarking LLM Agents for Long-Term Coherence in E-Commerce Operations",
      "venue_year": "arXiv 2026, first public 2026-07-31",
      "source": "https://arxiv.org/pdf/2607.28956",
      "access": "full_text",
      "overlap": "真实商品需求轨迹、供应商事件、商家经营工具、价格变化、资金承诺、延迟订单结果及评分影响后续订单到达。",
      "our_delta": "商店主动持有与补充库存，订单可能过期，供应商批次质量通过 SKU 评分影响未来需求，同时引入店内商品选择机制和补货过程评价。",
      "relation": "partial_overlap",
      "dims_affected": [
        "excitement",
        "presentation",
        "soundness"
      ],
      "evidence": [
        "https://arxiv.org/pdf/2607.28956#page=3 Product Catalog、Upstream Supplier Simulation 与 Equation (3)",
        "https://arxiv.org/pdf/2607.28956#page=4 Order Level Simulation、Order Lifecycle 和 Agent Interaction",
        "tex/sections/related_work.tex:L12-15",
        "tex/sections/environment_construction.tex:L68-104",
        "tex/tables/benchmark_comparison.tex:L17-19"
      ]
    }
  ],
  "literature_checked": [
    {
      "title": "Market-Bench: Benchmarking Large Language Models on Economic and Trade Competition",
      "venue_year": "ACL 2026 Main, first public 2026-04-07",
      "source": "https://aclanthology.org/2026.acl-long.1853.pdf",
      "access": "full_text",
      "used_for": "anchor",
      "note": "主要录用锚点，也是 M13 建议补引的零售采购、定价和经营评价近邻。官方录用页为 https://aclanthology.org/2026.acl-long.1853/ 。"
    },
    {
      "title": "INVESTORBENCH: A Benchmark for Financial Decision-Making Tasks with LLM-based Agent",
      "venue_year": "ACL 2025 Main",
      "source": "https://aclanthology.org/2025.acl-long.126.pdf",
      "access": "full_text",
      "used_for": "anchor",
      "note": "用于校准部分可观测经济决策形式化、数据划分、实验协议与附录复现说明。官方录用页为 https://aclanthology.org/2025.acl-long.126/ 。"
    },
    {
      "title": "STOCKTAKE: Measuring the Gap Between Perception and Action in LLM Agents with a Fair Oracle",
      "venue_year": "arXiv 2026, first public 2026-07-15",
      "source": "https://arxiv.org/pdf/2607.13618",
      "access": "full_text",
      "used_for": "comparison",
      "note": "已直接研究库存 Agent 的诊断与行动差距，其条件指标、参考策略的信息假设和严重程度混淆分析与 C1、M5、M13 直接相关。"
    },
    {
      "title": "AI Agents for Inventory Control: Human-LLM-OR Complementarity",
      "venue_year": "arXiv 2026, first public 2026-02-13",
      "source": "https://arxiv.org/pdf/2602.12631",
      "access": "full_text",
      "used_for": "comparison",
      "note": "核实其多期单品库存设定、真实数据实例、订单数量控制与 OR 和 LLM 组合基线，支持对 C2、M13 中增量范围的判断。"
    },
    {
      "title": "CoffeeBench: Benchmarking Long-Horizon LLM Agents in Heterogeneous Multi-Agent Economies",
      "venue_year": "arXiv 2026, first public 2026-06-15",
      "source": "https://arxiv.org/pdf/2606.16613",
      "access": "full_text",
      "used_for": "citation_check",
      "note": "核实其易腐库存、价格竞争、零售商忠诚度与外部需求冲击。M13 和 M16 建议将本文差异具体限定为同店商品竞争、交易拟合与批次评分反馈。"
    },
    {
      "title": "MerchantBench: Benchmarking LLM Agents for Long-Term Coherence in E-Commerce Operations",
      "venue_year": "arXiv 2026, first public 2026-07-31",
      "source": "https://arxiv.org/pdf/2607.28956",
      "access": "full_text",
      "used_for": "citation_check",
      "note": "Equation (3) 与 dropshipping 机制确认真实需求和商店评分反馈已有直接先例，本文的主动补货、易腐库存与批次质量具有独立增量。"
    }
  ],
  "dimensions": {
    "soundness": {
      "score": 2.5,
      "anchor_score": 3.5,
      "vs_anchor": "below",
      "ours_evidence": [
        "tex/sections/environment_construction.tex:L130-240",
        "tex/sections/experiment.tex:L49-68",
        "tex/sections/analysis.tex:L19-85",
        "tex/sections/analysis.tex:L114-152",
        "tex/sections/appendix_a.tex:L140-177",
        "tex/sections/appendix_d.tex:L168-231"
      ],
      "anchor_evidence": [
        "https://aclanthology.org/2026.acl-long.1853.pdf#page=7 Section 4.3，经营指标、参与程度与低活动度混淆",
        "https://aclanthology.org/2026.acl-long.1853.pdf#page=13 Appendices C–D，指标构造依据及不稳定性处理",
        "https://aclanthology.org/2025.acl-long.126.pdf#page=4 Section 2.2，行动和评价目标定义",
        "https://aclanthology.org/2025.acl-long.126.pdf#page=5 Sections 3.3–4.1，评价及基线协议"
      ],
      "rationale": "本文参考策略的评分反馈消融具有较强机制证据，但四个不同分母的分数无法定位信息使用失败，LLM 生存因果主张超出相关性与 OR 干预的共同支持范围。需求验证、库存决策构念和生存统计还存在关键缺口，因此低于两个锚点。",
      "linked_issues": [
        "C1",
        "C2",
        "M1",
        "M2",
        "M3",
        "M5",
        "M6",
        "M7",
        "M8",
        "M9",
        "M10",
        "M11",
        "M12"
      ]
    },
    "excitement": {
      "score": 3.5,
      "anchor_score": 4,
      "vs_anchor": "below",
      "ours_evidence": [
        "tex/sections/introduction.tex:L29-80",
        "tex/sections/related_work.tex:L12-19",
        "tex/sections/environment_construction.tex:L23-104",
        "tex/sections/appendix_d.tex:L168-198",
        "tex/tables/benchmark_comparison.tex:L12-33"
      ],
      "anchor_evidence": [
        "https://aclanthology.org/2026.acl-long.1853.pdf#page=2 Introduction，语言与经营限制的联合问题",
        "https://aclanthology.org/2026.acl-long.1853.pdf#page=4 Sections 3.2–3.4，采购与消费者选择的联合机制",
        "https://aclanthology.org/2025.acl-long.126.pdf#page=2 Introduction，跨任务金融决策评价的明确增量",
        "https://arxiv.org/pdf/2607.13618#page=7 Equation (2)，条件化的识别与行动差距",
        "https://arxiv.org/pdf/2607.28956#page=4 Equation (3) 及评分反馈",
        "https://arxiv.org/pdf/2606.16613#page=5 Section 3.4，价格与消费需求",
        "https://arxiv.org/pdf/2602.12631#page=7 Section 3，库存控制与 OR 策略"
      ],
      "rationale": "联合真实商品需求、主动补货、易腐库存和供应商反馈的环境具有研究价值，与 INVESTORBENCH 的问题价值评分相当。最接近的四篇工作已经分别覆盖信息与行动差距、库存控制、价格交互和评分反馈，当前稿尚未充分展示联合机制带来的独有发现，因此低于主要锚点 Market-Bench 的 4 分。",
      "linked_issues": [
        "C1",
        "C2",
        "M3",
        "M4",
        "M13",
        "M16"
      ]
    },
    "presentation": {
      "score": 3,
      "anchor_score": 3.5,
      "vs_anchor": "below",
      "ours_evidence": [
        "tex/sections/abstract.tex:L1-23",
        "tex/sections/introduction.tex:L11-123",
        "tex/sections/related_work.tex:L1-19",
        "tex/sections/environment_construction.tex:L165-215",
        "tex/sections/analysis.tex:L25-46",
        "tex/sections/analysis.tex:L126-152",
        "paper.txt:L222-236"
      ],
      "anchor_evidence": [
        "https://aclanthology.org/2026.acl-long.1853.pdf#page=3 Figure 2 和 Section 3，具体采购与交易流程",
        "https://aclanthology.org/2026.acl-long.1853.pdf#page=7 Section 4.3，分机制讨论经营结果",
        "https://aclanthology.org/2025.acl-long.126.pdf#page=4 Figure 2 与 Section 2.2，工作流程及形式化目标",
        "https://aclanthology.org/2025.acl-long.126.pdf#page=16 Appendix G，实际交互案例"
      ],
      "rationale": "正文符合八页上限，章节安排和主要公式整体可读。Introduction 重复、分析段长句、信息口径切换、图中章节错位及示意图抽象化削弱叙事。最强机制实验位于附录，正文关键结论的证据组织低于锚点。",
      "linked_issues": [
        "M14",
        "M15",
        "M16",
        "m1",
        "m2",
        "m3",
        "m4",
        "m5",
        "m6",
        "m7",
        "m9",
        "m12",
        "m13",
        "m14",
        "m15",
        "m16",
        "m17",
        "m18",
        "m19",
        "m20",
        "m22"
      ]
    },
    "reproducibility": {
      "score": 2.5,
      "anchor_score": 4,
      "vs_anchor": "below",
      "ours_evidence": [
        "tex/sections/appendix_a.tex:L51-89",
        "tex/sections/appendix_a.tex:L223-269",
        "tex/sections/appendix_a.tex:L346-360",
        "tex/sections/appendix_b.tex:L14-99",
        "tex/sections/appendix_c.tex:L50-88",
        "tex/sections/appendix_d.tex:L30-64",
        "tex/sections/appendix_e.tex:L31-57"
      ],
      "anchor_evidence": [
        "https://aclanthology.org/2026.acl-long.1853.pdf#page=6 Section 4.1，初始化以及重复运行",
        "https://aclanthology.org/2026.acl-long.1853.pdf#page=12 Appendix B，采购输入输出与提示实例",
        "https://aclanthology.org/2026.acl-long.1853.pdf#page=14 Appendices E–H，生成参数、运行配置、供应商报价",
        "https://aclanthology.org/2025.acl-long.126.pdf#page=5 Sections 3.2–4.1，模型版本、重复实验与结果选择",
        "https://aclanthology.org/2025.acl-long.126.pdf#page=11 Appendix A，具体检索参数",
        "https://aclanthology.org/2025.acl-long.126.pdf#page=16 Appendix G，交互记录实例"
      ],
      "rationale": "本文给出了不少公式和固定参数，但缺少供应商生成规则、各品类评分参数、历史初始化、关键工具返回字段、完整行为示例以及可靠的随机配对说明。57 与 19 条轨迹的覆盖关系不清。双盲审查未访问外部代码，因此评分仅依据论文自身可核实的复现信息。",
      "linked_issues": [
        "M1",
        "M2",
        "M4",
        "M5",
        "M8",
        "M9",
        "M10",
        "M11",
        "M12",
        "m8",
        "m9",
        "m10",
        "m11",
        "m21"
      ]
    }
  },
  "overall": 2.5,
  "overall_if_pending_results_hold": null,
  "confidence": 4,
  "verdict": "NEEDS_REVISION",
  "gap_to_accept": [
    {
      "action": "将检索与实际决策在同一动作集合上配对，报告条件质量、有效样本与分层不确定性。验证三项决策代理和缺货响应的构念效度，避免比较异质分数后直接推断能力流失。",
      "issues": [
        "C1",
        "M6",
        "M7",
        "M8",
        "m11"
      ],
      "expected_gain": "soundness 2.5 -> 3.5，excitement 3.5 -> 4"
    },
    {
      "action": "通过 LLM 订单数量和供应商选择的受控干预识别失败机制，或严格限定已有相关性与 OR 消融的结论范围。增加固定早期窗口、重复测量与提示诱导检查。",
      "issues": [
        "C2",
        "M9",
        "M10",
        "M11",
        "M12"
      ],
      "expected_gain": "soundness 3.5 -> 4，完成机制干预后有机会将 overall 提至 3.5 以上"
    },
    {
      "action": "明确单品拟合到联合需求的迁移，补齐销量比例及交叉价格验证边界，报告客流、评分反馈和供应商生成机制的关键敏感性。提供完整参数、工具字段和随机流说明。",
      "issues": [
        "M1",
        "M2",
        "M3",
        "M4",
        "M5",
        "M12",
        "m8",
        "m9",
        "m10"
      ],
      "expected_gain": "reproducibility 2.5 -> 4，支持 soundness 达到 4"
    },
    {
      "action": "补引 Market-Bench，直接比较 STOCKTAKE、InventoryBench、CoffeeBench 和 MerchantBench。突出联合环境能够识别的经营机制，并将最有解释力的评分反馈消融移入正文。",
      "issues": [
        "M13",
        "M14",
        "M16",
        "m4",
        "m7"
      ],
      "expected_gain": "excitement 3.5 -> 4，presentation 3 -> 3.5"
    },
    {
      "action": "压缩 Introduction 的重复贡献，重写 Analysis 的超长数据句，纠正 Figure 2 节号、样本与完成率口径，补齐首现解释并统一指标和策略术语。",
      "issues": [
        "M14",
        "M15",
        "M16",
        "m1",
        "m2",
        "m3",
        "m5",
        "m6",
        "m12",
        "m13",
        "m14",
        "m15",
        "m16",
        "m17",
        "m18",
        "m19",
        "m20",
        "m22"
      ],
      "expected_gain": "presentation 3.5 -> 4，结合前四项修订后 overall 2.5 -> 4"
    }
  ]
}
```
<!-- SCORECARD_END -->
