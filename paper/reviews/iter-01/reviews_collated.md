# Paper Review Iteration `iter-01` (Independent Review)

Generated: 2026-12-28T16:06:37

## Exemplar-Anchored Scores

| Reviewer | Overall | If pending hold | soundness (ours/anchor, vs) | excitement (ours/anchor, vs) | presentation (ours/anchor, vs) | reproducibility (ours/anchor, vs) | Conf. | Verdict | Anchors | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| Claude Fable 5.2 | 2.5 | - | 2.5 / 3.5, below | 3.5 / 3.5, on_par | 3 / 4, below | 3 / 4, below | 4 | NEEDS_REVISION | crmarena-naacl2025=4, coffeebench-neurips2026=4 | `ok` |
| Codex 6.3 Astra | 2.5 | - | 2.5 / 3.5, below | 3.5 / 4, below | 3 / 3.5, below | 2.5 / 4, below | 4 | NEEDS_REVISION | marketbench=4, longds=4, enterprisebench=3 | `ok` |

(details and validation warnings: `scores_summary.md`)

| Reviewer | Requested Model | Actual Model | Session Mode | Status | Response File |
|---|---|---|---|---|---|
| Claude Fable 5.2 (`fable`) | `claude-fable-5-2` | `claude-fable-5-2` | fresh | `ok` | `raw/fable/round-01-response.md` |
| Codex 6.3 Astra (`astra`) | `gpt-6.3-astra` | `gpt-6.3-astra` | fresh | `ok` | `raw/astra/round-01-response.md` |

## Claude Fable 5.2 (`fable`)

# RetailBench 审稿意见(iter-01,Claude Fable 5.2)

**结论:Borderline Findings(Overall 2.5),`NEEDS_REVISION`。** 问题有价值、工程量大、披露诚实,但两条 headline 结论的证据链都有缺口。多数缺口可通过收缩 Claim、从日志重算指标和重跑参考策略补上,仅 C1 的提示词对照需要少量新 LLM 运行。

审稿说明:
- 论文无 `\tbd{}` 占位,`overall_if_pending_results_hold` 为 null。
- `tex/main.tex:L74-87` 含作者署名块。编译稿在 review 模式下已匿名,我未使用该信息。
- 检索基准名会返回同名公开预印本,我未打开(ARR 允许预印本)。
- 读到的文件和网页中没有试图指挥审稿人的文字。
- AutoVend(arXiv 2610.36980)的 PDF 未能解析,未作为证据。

## CRITICAL

**C1 [CONTENT] “cheapest-quote sourcing 侵蚀长期利润”被提示词污染,因果证据只来自参考策略。**
- 位置:`abstract.tex:L21-23`;`introduction.tex:L95-101, L117-122`;`analysis.tex:L34-46`;`appendix_e.tex:L25, L58-62`;`limitations.tex:L18-21`;Figure 1(b) 的 “Short-horizon decision”。
- 根因有三层:
  1. `execute_code` 工具描述写着 “Find cheapest supplier for target SKUs”,Plan-and-Act 执行提示写着 “Prefer explicit loops when choosing the cheapest supplier”。55.7% 的最低价采购可能只是照抄示例。正文自己承认无法区分(`analysis.tex:L43-46`),摘要、Figure 1 和结论却仍把它定性为 agent 的 “short-horizon” 瓶颈。
  2. “评分介导的需求损失”只在 OR-Composite 的 2×2 消融上成立(`appendix_d.tex:L97-114`)。LLM 侧只有 S3sup 与存活天数的相关(+0.08 / −0.26)和四个点的描述性共变(`analysis.tex:L142-145`)。
  3. 损失幅度由人工设定的评分曲线决定(`appendix_a.tex:L189-194`)。按 g_c 公式,X_c=1.25 时评分从 4.5 降到 3.5 约使吸引力少 0.75。报价与质量 θ 的生成关系全文未写。
- 另外,论文自己的 0.25× 消融显示,破产主导时采购规则几乎不影响结果,而 51/57 个 LLM rollout 都破产了。
- 改法(二选一):
  - `[NEED-NEW-EXPERIMENT]` 至少对 GPT-5.5 ReAct 与 DeepSeek Plan-and-Act 两个存活配置 × 3 seeds,删去或中性化 cheapest 示例后重跑。再加一个 LLM 侧干预:只把 `place_order` 的供应商替换为 OR 规则,其余动作不变。
  - 或收缩 Claim,并在附录给出报价–质量相关系数和评分曲线尺度的敏感性(只需重跑参考策略)。
- 示范改写(摘要末句):"Agents choose the cheapest quote on 55.7% of order lines under a harness whose code examples mention cheapest-supplier selection. A controlled ablation on the reference policy shows that this sourcing rule removes 89% of net worth through the rating-to-demand link."

**C2 [CONTENT] 核心论点“证据已收集但转化不成行动”所依赖的指标存在效度缺口。**
- (a) S2 的新鲜度窗口为 1/7/30 天(`appendix_c.tex:L52-70`),但每个交易日都开新对话(`appendix_e.tex:L32-34`),超过 50k token 还会裁剪最早轮次(`L38-42`)。六天前查过的销售记录计入“已收集”,决策时却不在上下文里。因此 “evidence available but not used” 有一个未排除的解释:证据在行动时并不可见。
- (b) `execute_code` 内的 helper 查询是否计入 Q_t 和 v_ae,全文未写。S1 排除全店列表(`environment_construction.tex:L138-140`),用 `view_inventory` 一次看全店的策略得 0 分。GLM-5.1 的 25.3% 可能反映的是工具风格。
- (c) S3qty 和 S4 的参考需求把评分漂移与新闻置零(`environment_construction.tex:L175-182`)。而论文自己的消融显示,评分通道可使销售额从 377.2k 降到 206.9k。大量采购低价货的 LLM 真实需求远低于 d̂,按真实需求正确订货会被判为 under-order。两个“独立瓶颈”因此经由指标耦合。“达标”订单仍有 34.2% 断货,“不足”订单为 44.5%(`analysis.tex:L66-68`),这条判据的区分度有限。
- (d) “75.4 → 68.0 → 42.1 → 20.9 的骤降”(`experiment.tex:L51-54`)比较的是不同量纲。S1/S2 是合规率,参考策略按构造得 100。S3/S4 上同信息的 OR 策略也只有 74.4 和 56.9。
- 改法(全部可从日志重算):
  - 增报“行动时证据仍在上下文或 notes 中”的 S2 变体,并说明 execute_code 的计数规则。
  - 增报含 ρrev 与 ρnews 的 d̂ 版本的 S3qty 和 S4(两者都在 x_t 中)。
  - S3/S4 以 OR-Composite 归一化后再做跨阶段比较。
- 示范改写:"GPT-5.5 reaches 82% of OR-Composite's decision-quality score and 56% of its stockout-response score, while meeting the evidence checklist on 98.6% of actions."

## MAJOR

**M1 [CONTENT] 分析单位混乱,“19 archived trajectories”从未定义。**
- 位置:`analysis.tex:L19-33, L58-65, L75-78`;`appendix_c.tex:L32-37`;`appendix_e.tex:L27, L52`。
- 主实验是 57 个 rollout,而 5,172 条订单、3,341 次调价、1,514 个断货事件都来自“19 条归档轨迹”。从 “both 180-day runs” 和单值 min cash 推断,似乎是每个配置只归档一个 seed,即事件级证据只覆盖三分之一样本,选取规则不明。
- “both cash-unconstrained 180-day LLM runs”与 “6 of 57 reach day 180” 不对应。min cash 5,599 也难称 unconstrained。
- 行级汇总与 rollout 均值混用:53.7% 对 41.3%,差 12 个点。
- 55.7% 同时出现在三处(最低价占比、连续质量的随机基线、OR 的 adequate order 占比),请核对。
- 改法:明确归档子集和选取规则;补一张 19 行的逐配置表(Days、NW、S1–S4、完成数);事件级统计统一口径。

**M2 [CONTENT] 同一确定性策略、同一组 seed 的数字不可复现。**
- OR-Composite 原始策略净值有四个版本:96,383(Table 1)、98,154(Table 10)、94,333(Table 11)、96,007(Table 12)。
- cheapest 版本为 11,068、10,334、8,014。Table 11 是 3/3 存活,Table 12 是 2/3(179.7 天),`analysis.tex:L140-141` 仍写 “both survive”。
- 根因是 `appendix_e.tex:L48-49` 承认的 RNG 不可复现。这直接削弱 “run on the same three environment and news seeds”(`evaluation_protocol.tex:L8-11`)。
- 改法:修复 RNG,统一重跑全部参考策略与消融(无 LLM 成本),全文只保留一组对照数字。

**M3 [CONTENT] “订货量校准 govern 早期存活”是相关性证据配因果措辞。**
- 位置:`analysis.tex:L5-6, L114-141`;`appendix_d.tex:L119-124`;Table 1、Table 2。
- 缺空策略基线。按日租 600、初始现金 30,000 和连续 5 天负现金规则推算,什么都不做约存活 55 天、净值约 −3,000。GLM-5.1(56.1 天)、Qwen(58.9)、MiniMax(63.4)与之持平,Grok(43.3)更差。存活天数对“能力”非单调,作为 Table 2 唯一因变量不合适。
- 统计处理不足:rollout 按模型和 seed 聚类,却被当作独立样本做 bootstrap;180 天处右删失;Within 列无置信区间;“Seeds” 列未定义。还有反向因果:活得久的 run 有更多稳态订单行。
- §5 开头承诺分析 “survival and profitability”,Table 2 只有 survival。
- 0.25× 消融被称为 “directly reproduces” 负相关,但 quality-first 实际多活 5.3 天(89.0 对 83.7),方向相反。
- 改法:加 do-nothing 基线和净值相关;用按模型聚类的 bootstrap 或混合效应模型;把 “govern” 改为 “tracks”;删去 “directly reproduces”。

**M4 [CONTENT] 模型间比较不公平,“瓶颈不在 scaffold”结论过强。**
- 位置:`evaluation_protocol.tex:L19-24`;`appendix_e.tex:L35-36`;`experiment.tex:L24-32`;Table 1 caption。
- GPT-5.5 只跑 ReAct、用默认采样(n=3)。其余六个模型用 temperature 0.6、top-p 0.95、presence penalty 1.1(n=9)。presence penalty 1.1 对重复输出 SKU 编号和数字的工具调用可能有害,论文未给理由。
- 模型版本、推理档位、API 日期全缺。
- Table 1 的 ± 对 GPT-5.5 是 seed 方差,对其余模型是 seed 加 scaffold 的混合方差。
- “confirming that bottlenecks lie in base model decisions rather than scaffolding”只比较了极差(6 组对 3 组)。而 DeepSeek 似乎只有 Plan-and-Act 配置跑完 180 天,Plan-and-Act 的平均净值也是另两者的约 6 倍(4,050 对 651 和 563)。
- 改法:补逐配置表;报告 model × scaffold 交互;改为 "Scaffold means differ by less than the between-model spread";说明采样参数来源,或补一组统一参数的对照。

**M5 [CONTENT] “identical information access”表述过强,特权参考的角色不清。**
- 位置:`experiment.tex:L15`;`appendix_b.tex:L5-8, L22-24, L59-63`;`appendix_d.tex:L34-37`。
- OR-Composite 的规则把模拟器机理写了进去(退货率上界优先于报价)。这是设计者知识,不只是“同样的记录”。
- 它的需求估计剔除 “recorded stockout” 日,而该事件由潜变量 D_jt 定义。LLM 的工具是否能看到这个标记,未说明。
- 超参 “not tuned on seeds 41–43”,但没说在什么上调过。
- 特权启发式与 OR-Composite 的规则和信息同时不同,无法解释两者差距。Table 10 的 “supplier-rating proxy” 用的是 LLM 看不到的供应商级评分。
- 近邻 STOCKTAKE 明确披露了同类不对称(其 oracle 使用真实生成参数)。
- 改法:写明哪些信号 LLM 可见;加“同一规则、有无特权信息”的成对对照;改写为 "OR-Composite reads the same tool-visible records and encodes designer knowledge of the payoff structure."

**M6 [CONTENT] “data-grounded”的范围大于证据。**
- 位置:`abstract.tex:L8-12`;`environment_construction.tex:L23-66`;`appendix_a.tex:L40-71, L112-165`。
- 拟合的是逐商品独立的二元 logit(Eq. 11)。品类耦合(指数 3 的聚合和份额分配)完全是设计的。引用 McFadden 和 MCI 文献容易让人误以为做了联合份额估计。
- 估计方法、是否有门店固定效应、促销内生性都未写。只用正销量观测会造成截断偏差。季节项只进入价格斜率,不进入截距,没有理由说明。
- 保真度指标偏弱:模拟销量只有真实的 42–45%(样本内 0.315);时间切分自价斜率 −1.21 对 −3.21;交叉价格系数相关 0.24–0.40(样本内 0.123);符号一致率 58–65%;C2ST AUC 0.66。
- 正负各 50.00% 的交叉弹性是两品类商品加 G≪1 的机械结果:强势商品降价会抬高弱势商品销量。这与系统提示里的 “substitute/cannibalize” 相反。
- 评估版本中 5 个柔顺剂 SKU 被标为 Frozen Entrees,且 S3qty 与 S4 使用不同的品类映射(`appendix_c.tex:L136-139`)。
- 19 个品类和 96 个 SKU 的清单缺失。Dominick's 的日化品被赋予 21–60 天保质期,并称 “perishable”。
- 改法:把数据支撑的部分限定为 "own-price slopes, baseline appeal, and traffic are estimated from scanner data";修复标签后重跑参考策略并统一映射;补品类表。

**M7 [CONTENT] 新意定位对最近邻交代不足。**
- 位置:`related_work.tex:L14, L18-19`;`introduction.tex:L31-33`;Table 3。
- STOCKTAKE(arXiv,2026-07)已提出“感知–行动差距 + 同观测公平 oracle”,有隐藏可靠性的最便宜 spot 供应商,并报告 knowing-doing rate。本文只用一句 “Bayesian oracles” 带过。
- AIM-Bench 已有逐期“距最优订货量”的过程指标。
- CoffeeBench 有隐藏可靠性的供应商、过期和两个规则基线。
- Vending-Bench 的需求含品类多样性乘子,说它 “treat product demands independently” 不准确。
- 本文的真实增量是:内生的价格–评分–需求回路、定价与采购与补货的联合评估、基于工具调用审计的 S1/S2。请明确写出与 STOCKTAKE 的差别(对方按 rationale 文本评感知,动作空间无定价,隐状态与动作无关)。
- 可补引通用的 knowing-doing gap 文献(Schmied et al.,我只读了摘要)。

**M8 [CONTENT] 若干建模组件没有任何实验证据;S4 不是独立“阶段”。**
- 新闻:Figure 1 和 Table 3 把它当卖点,但没有“agent 是否阅读或利用新闻”的分析,也没有关闭新闻的消融。合成新闻能否被读出方向与强度,也未验证。
- 评论:93,727 条合成评论不对 agent 暴露(Table 6),却占了 Table 4 一行和 Figure 4 半幅。
- S4 用的是与 S3qty 相同的 Eq. 8 判据,只是限定在断货之后。称为第四“stage”和 “anomaly response” 都偏大。
- stockout-day rate 已饱和失效:特权策略 70.7%,GPT-5.5 71.5%。建议换成 lost-sales share。
- S4=NA 的 rollout 被剔除(n=55),且要求完整 7 天窗口,是以存活为条件的选择。

**M9 [WRITING] 正文不自洽,关键证据全在附录,§5.1 是数字墙。**
- 两条 headline 的证据(Figure 5、Table 8、Tables 10–12)和定位表(Table 3)都在附录。正文 Figure 1 和 Figure 2 是图标和方块示意,信息密度低。
- Figure 2 标注 “§3.2 / §3.3”,实际是 §3.1 / §3.2。
- `analysis.tex:L25-33` 一句约 110 词、12 个数字;`L34-42` 和 `L132-141` 同样。
- 改法:Figure 1 与 Figure 2 合并为一张;把 Figure 5 和压缩后的 Table 11/12 移入正文;§5.1 的分层数字改成小表。正文每段保留一个结论句和两三个数字。
- 示范改写:"Cheapest-quote sourcing persists when cash is ample. With at least 20,000 in cash, agents still choose the cheapest quote on 51.1% of order lines."

**M10 [WRITING] 防御性表述与内部工程用语贯穿全文。**
- 防御性表述:
  - `analysis.tex:L43-46` “without separating inference failure from…”
  - `analysis.tex:L61` “not merely a by-product of insolvency”
  - `analysis.tex:L126-128` “rather than irrelevance of sourcing quality”
  - `experiment.tex:L21-22` “(though the privileged heuristic similarly…)”
  - `environment_construction.tex:L214-215` “though pre-delivery stockout risk still…”
  - `appendix_a.tex:L128-133, L164-165`;`appendix_b.tex:L59-63`;`appendix_c.tex:L47-50, L97-99, L115-116`;`appendix_d.tex:L43-45, L130-132`
- 内部用语:“archived trajectories”“legacy five-SKU category mapping”“evaluated build”“independent ablation batch”“Legacy random-number wiring”“stored under directory 15”(`appendix_a.tex:L62-63`)。
- 改法:能修的先修(M2、M6),其余以正面陈述范围,限制集中放在 Limitations。
- 示范改写:
  - "These factorials measure the environment's payoff structure on OR-Composite."
  - "Under-ordering occurs on 59.6% of order lines placed with at least 20,000 in cash."

## MINOR

**m1 [WRITING] 斜体。** `environment_construction.tex:L169, L175` 的三处 `\textit{}`。改为 "Top-quality sourcing ($S_3^{\mathrm{sup}}$) is the share of…"。

**m2 [WRITING] 冒号和分号串联。**
- 位置:`abstract.tex:L21`;`conclusion.tex:L10`;`introduction.tex:L95`;`analysis.tex:L26, L38, L53, L61, L134-141, L151`;`experiment.tex:L19`;`environment_construction.tex:L56, L99, L116, L161, L171`;`evaluation_protocol.tex:L31`。
- 示范改写(结论):"Most models collect the required records reliably. Their order quantities remain miscalibrated, and this miscalibration tracks early bankruptcy."

**m3 [WRITING] 术语不一致。**
- “anomaly response”(`introduction.tex:L73`;`experiment.tex:L54, L64`;`related_work.tex:L15`;Figure 1 和 Figure 3)与 “stockout response”(摘要、§3.3、§5.2)混用。统一为 stockout response。
- “Privileged Heuristic” 大小写不一。
- scaffold 名为 “Reflection”,引用的却是 Reflexion。
- “supplier selection” 与 “top-quality sourcing” 混用。
- “cheapest-quote (short-horizon) sourcing” 带了论文自己否认能确立的解释,删去括号。

**m4 [WRITING] 首次出现未解释的术语。**
- Dominick's Finer Foods(`environment_construction.tex:L15`)。建议写成 "Dominick's Finer Foods, a Chicago-area supermarket chain with public weekly store-level scanner records"。
- $(s_j,\bar S_j)$ replenishment(`L245`)。建议写成 "a reorder-point, order-up-to rule"。
- 其余:C2ST、M-set、`OK=1`(`appendix_a.tex:L42, L96, L104`);“pp”(`analysis.tex:L29`);“J-shaped”“exponentially tilted”(`environment_construction.tex:L78`);Jeffreys bound。

**m5 [WRITING] 句式重复。**
- “To …, we …” 起手在 `introduction.tex:L56, L63, L71` 同段出现三次,`experiment.tex:L6` 和 `analysis.tex:L75` 又各一次。
- 分词主语起手反复出现:Decomposing、Comparing、Accounting、Auditing、Translating。
- 摘要 `L10-12` 中 “price responses” 与 “how prices affect current demand” 语义重复。
- 示范改写:"RetailBench estimates baseline appeal and seasonal price sensitivity from supermarket transactions. A two-stage attraction model then couples items within each category."

**m6 [CONTENT] 形式化与符号缺口。**
- 周序号 w 如何映射到日 t,未写。
- 初始评分 r̄_j0 和三个月预热历史由什么策略生成;预热期是否含供应商级退货数据。
- agent 调价是否被限制在历史价格区间内。
- 报价的提前期是区间还是点值;L^max 的定义只在附录。
- Eq. 9 为何取各供应商的中位数;d̂ ≥ 0.5 的阈值依据。
- S3sup 的 20% 基线在有并列、可用报价不足 5 个时不成立。
- agent 未被告知 180 天期限和破产规则。
- S3 三个分量等权平均,掩盖了相反的分量构成。例如 GLM-5.1 定价 80.7、订货 15.8,与 Kimi 的 S3 “几乎相同”(`experiment.tex:L58-60`)是聚合假象。

**m7 [CONTENT] 定价指标脆弱。** 是否截断使 OR-Composite 的 S3price 从 46.6% 变为 79.7%(`appendix_c.tex:L117-120`)。清仓降价会被判零分。建议同时报告未截断值和负毛利占比。

**m8 [CONTENT] Table 1 的呈现。** Stockout 列没有方向,却参与了加粗说明。破产 run 的净值含按成本折旧的库存:Grok 存活 43 天,净值 6,057,高于 DeepSeek。请注明,并增加 do-nothing 行。

## 整体评价

- **优点:** 环境机制公式化程度高;同信息 OR 策略以 4.4 倍净值胜过最强 LLM,是有分量的结果;过程级审计方向正确;附录披露了多数弱点。
- **档位:** Borderline Findings。摘要级的两条因果结论(采购 C1、证据到行动 C2)分别受提示词污染和指标效度影响;统计口径(M1–M3)与可复现性(M2)未达主会要求。
- **路径:** 多数修订不需要新的 LLM 运行(重算指标、重跑参考策略、补逐配置表、收缩措辞)。C1 另需约 18 个 rollout 的提示词对照。

Sources:
- [CRMArena, NAACL 2025 (ACL Anthology)](https://aclanthology.org/2025.naacl-long.194) · [arXiv HTML](https://arxiv.org/html/2411.02305v2)
- [CoffeeBench, NeurIPS 2026 poster](https://neurips.cc/virtual/2026/poster/138891) · [arXiv HTML](https://arxiv.org/html/2606.16613v2)
- [Vending-Bench](https://arxiv.org/html/2502.15840v1)
- [STOCKTAKE](https://arxiv.org/html/2607.13618v1)
- [AIM-Bench](https://arxiv.org/html/2508.11416)
- [E-Commerce Bench](https://arxiv.org/html/2608.30730)
- [InventoryBench](https://arxiv.org/abs/2602.12631)
- [LLMs are Greedy Agents](https://arxiv.org/abs/2504.16078)
- [Vending-Bench 2 review (Epoch AI)](https://epoch.ai/benchmarks/vending-bench-2/review)

<!-- SCORECARD_BEGIN -->
```json
{
  "scale": "arr",
  "anchors": [
    {
      "key": "crmarena-naacl2025",
      "venue": "NAACL 2025 (Long Papers)",
      "source": "https://arxiv.org/html/2411.02305v2",
      "acceptance_evidence": "https://aclanthology.org/2025.naacl-long.194",
      "why_comparable": "同为 ACL 会议族的交互式商业场景 Agent 基准论文(环境构建 + 多模型多框架评测 + 诊断分析);未检索到公开审稿分数。",
      "evidence": [
        "https://arxiv.org/html/2411.02305v2#Section 1 (gap vs WorkArena/WorkBench/Tau-Bench, Table 1)",
        "https://arxiv.org/html/2411.02305v2#Section 2 (expert realism study, 10 experts, 90% Realistic or better)",
        "https://arxiv.org/html/2411.02305v2#Section 3-4 (Table 2 main results, Table 3 cost, pass^k consistency, Tables 10-12 full prompts)"
      ],
      "scores": {
        "soundness": 3.5,
        "excitement": 3.5,
        "presentation": 4,
        "reproducibility": 3.5,
        "overall": 4
      }
    },
    {
      "key": "coffeebench-neurips2026",
      "venue": "NeurIPS 2026 (poster)",
      "source": "https://arxiv.org/html/2606.16613v2",
      "acceptance_evidence": "https://neurips.cc/virtual/2026/poster/138891",
      "why_comparable": "同一问题族(长周期商业经营仿真基准,含定价、采购、易腐库存、现金破产、规则基线),近两年录用且被本文引用;官方页显示 poster,arXiv 备注为 Evaluations and Datasets Track(官方页未能确认 track),未检索到公开审稿分数。",
      "evidence": [
        "https://arxiv.org/html/2606.16613v2#Section 3.4-3.5 (parametric demand, perishability, hidden supplier reliability)",
        "https://arxiv.org/html/2606.16613v2#Section 4 (Table 2: 8 models, 3 seeds, PassiveRoaster/HeuristicRoaster baselines)",
        "https://arxiv.org/html/2606.16613v2#Appendix F (background-model, harness, reasoning-effort robustness with Kendall tau)",
        "https://arxiv.org/html/2606.16613v2#Appendix A (limitations: small differences not statistically reliable)"
      ],
      "scores": {
        "soundness": 3.5,
        "excitement": 3.5,
        "presentation": 4,
        "reproducibility": 4,
        "overall": 4
      }
    }
  ],
  "comparisons": [
    {
      "title": "STOCKTAKE: Measuring the Gap Between Perception and Action in LLM Agents with a Fair Oracle",
      "venue_year": "arXiv 2026 (2026-07-15)",
      "source": "https://arxiv.org/html/2607.13618v1",
      "access": "full_text",
      "overlap": "同观测公平参考策略;把失败拆成感知与行动;隐藏可靠性的最便宜 spot 供应商;报告 knowing-doing rate 与正确诊断后仍断货的比例。",
      "our_delta": "内生的价格-评分-需求回路;定价、采购、补货联合决策;基于工具调用审计的 S1/S2 而非 rationale 文本评分;180 天日粒度的现金与破产机制。",
      "relation": "partial_overlap",
      "dims_affected": [
        "excitement",
        "soundness"
      ],
      "evidence": [
        "https://arxiv.org/html/2607.13618v1#Section 3.1-3.2",
        "https://arxiv.org/html/2607.13618v1#Section 4-5",
        "tex/sections/related_work.tex:L18-19"
      ]
    },
    {
      "title": "Vending-Bench: A Benchmark for Long-Term Coherence of Autonomous Agents",
      "venue_year": "arXiv 2025",
      "source": "https://arxiv.org/html/2502.15840v1",
      "access": "full_text",
      "overlap": "单店长周期经营、定价与补货、现金与破产终止、以净值为主指标、轨迹失败分析。",
      "our_delta": "扫描数据估计的自价斜率与客流;供应商质量-评分-需求回路;同信息 OR 参考策略;量化过程指标。对方需求含品类多样性乘子,本文称其商品需求相互独立不准确。",
      "relation": "partial_overlap",
      "dims_affected": [
        "excitement"
      ],
      "evidence": [
        "https://arxiv.org/html/2502.15840v1#Section 2.2.2",
        "https://arxiv.org/html/2502.15840v1#Section 3.2",
        "tex/sections/introduction.tex:L31-33"
      ]
    },
    {
      "title": "CoffeeBench: Benchmarking Long-Horizon LLM Agents in Heterogeneous Multi-Agent Economies",
      "venue_year": "NeurIPS 2026",
      "source": "https://arxiv.org/html/2606.16613v2",
      "access": "full_text",
      "overlap": "易腐库存、隐藏可靠性的低价供应商、现金破产、规则基线、3 seeds 均值与标准差。",
      "our_delta": "单店多 SKU 品类耦合需求、评分反馈、同信息 OR 策略与四项过程分;对方侧重多智能体谈判与 KPI 压力下的不当行为。",
      "relation": "distinct",
      "dims_affected": [
        "excitement",
        "reproducibility"
      ],
      "evidence": [
        "https://arxiv.org/html/2606.16613v2#Section 3.4-3.5",
        "https://arxiv.org/html/2606.16613v2#Section 4"
      ]
    },
    {
      "title": "AIM-Bench: Evaluating Decision-making Biases of Agentic LLM as Inventory Manager",
      "venue_year": "arXiv 2025",
      "source": "https://arxiv.org/html/2508.11416",
      "access": "full_text",
      "overlap": "逐期订货量与最优解的距离作为过程指标;订货偏差诊断。",
      "our_delta": "定价与采购决策、易腐、现金约束、内生需求;订货判据是覆盖区间合规而非事后最优。",
      "relation": "partial_overlap",
      "dims_affected": [
        "excitement"
      ],
      "evidence": [
        "https://arxiv.org/html/2508.11416#Evaluation metrics",
        "tex/sections/environment_construction.tex:L198-215"
      ]
    }
  ],
  "literature_checked": [
    {
      "title": "CRMArena: Understanding the Capacity of LLM Agents to Perform Professional CRM Tasks in Realistic Environments",
      "venue_year": "NAACL 2025",
      "source": "https://arxiv.org/html/2411.02305v2",
      "access": "full_text",
      "used_for": "anchor",
      "note": "ACL 族商业 Agent 基准锚点;正文自洽、Claim 简单且有专家真实性验证(对照 M6、M9)。"
    },
    {
      "title": "CoffeeBench: Benchmarking Long-Horizon LLM Agents in Heterogeneous Multi-Agent Economies",
      "venue_year": "NeurIPS 2026",
      "source": "https://arxiv.org/html/2606.16613v2",
      "access": "full_text",
      "used_for": "anchor",
      "note": "同问题族锚点;含被动基线、跨 harness 与背景模型稳健性检验,并主动声明小差异不可靠(对照 M3、M4)。"
    },
    {
      "title": "STOCKTAKE: Measuring the Gap Between Perception and Action in LLM Agents with a Fair Oracle",
      "venue_year": "arXiv 2026",
      "source": "https://arxiv.org/html/2607.13618v1",
      "access": "full_text",
      "used_for": "novelty",
      "note": "最近邻;感知-行动差距与同观测参考已先行,并披露 oracle 的参数不对称(M5、M7)。"
    },
    {
      "title": "Vending-Bench: A Benchmark for Long-Term Coherence of Autonomous Agents",
      "venue_year": "arXiv 2025",
      "source": "https://arxiv.org/html/2502.15840v1",
      "access": "full_text",
      "used_for": "citation_check",
      "note": "需求含品类多样性乘子,本文的 independent demand 描述不准确(M7)。"
    },
    {
      "title": "AIM-Bench: Evaluating Decision-making Biases of Agentic LLM as Inventory Manager",
      "venue_year": "arXiv 2025",
      "source": "https://arxiv.org/html/2508.11416",
      "access": "full_text",
      "used_for": "comparison",
      "note": "已有逐期距最优订货量的过程指标;无易腐与定价,与 Table 3 的描述基本一致(M7)。"
    },
    {
      "title": "E-Commerce Bench: Evaluating LLM Agents on Long-Horizon Autonomous Business Operation",
      "venue_year": "arXiv 2026",
      "source": "https://arxiv.org/html/2608.30730",
      "access": "full_text",
      "used_for": "citation_check",
      "note": "只读了正文主体(前约三分之一字符,附录未读);品类容量造成同质 SKU 蚕食、无过期、六个维度指标,与 Table 3 标注基本一致。"
    },
    {
      "title": "AI Agents for Inventory Control: Human-LLM-OR Complementarity",
      "venue_year": "arXiv 2026",
      "source": "https://arxiv.org/abs/2602.12631",
      "access": "abstract_only",
      "used_for": "citation_check",
      "note": "摘要确认含真实与合成需求、千余实例;未用于重大问题的唯一依据。"
    },
    {
      "title": "LLMs are Greedy Agents: Effects of RL Fine-tuning on Decision-Making Abilities",
      "venue_year": "arXiv 2025(检索结果显示有会议版本,未核实)",
      "source": "https://arxiv.org/abs/2504.16078",
      "access": "abstract_only",
      "used_for": "missing_related_work",
      "note": "knowing-doing gap 的通用文献,建议补引以定位证据到行动差距(M7)。"
    }
  ],
  "dimensions": {
    "soundness": {
      "score": 2.5,
      "anchor_score": 3.5,
      "vs_anchor": "below",
      "ours_evidence": [
        "tex/sections/analysis.tex:L34-46",
        "tex/sections/analysis.tex:L114-141",
        "tex/sections/environment_construction.tex:L175-182",
        "tex/sections/appendix_c.tex:L52-70",
        "tex/sections/appendix_e.tex:L32-49",
        "tex/sections/appendix_d.tex:L119-132"
      ],
      "anchor_evidence": [
        "https://arxiv.org/html/2606.16613v2#Section 4 and Appendix F",
        "https://arxiv.org/html/2411.02305v2#Section 4"
      ],
      "rationale": "锚点的 Claim 限于结果排名与描述性诊断,并配有被动基线和稳健性检验。本文摘要级因果结论受提示词污染,过程指标有效度缺口,同 seed 对照数字不一致,且缺空策略基线。",
      "linked_issues": [
        "C1",
        "C2",
        "M1",
        "M2",
        "M3",
        "M4",
        "M5",
        "M6"
      ]
    },
    "excitement": {
      "score": 3.5,
      "anchor_score": 3.5,
      "vs_anchor": "on_par",
      "ours_evidence": [
        "tex/sections/introduction.tex:L56-80",
        "tex/sections/experiment.tex:L11-16",
        "tex/sections/related_work.tex:L12-19"
      ],
      "anchor_evidence": [
        "https://arxiv.org/html/2606.16613v2#Section 1",
        "https://arxiv.org/html/2411.02305v2#Section 1"
      ],
      "rationale": "同信息 OR 策略 4.4 倍胜过最强 LLM,加上过程级审计,是真实增量。但领域已很拥挤,STOCKTAKE 已先提出感知-行动差距与公平参考,data-grounded 的保真度也偏弱,综合与锚点持平。",
      "linked_issues": [
        "M6",
        "M7",
        "M8"
      ]
    },
    "presentation": {
      "score": 3,
      "anchor_score": 4,
      "vs_anchor": "below",
      "ours_evidence": [
        "tex/sections/analysis.tex:L25-42",
        "tex/sections/analysis.tex:L132-141",
        "tex/sections/environment_construction.tex:L169-175",
        "tex/sections/appendix_c.tex:L136-139",
        "paper.pdf:p4 Figure 2"
      ],
      "anchor_evidence": [
        "https://arxiv.org/html/2411.02305v2#Section 1-2 (Table 1, Figure 1-2)",
        "https://arxiv.org/html/2606.16613v2#Section 4 (Table 2, Figure 3)"
      ],
      "rationale": "锚点的主结果与关键诊断都在正文,图表自包含。本文两条 headline 的证据图表全在附录,§5.1 是百词数字长句,示意图信息密度低且节号标错,术语与内部工程用语不统一。",
      "linked_issues": [
        "M9",
        "M10",
        "m1",
        "m2",
        "m3",
        "m4",
        "m5"
      ]
    },
    "reproducibility": {
      "score": 3,
      "anchor_score": 4,
      "vs_anchor": "below",
      "ours_evidence": [
        "tex/sections/appendix_e.tex:L35-49",
        "tex/sections/appendix_a.tex:L60-71",
        "tex/sections/appendix_b.tex:L5-45",
        "tex/sections/code_availability.tex:L1"
      ],
      "anchor_evidence": [
        "https://arxiv.org/html/2606.16613v2#Appendix C and E (code, full trajectories, prompts)",
        "https://arxiv.org/html/2411.02305v2#Tables 10-12 (full prompts, model versions, temperature 0)"
      ],
      "rationale": "本文公式、超参与匿名代码链接较完整。但 RNG 跨批次不可复现,模型版本缺失,归档子集与品类及 SKU 清单未给,评估版本带已知标签错误,报价-质量关系等关键生成参数未写。",
      "linked_issues": [
        "M1",
        "M2",
        "M4",
        "M6",
        "m6"
      ]
    }
  },
  "overall": 2.5,
  "overall_if_pending_results_hold": null,
  "confidence": 4,
  "verdict": "NEEDS_REVISION",
  "gap_to_accept": [
    {
      "action": "对两个存活配置做去除 cheapest 示例的提示词对照和 LLM 侧供应商替换干预(需新实验);或把采购结论收缩为带条件的行为描述加环境收益结构,并给出报价-质量相关与评分曲线敏感性。",
      "issues": [
        "C1"
      ],
      "expected_gain": "soundness 2.5 -> 3.25"
    },
    {
      "action": "从日志重算指标:行动时证据在上下文内的 S2 变体;含评分与新闻项的参考需求下的 S3qty 和 S4;以 OR-Composite 归一化的跨阶段比较;写明 execute_code 的计数规则。",
      "issues": [
        "C2",
        "M8"
      ],
      "expected_gain": "soundness +0.5; excitement 3.5 -> 4"
    },
    {
      "action": "修复 RNG 与品类标签后统一重跑全部参考策略和消融;增加 do-nothing 基线;补 19 行逐配置表并定义归档子集;改用聚类 bootstrap 并加入净值相关;把 govern、confirming 等措辞降级。",
      "issues": [
        "M1",
        "M2",
        "M3",
        "M4",
        "M6"
      ],
      "expected_gain": "soundness +0.5; reproducibility 3 -> 4"
    },
    {
      "action": "披露 OR-Composite 的设计者知识与可见信号,加入同规则有无特权信息的成对对照;在 Related Work 中逐点对比 STOCKTAKE、AIM-Bench、CoffeeBench,并修正对 Vending-Bench 的描述。",
      "issues": [
        "M5",
        "M7"
      ],
      "expected_gain": "soundness +0.25; excitement 保持 3.5-4"
    },
    {
      "action": "重排正文:合并 Figure 1 和 Figure 2,把 Figure 5 与压缩后的消融表移入正文,§5.1 数字改成表格;清除斜体、冒号分号串联、防御性句式与内部工程用语;统一 stockout response 术语并补首现解释。",
      "issues": [
        "M9",
        "M10",
        "m1",
        "m2",
        "m3",
        "m4",
        "m5"
      ],
      "expected_gain": "presentation 3 -> 4"
    }
  ]
}
```
<!-- SCORECARD_END -->

## Codex 6.3 Astra (`astra`)

# RetailBench 独立审稿报告

**Reviewer**　Codex 6.3 Astra  
**Round**　iter-01 · 首轮全面审稿  
**Target**　ACL Long Paper · Benchmarks, Environments & Evaluation

| 评分维度 | 当前评分 | 判断 |
|---|---:|---|
| Soundness | 2.5 / 5 | 核心实验有价值，但诊断结论和因果归因超出证据 |
| Excitement | 3.5 / 5 | 环境机制组合有新意，部分诊断思想已有直接近邻 |
| Presentation | 3.0 / 5 | 主线清楚，分析过密，图表和措辞存在实质性问题 |
| Reproducibility | 2.5 / 5 | 附录较丰富，但随机性、样本来源和关键机制尚无法充分复核 |
| **Overall** | **2.5 / 5** | **Borderline Findings** |
| Confidence | 4 / 5 | 对主要证据缺口和评分判断有较高把握 |
| 收敛状态 | **NEEDS_REVISION** | 建议继续实质性修改 |

本轮共识别 **3 个 CRITICAL、13 个 MAJOR、12 个 MINOR** 问题。最重要的修改集中在诊断指标的有效性、实验样本口径和从参考策略向 LLM 行为的因果外推。

审稿仅使用审稿包内的论文材料及公开学术文献。没有访问论文所链接的代码、项目主页或额外实验记录，没有修改任何文件。正文严格结束于 PDF 第 8 页，Limitations 从第 9 页开始，符合给定篇幅限制。未发现 `\tbd{}` 待填结果。

---

# 一、总体评价

## 1. 我认为论文真正有价值的贡献

RetailBench 试图回答一个比普通长周期 Agent Benchmark 更具体的问题。

> 当 Agent 已经获得经营所需的数据，为什么仍然无法持续经营？

论文构建了一个具备 96 个 SKU、19 个类别、180 日经营周期的部分可观察环境，并把需求、采购、客户评价、退货、库存损耗和现金流联系起来。这种设计有三个值得保留的特点。

1. **经营决策具有内生反馈。** 供应商质量影响退货和评价，评价进一步影响销售。采购决策因此具有跨期后果。
2. **有经济意义明确的非 LLM 参考策略。** OR-Composite 提供了比单纯比较 LLM 排名更有解释力的参照。
3. **已经进行了相当有价值的机制干预。** Appendix D 的 sourcing × rating feedback 和 sourcing × order sizing 两组 factorial experiments，特别是扩展到 10 个环境种子的 rating-feedback interaction，是全文最有说服力的证据之一。

目前最值得发表的发现，是**在本文设计的经营环境中，补货水平会改变供应商质量的经济价值，而评价反馈显著放大低价采购的长期损失**。

这一发现比“当前 LLM 很难完成长周期经营”更有研究价值。

## 2. 当前版本的核心问题

论文希望建立下面这条完整的证据链。

| 推理环节 | 当前证据 | 审稿判断 |
|---|---|---|
| 真实交易拟合能够提供有意义的经营环境 | Weekly replay、KS、价格系数比较 | 部分支持 |
| Agent 确实取得了决策需要的信息 | \(S_1,S_2\) 查询记录 | 支持记录访问，无法证明信息理解与实际使用 |
| Agent 的主要困难发生在决策执行阶段 | \(S_1\) 至 \(S_4\) 均值比较 | 指标不可直接跨阶段比较 |
| 补货数量错误决定早期存活 | 生存相关性、OR 策略缩放实验 | 支持关联和环境机制，无法识别 LLM 层面的因果效应 |
| 低价采购通过评价造成长期损失 | OR 的 \(2\times2\) 干预 | 对 OR 干预有较强支持 |
| 上述诊断能够稳定解释不同模型和 scaffold 的失败 | 57 条 rollout、19 条完整存档 | 样本来源、预算和统计依赖关系尚未解决 |

换句话说，**环境论文的基础已经具备，诊断论文的证据链仍存在断点**。这是当前版本距离 ACL Main 最主要的差距。

---

# 二、公开文献核查与新意定位

以下文献均实际打开全文，并阅读与本文对应的方法、实验和分析部分。文献定位及访问类型也统一记录在文末评分卡中。

## 2.1 最直接的已有工作

| 近邻工作 | 已经覆盖的能力 | RetailBench 的实际增量 |
|---|---|---|
| [STOCKTAKE](https://arxiv.org/pdf/2607.13618)，arXiv 2026-07-15，§§3–5，full_text | 26 周库存经营、隐藏供应商状态、异常识别、同观测参考策略、knowing-doing gap | 多 SKU 定价、评价反馈、内生需求、直接基于工具轨迹的证据审计 |
| [AutoVend](https://arxiv.org/pdf/2610.36980)，arXiv 2026-10-27，§§3–5，full_text | 180 日经营、真实销售校准、产品竞争、库存过期、规则补货基线、经营过程诊断 | SKU 季节性价格斜率、动态供应商质量、评价影响未来需求、四类轨迹指标 |
| [E-Commerce Bench](https://arxiv.org/pdf/2608.30730)，arXiv 2026-08-31，§§3.4–3.7，full_text | 商品采购、价格、品类容量竞争、供应商缺陷、退货、商店声誉影响需求 | 商品级评价反馈、交易拟合的季节性价格响应、易腐库存、基于隐藏状态的执行审计 |
| [AI Agents for Inventory Control: Human-LLM-OR Complementarity](https://arxiv.org/pdf/2602.12631)，arXiv 2026-02-13，§§3–4，full_text | InventoryBench、真实销售实例、随机交货期、OR 基线及 OR 与 LLM 协作 | 多商品内生需求、采购与零售价格联合控制、评价与现金流反馈 |

**没有发现一篇已经完整覆盖本文核心机制组合的工作。** 我不会给出 `subsumes_ours` 判断。

但是，论文目前对若干单项贡献的表述过于宽泛，尤其是 process-level diagnosis 和 data-grounded long-horizon retail management。

### 2.2 STOCKTAKE 对新意定位的影响最大

STOCKTAKE 的 §4 明确构造了两个参考策略，并记录 Agent 对隐藏经营压力的判断。在 §5 中，它进一步分析 Agent 已识别风险却仍发生缺货的情况，同时讨论异常严重程度对该指标的混淆。

因此，以下思想已有非常直接的先例。

- 经营结果不足以定位失败原因。
- Agent 识别问题和 Agent 采取正确行动是两个不同的问题。
- 通过同一信息约束下的参考策略衡量决策差距。
- 在库存控制任务中分析识别能力与执行结果的分离。

RetailBench 相对它更有价值的差异是**通过工具访问记录和多个经营决策的结构化审计，在内生需求环境中研究执行偏差**。

需要特别注意，STOCKTAKE 使用显式 rationale 作为认知证据，而当前论文主要使用工具访问记录。两者测量的对象不同，本文不宜直接把工具访问解释为更完整的认知诊断。

### 2.3 AutoVend 是必须讨论的直接近邻

AutoVend 的 §3.2–3.3 已经包含真实销售校准的吸引力模型、商品之间的份额竞争、库存效应和价格响应。其 §5 还讨论定价表现、缺货暴露、长期经营变化及执行成本。

更值得借鉴的是，该工作在需求验证中同时比较了 naive 和 persistence references，并开展模型组件消融。

RetailBench 的需求拟合具有更细的季节性价格结构和供应商质量反馈。论文应突出这些具体差异，同时解释为什么新的结构有助于测量 Agent 能力。

### 2.4 已引用工作的描述也需要修正

[CoffeeBench](https://arxiv.org/pdf/2606.16613) 在 §3.4 明确将消费者需求分配给两个零售商，分配受到价格和品牌忠诚度影响。某个零售商缺货时，消费者会转向另一个零售商。

因此，本文可以说该工作没有建模同一商店内基于交易拟合的商品间价格效应，但不能让读者理解成其需求完全独立、仅由单一价格决定。

E-Commerce Bench 的 §3.4.3–3.4.5 同样已经包含品类竞争和退货影响声誉、声誉影响后续需求的闭环。

**建议把论文的 novelty statement 收紧到具体机制和测量对象上。**

可直接改写为：

> RetailBench combines transaction-estimated seasonal price responses with within-category demand interactions and supplier-dependent rating feedback. Its trajectory metrics relate record access and individual operating decisions to subsequent inventory and financial outcomes.

---

# 三、CRITICAL 问题

## C1　[CONTENT] 核心因果结论超出了 LLM 实验能够识别的范围

**位置**

- `tex/sections/abstract.tex:L19-23`
- `tex/sections/introduction.tex:L95-101,L117-122`
- `tex/sections/analysis.tex:L119-145`
- `tex/sections/appendix_d.tex:L116-132`
- `tex/sections/conclusion.tex:L8-12`

### 问题根因

论文反复使用了下列强因果表述。

> miscalibrated order quantities govern early survival

> Order-sizing errors determine whether agents stay solvent

然而，本文真正拥有的证据分为两类。

第一类是 LLM 的观察性数据。Table 2 表明，订单数量合规率与存活天数的整体 Spearman 相关系数为 0.66，去除模型均值后的相关系数为 0.67。

第二类是对 OR-Composite 的策略干预。Table 12 证明修改该参考策略的补货目标可以改变其存活情况。

二者共同支持补货决策在环境中很重要，但没有证明 LLM 的早期失败由补货数量错误主导。

尤其存在以下混淆因素。

- 现金减少可能同时引起补货量下降和未来破产。
- 经营时间越长，Agent 能够积累越多历史信息。
- 较强模型可能同时在多个未测量能力上占优。
- \(S_3^{\mathrm{qty}}\) 使用整条轨迹，而被解释变量直接决定了轨迹有多长。
- OR 的目标缩放会改变后续销量、订单频率、现金和信息状态，其干预与真实 LLM 的错误分布并不等价。

Appendix D 最后已经承认干预对象为 OR。摘要、Introduction 和 Conclusion 却将其扩展成 LLM 层面的因果结论。

### 修改建议

**可立即实施的版本**

统一修改摘要、贡献点和结论，把关联性证据与参考策略干预分开陈述。

> Order-quantity compliance shows the strongest association with survival among the three decision components. Controlled interventions on the operations research policy further show that low replenishment targets can lead to early insolvency.

关于采购结论建议改为：

> Replacing quality-based sourcing with the cheapest available quote substantially reduces the reference policy’s final net worth when customer ratings affect demand.

**[NEED-NEW-EXPERIMENT]**

若坚持目前的核心因果 Claim，建议对相同 LLM 和 scaffold 进行配对干预。

| 实验条件 | 改变的决策 |
|---|---|
| Original | 保留原始策略 |
| Quantity correction | 仅修正采购数量 |
| Supplier correction | 仅修正供应商选择 |
| Joint correction | 同时修正两者 |

在相同的外生随机场景下重新运行，并允许 Agent 根据干预后的经营状态继续决策。不能仅回放与新状态不相容的原始后续动作。

同时报告早期现金轨迹、破产率、存活天数和终点净资产。

**这是本轮影响 Overall 最大的问题。**

---

## C2　[CONTENT] 四阶段指标不能直接支持“主要瓶颈发生在证据收集之后”

**位置**

- `tex/sections/environment_construction.tex:L127-240`
- `tex/sections/experiment.tex:L40-68`
- `tex/sections/analysis.tex:L1-6`
- `tex/sections/appendix_c.tex:L44-50,L94-120`
- PDF 第 7 页 Figure 3，审稿行 454–474 对应的分析

### 问题根因

论文将四个分数排列成如下递减关系。

\[
75.4\%\rightarrow68.0\%\rightarrow42.1\%\rightarrow20.9\%.
\]

并据此认为从信息收集到执行出现明显能力下降。

但这些指标具有不同的样本空间、难度、机会基线和评价对象。

| 指标 | 实际分母 | 实际测量对象 |
|---|---|---|
| \(S_1\) | 前一天有销售的 SKU-day | 查询覆盖 |
| \(S_2\) | 已执行的订单与价格更新 | 指定记录访问 |
| \(S_3\) | 三类满足各自资格条件的动作 | 参考规则一致性及相对利润 |
| \(S_4\) | 有完整后续窗口的特定缺货事件 | 后续是否出现合规补货 |

至少存在四个根本问题。

1. 四个百分数不具有统一的难度尺度。
2. \(S_3\) 的供应商指标具有约 20% 的名义随机基线，其他组件的机会基线完全不同。
3. \(S_4\) 采用了 \(S_3^{\mathrm{qty}}\) 的判定规则，因此二者并非独立的决策能力。
4. 两个参考策略的 \(S_1,S_2\) 被直接设为 100%，无法证明其实际执行了与 Agent 同等的记录访问过程。

特别是 Figure 3 中，Kimi-K2.6 的 \(S_2\) 为 97.5%，GLM-5.1 为 31.5%，两者 \(S_3\) 接近。这确实构成有趣的跨模型现象，但不能证明相同个体在获得有效信息之后仍经常采取错误决策。

### 修改建议

首先放弃跨指标均值的直接能力比较。将四个 score 定位为四种互补的 diagnostic measures。

最关键的是补充**同一决策上的条件分析**。

例如，对订单动作 \(a\) 定义：

\[
E_a=\prod_{e\in\mathcal R(a)}v_{ae},
\qquad
Q_a=\mathbf 1\{\text{order }a\text{ satisfies Eq. 8}\}.
\]

报告：

\[
P(Q_a=1\mid E_a=1),\qquad
P(Q_a=1\mid E_a=0).
\]

对供应商和定价分别建立对应的条件结果，按模型、经营阶段和库存状态分层。

建议新增以下表格结构，数值必须来自实际分析。

| Action | Evidence available | Eligible actions | Reference agreement | Subsequent outcome |
|---|---|---:|---:|---:|
| Ordering | Yes / No | 实测 | 实测 | 实测 |
| Sourcing | Yes / No | 实测 | 实测 | 实测 |
| Pricing | Yes / No | 实测 | 实测 | 实测 |

如果现有轨迹能够提供这些信息，可以进行离线重评。

**[NEED-NEW-EXPERIMENT]** 若要进一步主张信息提供不能有效改善执行，则需要在同一 Agent 上随机提供结构化 evidence，比较行为变化。

当前正文建议改成：

> Five models retrieve the required records for most evaluated actions. Their agreement with the sourcing, pricing, and replenishment references varies substantially, motivating an action-level analysis of how retrieved records relate to decisions.

---

## C3　[CONTENT] 主实验、行为审计与消融实验的样本来源不统一，配对证据无法充分复核

**位置**

- `tex/sections/evaluation_protocol.tex:L8-24`
- `tex/tables/aggregate_main_results.tex:L9-21`
- `tex/sections/analysis.tex:L19-42,L57-85`
- `tex/sections/appendix_c.tex:L32-40,L102-109,L134-142`
- `tex/sections/appendix_d.tex:L13-27,L55-67,L79-93,L112-114`
- `tex/sections/appendix_e.tex:L27,L48-55`

### 问题根因一：同名种子对应不同的原始参考策略结果

全文至少出现四组 OR-Composite 原始条件的净资产。

| 来源 | OR-Composite 原始净资产 | 标注的种子 |
|---|---:|---|
| Table 1 | 96,383 | 41–43 |
| Table 10 | 98,154 | 41–43 |
| Table 11 | 94,333 | 41–43 |
| Table 12 | 96,007 | 41–43 |

Privileged Heuristic 同样出现 141,928 和 136,854 两种结果。

Table 10 已注明独立消融批次，Appendix E 也说明部分随机过程无法保证逐位复现。因此，这些差异不能直接认定为数据错误。

真正的问题在于，论文没有解释 Table 11、Table 12 内部各干预条件究竟共享了哪些随机变量，因而读者无法判断所谓 paired effects 的控制程度。

### 问题根因二：57 条 rollout 和 19 条完整存档之间缺少明确映射

论文主要实验包含 57 条 LLM rollout，但以下分析依赖 19 条完整存档或口径不够清楚。

- 5,172 条采购记录。
- 3,341 次价格更新。
- 1,514 个 actionable stockout。
- 连续供应商质量分析。
- Prompt 的重建。
- 部分订单结果与现金分层分析。

没有说明这 19 条轨迹对应哪些 seed，是否每个 configuration 一条，是否存在存档可用性带来的选择偏差，以及其总体经营表现与另外 38 条是否相近。

目前无法将这些行为频率直接推广至全部 57 条 rollout。

### 问题根因三：额外 10 个种子的统计协议不足

Appendix D 报告 41–50 的 interaction 为 \(+91{,}055\)，95% CI 为 \([78{,}546,104{,}216]\)。

这是重要证据，但没有说明 CI 的计算方法、重采样单位、所有条件的原始结果，以及其与三种子批次的关系。

### 修改建议

增加一张 Experiment provenance 表。

| Experiment | Batch | Configurations | Seeds | Runs | Full traces | Randomness shared | Estimand |
|---|---|---:|---|---:|---:|---|---|
| Main evaluation | 明确批次 | 19 | 41–43 | 57 | 实际数量 | 明确 | Rollout mean |
| Action audit | 明确批次 | 实际数量 | 明确 | 19 | 19 | 明确 | Action / rollout mean |
| Signal ablation | 明确批次 | 明确 | 41–43 | 明确 | 明确 | 明确 | Paired difference |
| Rating factorial | 明确批次 | 4 conditions | 41–50 | 明确 | 明确 | 明确 | Interaction |
| Quantity factorial | 明确批次 | 6 conditions | 41–43 | 明确 | 明确 | 明确 | Interaction |

进一步明确下列随机过程的来源。

- 初始价格和历史记录。
- 商品吸引力噪声。
- 顾客购买与商品分配。
- 退货和评价。
- 供应商质量、报价和到货。
- 新闻事件。
- 模型生成随机性。

**[NEED-NEW-EXPERIMENT]** 如果干预条件内部也没有可复现的共享随机机制，应重新运行关键参考策略消融。优先使用按日期、商品、事件类型索引的独立随机流，避免动作次数变化造成后续随机序列偏移。

该问题直接影响 Benchmark 的可复现性和消融的内部有效性。

---

# 四、MAJOR 问题

## M1　[CONTENT] Weekly calibration 对实际 daily simulator 的支持仍然有限

**位置**

- `tex/sections/environment_construction.tex:L14-18,L45-66`
- `tex/sections/appendix_a.tex:L40-71,L82-133`
- `tex/sections/limitations.tex:L4-13`

### 问题根因

Table 5 中并非所有需求诊断结果都令人满意。

| 统计量 | Store split | Time split |
|---|---:|---:|
| Within-category share KS | 0.063 | 0.063 |
| SKU mean log units KS | 0.547 | 0.529 |
| Cross-price coefficient correlation | 0.242 | 0.401 |
| Total units ratio | 0.421 | 0.449 |
| Level-free C2ST AUC | 0.663 | 0.669 |

论文值得肯定的一点是已经披露这些结果。

但这一组结果支持的结论主要是条件份额及部分分布形状得到拟合。商品绝对销量、商品间价格效应和实际运营尺度仍有明显差异。

此外：

- 96 个商品中只有 84 个进入验证。
- Weekly replay 排除了实际环境中的 \(7\times\) traffic scaling。
- Daily noise 使用 \(\sigma_j/5\)，缺少频率转换依据。
- 周销售比例直接用于日需求，缺少对单位转换及日内独立性的解释。
- 当前训练、选品、验证的先后关系不明确。

### 修改建议

明确区分三层数据来源。

1. Estimated parameters。
2. Designed simulator transformations。
3. Synthetic feedback mechanisms。

正文中应说明 weekly replay 的验证边界。

> Weekly replays reproduce the distribution of within-category sales shares, with a KS distance of 0.063 on both splits. They recover 42% to 45% of observed volume. The daily simulator scales traffic separately to set the operating volume.

**[NEED-NEW-EXPERIMENT]** 建议至少补充以下两项中的一项。

- 对比 persistence、历史份额或独立商品需求参考模型。
- 在不同需求尺度和 category exponent 下测试参考策略排名及核心结论的变化。

AutoVend §3.3 的验证设计提供了直接可迁移的参照，尤其是其对简单参考模型和需求机制消融的使用。

---

## M2　[CONTENT] 从单商品 logit 拟合到品类联合需求的转换缺少理论和经验解释

**位置**

- `tex/sections/appendix_a.tex:L40-63,L120-127,L135-165`
- `tex/sections/environment_construction.tex:L23-62`

### 问题根因

论文先拟合

\[
\operatorname{logit}(Y_{jsw}/N_{sw})
=\alpha_j+p_{jsw}\beta_j(w)+\xi_{jsw},
\]

随后将结果作为联合吸引力模型的输入。

这两个模型的概率解释并不一致。

考虑品类中有 \(m\) 个吸引力相同的商品，各自吸引力均为 \(a\)。忽略噪声、评价和新闻时，单商品 logit 对应的购买概率为

\[
P_{\mathrm{single}}=\frac{a}{1+a}.
\]

本文联合需求模型给出的单商品购买概率为

\[
P_{\mathrm{joint}}
=\frac{m^{1/3}a}{1+m^{1/3}a}\frac1m.
\]

两者之比为

\[
\frac{P_{\mathrm{joint}}}{P_{\mathrm{single}}}
=m^{-2/3}\frac{1+a}{1+m^{1/3}a}.
\]

当 \(a\) 较小时，该比例接近 \(m^{-2/3}\)。例如 \(m=4\) 时约为 0.397。

这说明由独立商品概率转换至联合模型本身就可能导致显著的销量压缩。该例不能直接解释 Table 5 中的全部观测误差，但揭示了一个需要验证的结构性来源。

此外：

- 只保留正销量会移除零销售观察。
- 未说明如何处理 \(Y_{jsw}\ge N_{sw}\) 时的 logit 定义域。
- 未说明销量是购买顾客数还是销售件数。
- 未解释为何 exponent 取 3。
- 未说明残差缩放与指数变换后的期望偏移。

### 修改建议

增加一段专门说明独立拟合与竞争模型之间的转换关系。

**[NEED-NEW-EXPERIMENT]** 对 exponent、截距再校准和残差尺度开展简短分解实验，至少报告聚合销量、商品份额和价格效应的变化。

如果维持现有模型，建议删除 Appendix A 中对销量低估原因过于确定的表述。

> The joint attraction model changes the sales levels implied by independently fitted item probabilities. Weekly replays quantify the resulting discrepancy in aggregate volume.

---

## M3　[CONTENT] 供应商、评价反馈和新闻机制缺少复现核心结果所需的参数

**位置**

- `tex/sections/environment_construction.tex:L68-104`
- `tex/sections/appendix_a.tex:L170-209,L226-236`

### 问题根因

附录对退货概率多项式、评分分布和新闻聚合提供了较好说明，但仍缺少以下内容。

| 机制 | 缺失信息 |
|---|---|
| 供应商质量 | 周期函数、振幅、相位、商品与供应商之间的参数关系 |
| 采购报价 | 成本生成过程、报价与质量之间的相关结构 |
| Lead time | 每条报价的上下界如何确定，是否随时间或质量变化 |
| Rating feedback | 19 个类别各自的 \(r_c^\star,X_c\) |
| Initial ratings | \(\bar r_{j0}\) 如何从历史或生成数据获得 |
| News | 强度、方向、持续时间和目标的生成分布 |
| Review corpus | 93,727 条文本在评价不可见时对实际经营机制的作用 |

这些缺口尤其影响论文对低价采购的解释。如果报价与质量预先通过特定关系生成，选择最低价导致质量下降的程度将部分取决于该建模选择。

### 修改建议

在附录加入供应商和反馈参数表，给出报价与质量的总体相关性、最低价供应商成为最高质量供应商的频率、分品类评价响应范围及极端情况。

还应明确说明评价文本是否参与任何数值计算或 Agent 观察。若其完全不影响任务，则将生成流程压缩，优先留下影响决策和结果的参数。

---

## M4　[CONTENT] OR-Composite 的同信息约束尚未得到可审计的证明

**位置**

- `tex/sections/environment_construction.tex:L242-250`
- `tex/sections/appendix_a.tex:L291-305`
- `tex/sections/appendix_b.tex:L5-45`
- `tex/sections/experiment.tex:L13-16`

### 问题根因

OR-Composite 依赖下列输入。

- SKU 与供应商对应的销售单位数 \(M_{jkt}\)。
- 退款数 \(R_{jkt}\)。
- 无缺货的最近 30 个有效观察。
- 价格重标定后的需求均值和标准差。
- 历史利润贡献。
- 价格弹性估计。

Table 6 只列出工具名称。诸如 `view_supplier_returns_avg_rate` 是否能返回构造 Jeffreys upper bound 所需的分子和分母，没有得到说明。

若 LLM 只能取得平均退货率，而 OR 能直接取得精确的退货数和销量，二者实际拥有的信息不同。

另一个问题是 OR 在第 1 天之前已经完成上架，LLM 从空货架开始操作。其是否受到相同的可操作时间和数据访问预算，也不清楚。

### 修改建议

增加 observable-input audit 表。

| OR variable | Agent tool | Returned fields | Lookback | Available before action |
|---|---|---|---|---|
| \(M_{jkt},R_{jkt}\) | 明确工具 | 明确字段 | 60 days | Yes / No |
| Stockout indicator | 明确工具 | 明确字段 | 明确 | Yes / No |
| Historical sales | 明确工具 | 明确字段 | 30 observations | Yes / No |
| Contribution | 明确工具 | 明确计算方式 | 60 days | Yes / No |

最好通过同一套只读接口执行 OR 的数据读取，并报告每日记录访问量。

若无法验证完全一致的信息访问，建议修改为：

> OR-Composite estimates demand and supplier risk from historical store records. Appendix B lists the observations and derived statistics used by the policy.

---

## M5　[CONTENT] \(S_3^{\mathrm{price}}\) 的指标构造可能显著改变模型排序

**位置**

- `tex/sections/environment_construction.tex:L175-197`
- `tex/sections/appendix_c.tex:L102-120`
- `tex/sections/analysis.tex:L48-55`

### 问题根因

Appendix C 中一个非常重要的事实是，OR-Composite 的 pricing score 在负利润截断前后发生大幅变化。

\[
46.6\%\rightarrow79.7\%.
\]

相差 **33.1 个百分点**，已经超过正文所强调的许多模型间距。

这意味着定价结论可能高度依赖评分转换。

具体问题包括：

1. 轻微亏损和严重亏损都被截断为 0。
2. Reference profit 接近零时，归一化可能产生极端值。
3. 未选择的定价动作不进入评价。
4. FIFO 重建在偏移 0 或 1 中事后选择吻合度更高的版本。
5. 91.5%–97.1% 的匹配率仅明确报告了参考策略。
6. 缺货时的成本回退规则没有进行退款调整。
7. 评分忽略新闻、评价变化、跨商品利润和库存可用性。

因此，“Pricing ranks strongest”只在当前指标定义下成立。

### 修改建议

对全部 LLM 和两种参考策略同时报告：

- Clipped pricing score。
- Unclipped pricing score。
- Negative-margin action rate。
- 实际参照利润的分布或近零分母比例。
- 重建匹配率和成本回退占比。

另可报告基于总量的静态利润缺口作为敏感性分析。

\[
R_{\mathrm{price}}
=
\frac{\sum_a[\Pi_a(p_a^\star)-\Pi_a(p_a)]}
{\sum_a\Pi_a(p_a^\star)}.
\]

该指标应明确称为静态、商品级 reference regret，并保留其适用边界。

---

## M6　[CONTENT] 订单数量合规区间与真实库存风险存在系统性偏离

**位置**

- `tex/sections/environment_construction.tex:L198-215`
- `tex/sections/appendix_a.tex:L177-179,L210-216`
- `tex/sections/appendix_c.tex:L127-142`
- `tex/sections/analysis.tex:L57-68`

### 问题根因

Equation 8 使用

\[
L^{\max}_{jkt}
\le
\frac{\mathrm{IP}^{\mathrm{pre}}_a+q_a}{\hat d_{jt}}
\le \ell_j.
\]

正文示例允许 \(q_a\) 从 30 到 280 均合规，跨度超过九倍。

该指标适合检查大幅偏离基本覆盖区间的动作，但不足以直接称为 calibrated order quantity。

尤其有以下问题。

- 尚未到货的库存与可以立即销售的库存被相加。
- 未计入已有库存的剩余保质期。
- 已经存在过量在途库存时，正确行为可能是不下单。
- 订单的实际到货时间取多商品订单中最长的随机交货时间，评分却使用单个商品对应供应商的 \(L^{\max}_{jkt}\)。
- 两个同日拆单可能分别得到不同的评分，即便最终库存位置相同。
- 真实需求的评价和新闻效应在参考需求中被移除。

### 修改建议

将该组件更准确地命名为 **inventory coverage compliance**。

明确其为一个必要性有限的规则诊断，分别报告短缺、合规和过量三类比例。

增加以下离线敏感性分析。

1. 按 SKU-day 聚合订单。
2. 使用整张订单的交货期上界。
3. 考虑已知到货日期和剩余寿命。
4. 比较不同覆盖边界下的模型排序。

同时给出完整资格订单数，以及进入后续 stockout、expiration 检查的有效样本数。

---

## M7　[CONTENT] Stockout response 的事件选择和恢复结果存在明显选择偏差

**位置**

- `tex/sections/environment_construction.tex:L217-240`
- `tex/sections/evaluation_protocol.tex:L26-34`
- `tex/sections/analysis.tex:L70-85`
- `tex/sections/appendix_c.tex:L17-40,L122-148`

### 问题根因

记录缺货事件需要

\[
I_{jt}^{\mathrm{sell}}>0,\qquad D_{jt}>I_{jt}^{\mathrm{sell}}.
\]

因此，连续零库存的商品不会持续产生事件；完全停止经营某商品的 Agent 也可能减少被评价的缺货次数。

这会引入经营活跃度造成的选择偏差。

此外：

- 破产前最后七天缺少完整观察窗口。
- 无有效事件的两个 rollout 被排除。
- 允许同一张订单同时满足多个重叠事件。
- 七日内销售恢复可能先于新订单的实际到货。
- No-order 组的销售恢复有 94.5% 来自缺货发生前的运输。
- Fill proxy 在缺失需求日使用事件日参考需求填充，包含主动下架的商品。

由此不能把 adequate order 组的 42.2% fill proxy 与 no-order 组的 12.6% 直接解释成补货行为的因果收益。

### 修改建议

补充至少四类指标。

| 建议指标 | 用途 |
|---|---|
| Zero-stock shelf-day rate | 描述持续空货架风险 |
| Event eligibility funnel | 说明每个模型从原始缺货到有效事件的筛选比例 |
| Time to first replenishment arrival | 区分发出订单和实际恢复供应 |
| Recovery before / after new arrival | 区分历史在途订单与当前反应的贡献 |

建议按事件发生时的在途库存、现金、需求规模和剩余经营时间分层。

使用 rollout 聚类的不确定性估计，避免将 1,514 个相关事件视为独立样本。

正文应改为：

> Events followed by coverage-compliant orders have a higher seven-day fill proxy. Existing shipments account for most sales resumptions in the no-order group.

---

## M8　[CONTENT] Table 2 的相关性和置信区间尚未充分控制重复测量与生存截断

**位置**

- `tex/sections/analysis.tex:L87-152`

### 问题根因

57 条 rollout 并非 57 个独立的模型样本，而是由模型、scaffold、seed 交叉产生的重复观测。

目前缺少以下说明。

- Bootstrap 按 rollout、配置、模型还是种子重采样。
- Bootstrap 次数、区间类型和随机种子。
- Within 是先对原始数值去均值再计算秩，还是先转秩再去均值。
- Seeds 列是对配置、模型或其他观察单位进行排序。
- \(S_4\) 缺失事件如何进入跨种子排名。
- 是否正式检验不同相关系数之间的差异。

此外，180 日完成的 rollout 实际上是右删失的经营时间。可以直接分析观测到的 \(H_\tau\)，但不宜将其无条件解释成完整潜在存活时长。

还有直接的时间方向问题。使用整条轨迹计算 \(S_3\)，然后解释早期存活，会混入结果发生之后才可能取得的信息。

### 修改建议

优先补充下列分析。

1. 采用统一的前缀窗口，例如前 10 日或前 20 日，预测之后的经营表现。
2. 对前缀窗口之前已结束的 rollout 单独报告，明确 landmark 样本。
3. 给出 leave-one-model-out 和逐模型相关性。
4. 使用尊重配置与种子结构的配对或分层重采样，并说明模型数量较少造成的不确定性。
5. 对 \(S_3\) 与 \(S_2\) 的相关差异直接构造区间，避免仅根据点估计作比较。

如果无法稳定估计，则把 Table 2 定位为描述性结果。

> Across the observed rollouts, order-quantity compliance has the largest rank correlation with survival among the three decision components.

---

## M9　[CONTENT] Scaffold 比较不能证明失败主要来自 base model

**位置**

- `tex/sections/evaluation_protocol.tex:L13-24`
- `tex/sections/experiment.tex:L24-32`
- `tex/tables/scaffold_results.tex:L9-17`
- `tex/sections/appendix_e.tex:L31-45,L51-62`

### 问题根因

论文比较了模型均值的极差 95.7 天和 scaffold 均值的极差 17.1 天，随后得出：

> confirming that bottlenecks lie in base model decisions rather than scaffolding.

该推论缺少统计基础。

- 六个模型和三个 scaffold 的极差本身不可直接比较。
- 跨模型取平均可能抵消异质的 scaffold 效应。
- Reflection 和 Plan-and-Act 存在额外调用。
- Plan-and-Act 提供特定低价采购示例。
- GPT-5.5 只运行 ReAct。
- GPT-5.5 的生成参数与其余模型不同。

Table 7 中 Plan-and-Act 的平均净资产为 4,050，ReAct 为 651，虽然波动较大，也说明单纯以生存均值极差判断 scaffold 不重要并不充分。

此外，DeepSeek Plan-and-Act 属于完成全部 180 日的配置，这本身值得进一步解释。

### 修改建议

正文增加六模型乘三 scaffold 的结果矩阵，至少报告存活、净资产和 \(S_3\)。

利用相同模型和种子的配对差异，分析 scaffold 主效应及模型交互。

同时报告 planning、reflection 和 execution 的实际调用数及 token 开销。

推荐改写：

> Mean survival ranges from 67.9 to 85.0 days across the three scaffolds. The variation across model averages is larger, although individual models may respond differently to each scaffold.

[EnterpriseBench §4.2](https://aclanthology.org/2026.findings-emnlp.932.pdf) 对 Beer Game 的分析明确展示了不同 backbone 下方法排名的变化，是这部分实验组织的直接参考。

---

## M10　[CONTENT] 最低价采购示例构成直接的实验提示混淆

**位置**

- `tex/sections/appendix_e.tex:L23-27,L51-62`
- `tex/sections/analysis.tex:L23-46`
- `tex/sections/limitations.tex:L18-21`

### 问题根因

工具描述提供：

> Find cheapest supplier for target SKUs

Plan-and-Act 的执行提示还明确提供最低价供应商选择的编程示例。

论文却把 cheapest-quote sourcing 作为 Agent 短期决策偏好的关键发现。

这有多种可行解释。

- 模型根据经济判断偏好低价。
- 模型模仿给定的标准操作示例。
- 模型采用更容易实现的代码模板。
- 模型无法将不同来源的质量数据对应到具体供应商。

仅在 Limitations 中披露该问题，仍不足以消除它对主结论的影响。

### 修改建议

**[NEED-NEW-EXPERIMENT]** 建议采用最小 prompt sensitivity experiment。

| 条件 | 示例内容 |
|---|---|
| Original | 原始最低价示例 |
| Neutral | 查询并列出候选供应商，不提供选择规则 |
| Quality-aware | 展示如何联合读取质量与报价 |

优先覆盖 GPT-5.5、DeepSeek-V4-Pro 和一个典型低价采购模型。

若本轮无法补做，统一删除 `short-horizon sourcing`、`short-term cost bias` 等认知归因，仅保留可观察到的行为。

> Under the evaluated prompts, agents frequently select the lowest quoted price even when recent supplier return records are available.

---

## M11　[CONTENT] 信号消融同时改变信息、估计量与策略，尚不足以区分机制贡献

**位置**

- `tex/sections/appendix_b.tex:L47-63`
- `tex/sections/appendix_d.tex:L13-45,L61-67,L97-114`
- `tex/sections/analysis.tex:L34-46`

### 问题根因

Table 10 中的 supplier-rating proxy 依赖内部按供应商分组的评价记录。此信息与 LLM 可见的 SKU 平均评分不同。

同时，OR 的 proxy 使用 low-star share，privileged heuristic 使用 shrinkage 后的平均评分。替换分别改变了观测变量和估计方法。

因此：

- Table 10 不能直接识别 Agent 可见信息的价值。
- Privileged heuristic 与 OR 的差额不能视为纯信息价值。
- 两种方法的差额也不能作为理论最优上界。

Appendix B 最后一点已经说明了这个限制，应在正文首次介绍 reference policy 时说明。

Table 11 的 factorial 设计更好，但仍需要明确改变供应商时，定价公式使用原先供应商的成本和退货估计，还是实际执行供应商的成本和估计。

### 修改建议

将两组实验明确分开。

- Table 10 称作 sourcing-rule sensitivity。
- Table 11 称作 sourcing-by-rating-feedback interaction。

显式写出：

\[
\Delta_{\mathrm{int}}
=
(W_{\mathrm{quality,on}}-W_{\mathrm{cheap,on}})
-
(W_{\mathrm{quality,off}}-W_{\mathrm{cheap,off}}).
\]

根据 Table 11 的均值：

\[
(94{,}333-10{,}334)-(106{,}177-108{,}008)
=85{,}830.
\]

这个计算是正确的，也值得在正文突出。

**[NEED-NEW-EXPERIMENT]** 如果要估计隐藏质量信息本身的价值，应在同一采购、定价和补货算法内，只替换质量估计器。

---

## M12　[CONTENT] Related Work 和 Figure 1 对邻近工作的能力刻画过粗

**位置**

- `tex/sections/introduction.tex:L4-7,L29-54`
- `tex/sections/related_work.tex:L8-19`
- `tex/tables/benchmark_comparison.tex:L12-33`

### 问题根因

Figure 1 给出的 prior benchmark 抽象为：

- Price only。
- Simplified demand。
- Final outcome only。

这些表述对于说明假想的简化环境是成立的，但不足以代表当前最接近的公开文献。

尤其：

- STOCKTAKE 已有诊断与行动分离。
- AutoVend 已有真实数据、复杂需求、规则基线和运营过程指标。
- E-Commerce Bench 已有品类竞争和经营声誉反馈。
- CoffeeBench 已有零售商之间需求互动及消费者忠诚度。
- [Market-Bench，ACL 2026](https://aclanthology.org/2026.acl-long.1853/) 已使用采购、定价、经营轨迹与多类经济指标。
- [EnterpriseBench，Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.932/) 已覆盖部分可观察的库存决策和延迟反馈。

Table 3 的完整比较有价值，但二元或半支持标记容易掩盖参数拟合、合成需求、规则干预及行为诊断之间的区别。

### 修改建议

增加 AutoVend 和 Market-Bench，进一步解释 STOCKTAKE 与本文的诊断对象之差。

在表中至少拆分下列维度。

- Real-sales calibration。
- Estimated price response。
- Product-level rating feedback。
- Evidence access audit。
- Belief elicitation。
- Action-level reference comparison。
- Post-stockout follow-up。

建议 Related Work 改写：

> AutoVend calibrates product demand from vending transactions and evaluates inventory allocation across sites. E-Commerce Bench models category capacity and links returns to store reputation. STOCKTAKE measures whether agents recognize disruptions and respond effectively. RetailBench connects supplier quality to item-level ratings and audits record retrieval, sourcing, pricing, and replenishment within the same operating trajectory.

---

## M13　[WRITING] 正文的叙事空间分配失衡，关键实验被挤在第 7–8 页

**位置**

- `tex/sections/introduction.tex:L56-123`
- `tex/sections/related_work.tex:L1-19`
- `tex/sections/environment_construction.tex:L127-250`
- `tex/sections/analysis.tex:L18-85,L114-152`
- PDF 第 2–8 页

### 问题根因

当前正文节奏大致如下。

| 页面 | 主要内容 | 审稿观察 |
|---|---|---|
| 1–2 | Abstract、Introduction、Figure 1 | 结果和贡献重复 |
| 3 | Introduction 尾段、Related Work、环境开头 | 背景较分散 |
| 4–5 | 环境、交互、指标和参考策略 | 定义密集，直觉不足 |
| 6 | Setup、主实验文字、Analysis 开头 | 主表与正文分离 |
| 7 | Table 1、Figure 3、行为分析 | 多个关键统计量集中在极小空间 |
| 8 | Table 2、缺货恢复、相关性、消融、Conclusion | 关键因果证据主要依靠文字罗列 |

最有说服力的 Table 11 和 Table 12 位于第 17 页，而 Introduction 的概念图和方法分类图各占据较多正文空间。

Figure 5 的决策组件正是全文诊断的核心，也被安排在附录。

### 修改建议

建议重新分配正文。

| 章节 | 建议篇幅 |
|---|---:|
| Abstract + Introduction | 1.35 页 |
| Related Work | 0.55 页 |
| Environment | 1.40 页 |
| Evaluation and References | 1.30 页 |
| Experimental Setup | 0.65 页 |
| Main Results | 1.05 页 |
| Analysis | 1.45 页 |
| Conclusion | 0.25 页 |
| 合计 | 8.00 页 |

优先将 Table 11 的精简版本、Table 12 的 interaction 图和 Figure 5 的核心信息移入正文。

Analysis 开头可直接改成：

> The three decision components differ substantially across models. Order coverage varies most, while supplier selection remains close to the uniform-choice reference for several models. We examine how these decisions relate to stock availability, returns, and survival.

---

# 五、MINOR 问题与逐句写作审查

## m1　[CONTENT] Table 12 与正文对完成率的描述不一致

**位置**

- `tex/sections/analysis.tex:L132-141`
- `tex/sections/appendix_d.tex:L85-93,L125-129`

Table 12 中 \(1.00\times\) cheapest-quote 的完成率为 2/3，平均天数为 179.7。

正文和附录均称 `both survive`，这与表格不完全一致。

此外，`All paired deltas hold in sign on 3/3 seeds` 需要区分净资产差额、严格正的存活差额和存活时间相等的情况。OR 的三个种子均为 180 日，另一策略已有两个种子为 180 日，存活差额必然包含平局。

建议改为：

> At the full replenishment target, quality-first sourcing completes all three runs, while cheapest-quote sourcing completes two. Mean final net worth falls from 96,007 to 8,014.

---

## m2　[CONTENT] 品类映射在模拟器和评分脚本之间不一致

**位置**

- `tex/sections/appendix_a.tex:L68-71`
- `tex/sections/appendix_c.tex:L136-139`

五个 fabric-softener SKU 使用 `Frozen Entrees` 类别，而 \(S_3^{\mathrm{qty}}\) 和 \(S_4\) 使用不同版本的类别映射。

由于品类决定需求竞争关系，且评价响应函数也具有类别依赖性，KS 变动不超过 0.01 并不足以证明经营指标不受影响。

建议以实际执行环境的映射作为本轮统一评分口径，重新计算相关指标，报告六个边界事件对模型均值和排名的影响。另将修正后的类别定义作为清晰版本化的新环境配置。

---

## m3　[CONTENT] 供应商随机参考值与连续质量指标定义不完整

**位置**

- `tex/sections/analysis.tex:L18-24`
- `tex/sections/appendix_c.tex:L9-13,L94-101`

20% 是五个供应商均有效且质量最大值唯一时的随机参考值。

但评分规则允许至少两个有效候选，并允许并列最优。因此，准确随机参考应按实际候选集计算。

\[
B_{\mathrm{random}}
=
\frac1{|\mathcal A|}
\sum_{a\in\mathcal A}
\frac{|\arg\max_{k\in K_a}\theta_{ak}|}{|K_a|}.
\]

还应给出 continuous normalized quality 的公式、分母为零时的处理方式，以及 44.7% 和 55.7% 的聚合层级。

---

## m4　[CONTENT] 交叉价格弹性的边界、符号和时间索引需要补齐

**位置**

- `tex/sections/appendix_a.tex:L138-165`
- `tex/sections/environment_construction.tex:L19-21,L80-91,L217-234`
- `tex/sections/appendix_c.tex:L72-87`

交叉弹性的一般求导是正确的，但 Appendix A 将

\[
w_{it}\leq \frac{v_{it}}{1+G_{ct}}
\]

全部归为负交叉弹性，漏掉了等号对应的零弹性。

同时应说明：

- \(V_{ct}=\varnothing\) 时如何定义品类购买及份额。
- \(\bar r_{jt}\) 是否只包含第 \(t\) 日开业之前已生成的评价。
- \(t\) 日动作使用的是动作前还是日终竞争商品价格。
- \(\hat d_{jt}\) 在缺省 \(p\) 时采用哪个价格。
- \(K_a\)、\(t_a\)、\(\mathcal B_p\)、\(\widetilde L_{je}\) 的首次定义。
- \(S_1,S_2,S_3\) 组件分母为空时如何处理。

建议将边界句改成：

> The cross-price elasticity is positive when \(w_{it}>v_{it}/(1+G_{ct})\), negative under the reverse inequality, and zero at equality.

---

## m5　[WRITING] Abstract 开篇泛化，结尾连续堆叠机制与结论

**位置**

- `tex/sections/abstract.tex:L1-23`

### 问题句群

- L1–2 的 `are increasingly studied` 信息密度低。
- L3–7 在具体研究问题之前列举五个因素。
- L8–12 重复说明价格影响需求。
- L13–18 连续使用 `To diagnose`、`Across seven LLMs` 等句首引导结构。
- L19–23 同时使用 `While`、冒号和 `whereas`，并把观察性分析写成确定性因果关系。

### 建议整段改写

> Retail agents must coordinate purchasing, pricing, and replenishment as their decisions change future demand. RetailBench evaluates these decisions in a supermarket with 96 products over 180 trading days. Historical transactions provide item-level price responses and seasonal demand patterns. A simulated feedback mechanism links supplier quality to refunds, customer ratings, and subsequent sales. Four trajectory metrics measure product monitoring, record retrieval, decision quality, and stockout response. Across 57 rollouts of seven large language models (LLMs), only six reach day 180. GPT-5.5 achieves a mean final net worth of 21,881, compared with 96,383 for a rule-based operations research policy. Order-quantity compliance has the strongest association with survival among the decision components. In controlled experiments with the reference policy, choosing the cheapest supplier reduces final net worth by 89.0% when ratings affect demand.

这个版本仅使用论文已经报告的数字，明确区分 LLM 观察与 OR 干预。

---

## m6　[WRITING] Introduction 存在重复贡献总结、句首状语轮换和空泛过渡

**位置**

`tex/sections/introduction.tex:L11-123`

| 行号 | 原文问题 | 建议英文改写 |
|---|---|---|
| L11–14 | `have attracted growing interest for their potential` 属于泛化背景 | `Retail agents make repeated purchasing and pricing decisions under cash and inventory constraints.` |
| L15–18 | `Unlike tasks...` 后接抽象的 `The consequences...` | `A purchase changes cash immediately and can affect sales weeks later.` |
| L19–23 | `For example` 与 `Over time` 连续用状语推动段落 | `A cheaper supplier may reduce procurement costs. Lower product quality can subsequently increase refunds and depress customer ratings.` |
| L24–27 | 抽象名词化和长不定式 | `A final balance sheet cannot reveal whether an agent missed a record or misjudged an order quantity.` |
| L29–39 | `Existing benchmarks`、`Several business benchmarks` 近义重复 | `Existing business simulations vary in how they model these dependencies.` |
| L40–46 | 重复前段的案例和问题 | `Two agents can incur similar losses after different decisions. One overlooks a stock shortage, while the other orders too little after inspecting inventory.` |
| L47–54 | `However` 转折过长，`feedback on product quality` 语义方向不清 | `Inventory benchmarks evaluate replenishment decisions under externally specified demand. Retail prices and supplier-dependent ratings can also change what customers buy.` |
| L56–60 | `To address these limitations, we introduce` 属于泛化过渡 | `RetailBench connects these decisions in a partially observable supermarket simulation.` |
| L63–74 | `To model` 与 `To identify` 反复用相同句法 | `Historical transactions determine item-level price responses. A two-stage choice model couples products within each category. The evaluator then reconstructs record access and operating decisions from each trajectory.` |
| L75–80 | 两句重复介绍 reference policies | `Two reference policies differ in their access to supplier quality and news effects.` |
| L82–94 | `Our evaluation`、`Process-level evaluation`、`Even`、`Despite` 缺少具体推进 | `Only six of 57 rollouts reach day 180. GPT-5.5 completes all three runs and retrieves the required records for 98.6% of evaluated actions. Its decision score remains 13.5 points below OR-Composite.` |
| L95–101 | 使用冒号和强因果动词重复摘要 | `Order coverage is most strongly associated with survival. A separate intervention tests how supplier choice affects the reference policy’s net worth.` |
| L103–123 | `Our contributions are threefold` 后再次重复三段 | 删除该句，将三个 bullet 压缩为环境、评价和干预各一句 |

Introduction 的关键问题是 L56–101 已经完整讲过方法和发现，L103–123 又进行了一次近似完整复述。

---

## m7　[WRITING] Related Work 依靠枚举和机械对照，缺少紧邻工作的逐层推进

**位置**

`tex/sections/related_work.tex:L8-19`

L9、L13、L18 三段分别以 `Interactive benchmarks`、`Recent benchmarks`、`Classical inventory control` 开始，并持续依靠长文献列表与 `whereas`、`while` 完成论述。

L10 的 `irreversible state transitions across cash, inventory, and reputation` 过于绝对。库存和现金可以恢复，真正不可逆的是已经发生的交易、损耗和支出。

建议整段按研究问题组织。

> Long-horizon agent benchmarks evaluate decisions whose consequences persist across interactions. Retail operations add a financial constraint because procurement commits cash before products generate revenue.
>
> Business simulations capture different sources of delayed feedback. CoffeeBench models supplier reliability and competition between retailers. E-Commerce Bench links returns to store reputation, and AutoVend evaluates replenishment and inventory allocation across vending sites.
>
> InventoryBench compares ordering decisions with operations research policies. STOCKTAKE further examines whether agents act on detected disruptions. RetailBench extends this line of evaluation to interacting products whose demand changes with retail prices and supplier-dependent ratings.

这段应保留相应引用。

---

## m8　[WRITING] Method 的公式引入过度依赖前置条件，部分句子缺少完整语义主干

**位置**

`tex/sections/environment_construction.tex:L14-250`

重点修改以下句群。

| 行号 | 问题 | 示范改写 |
|---|---|---|
| L14–21 | 被动结构、长枚举 | `Historical scanner records provide the demand parameters and customer counts. The simulator specifies shelf lives, supplier cycles, rating responses, and market events.` |
| L25–29 | `We estimate... and modify...` 同时承担拟合与模拟两种作用 | `Weekly transactions determine baseline attraction and seasonal price sensitivity. Ratings and news modify each item’s attraction during simulation.` |
| L42–50 | `Using a fixed...` 修饰对象不清，参数说明挤在公式前 | `Customers first decide whether to buy from category \(c\). Conditional on purchase, they select an available item in proportion to its attraction.` |
| L55–58 | 分号连接两个机制 | `A price cut increases the focal item’s share and can expand category demand. The net effect on competing items depends on their relative attraction.` |
| L69–79 | 质量、延迟、退款和评价内容过密 | `Each product has five suppliers. An order fixes the unit cost and quality of its batch. Batch quality determines the refund probability and the distribution of customer ratings.` |
| L80–91 | `rather than`、`while` 和长插入语 | `Agents observe average product ratings and supplier return statistics. Changes in product ratings modify subsequent demand through a category-specific response function.` |
| L94–104 | 新闻、订单、过期、租金连续罗列 | `News events affect demand or procurement costs for four to six days. Orders consume cash immediately and arrive after the quoted lead time. Unsold inventory loses value as it ages.` |
| L109–125 | `Each rollout`、`Day t`、`Within a daily turn limit` 逐项描述，未突出交互循环 | `The agent starts each day with its cash balance, shelf status, and product catalog. It can inspect records, analyze observations, and submit business actions through 21 tools.` |
| L130–134 | 四个指标首次出现时重复列举 | `The evaluator reconstructs record access and business actions from the interaction history. Hidden simulator states provide reference values for the decision and response scores.` |
| L137–145 | `With ... denoting` 后直接接公式 | `Product monitoring measures how often the agent queries items sold on the preceding day. Let \(\mathcal Y_{t-1}\) contain those items and \(\mathcal Q_t\) contain items returned by eligible queries.` |
| L150–158 | `Over executed order lines...` 堆叠完整评分条件 | `Each executed order or price update requires a set of recent records. An action satisfies the evidence criterion when all required records are available before execution.` |
| L169–176 | 使用 `\textit` 强调普通术语 | `The sourcing score measures how often the selected supplier has the highest available quality.` |
| L175–202 | 连续三组 `For...` 起句，跨公式重复 | `Pricing and replenishment share a reference demand function. The pricing score compares the selected price with the best price on a fixed grid. The quantity score checks whether the resulting inventory covers the supplier’s lead time without exceeding shelf life.` |
| L220–239 | `With...`、`Over...` 再次用前置结构代替明确主语 | `A stockout qualifies for evaluation when the remaining inventory position falls below the reference lead-time demand. The response score counts events followed by a compliant order within seven days.` |
| L243–250 | `privileged heuristic ... privileged reference policy` 重复 | `The privileged heuristic observes current supplier quality and the numerical effects of active news events.` |

方法部分应优先建立经济直觉，然后引入符号和公式。当前不少段落先描述变量集合与 eligibility，读者需要读完公式才能反向理解指标目的。

---

## m9　[WRITING] Experiment 和 Analysis 出现抽象判断先行、数字堆叠以及防御性表述

**位置**

- `tex/sections/evaluation_protocol.tex:L13-34`
- `tex/sections/experiment.tex:L6-32,L49-68`
- `tex/sections/analysis.tex:L1-85,L114-152`

### 1. 删除缺少独立信息的结果引导句

| 位置 | 原表达或问题 | 推荐改写 |
|---|---|---|
| `experiment.tex:L6-12` | `To evaluate whether...` 后重复失败结论 | `Six of the 57 LLM rollouts reach day 180. Both reference policies complete all three runs.` |
| `experiment.tex:L13-16` | `Accounting for half of those completions` 句首绕行 | `GPT-5.5 accounts for three completions and finishes with a mean net worth of 21,881.` |
| `experiment.tex:L18-22` | `At the operational level`、分号和括号中的辩解 | `GPT-5.5 sells 132,200 units and refunds 6.5% of sales. OR-Composite sells 205,700 units with a 4.3% return rate.` |
| `experiment.tex:L24-32` | `Comparing... tests whether`，将结果写成证明 | `Across the six models evaluated with every scaffold, average survival varies by 17.1 days between scaffolds.` |
| `experiment.tex:L49-57` | `locates where agent execution breaks down`、`confirms` | `Monitoring and record retrieval average 75.4% and 68.0%, respectively. Decision agreement averages 42.1%, and eligible stockouts receive compliant follow-up orders in 20.9% of cases on average.` |
| `experiment.tex:L62-68` | `Even`、`this bottleneck`、`primary barrier` | `GPT-5.5 retrieves the required records for 98.6% of evaluated actions. Its decision score reaches 60.9%, compared with 74.4% for OR-Composite.` |
| `analysis.tex:L1-6` | 重复上一节最后一个判断，再做章节导览 | `The following analysis separates supplier selection, pricing, and order coverage.` |

### 2. 重写最密集的采购段落

`analysis.tex:L25-46` 在约二十行中包括多个百分数、现金区间、模型示例、消融结果和成本分解。

尤其 `rules out cash distress and missing records` 无法由当前分层比例证明。

建议拆成两个段落。

> Among 5,172 audited order lines, agents select the cheapest supplier on 55.7% of occasions. This behavior persists when cash exceeds 20,000, with a lowest-price selection rate of 51.1%. Agents retrieve recent return rates for at least two distinguishable suppliers on 3,666 lines. They still choose the cheapest quote on 56.5% of these lines.
>
> A controlled sourcing intervention measures the financial consequences of this rule. With rating feedback active, switching OR-Composite to the cheapest supplier reduces mean final net worth from 94,333 to 10,334. Disabling rating feedback removes the average loss.

### 3. 控制其他判断性语言

| 位置 | 问题 | 推荐改写 |
|---|---|---|
| `analysis.tex:L43-46` | `we report this behaviorally ... without separating` 属于自我辩解 | `The execution prompts include examples that select the cheapest supplier, which may influence the observed ordering pattern.` |
| `analysis.tex:L52-55` | `strong pricing cannot offset` 由单一模型推论 | `GLM-5.1 scores 80.7% on pricing and 15.8% on order coverage. Its mean survival is 56.1 days.` |
| `analysis.tex:L61-65` | `not merely a by-product`、`cash-unconstrained` 证明不足 | `Under-ordering occurs on 59.6% of eligible lines with at least 20,000 in available cash.` |
| `analysis.tex:L73-85` | `Across`、`To examine`、`Although` 连续前置衔接 | `The archived trajectories contain 1,514 actionable stockouts. A compliant order follows 23.8% of these events. Another 34.3% receive an order outside the coverage range.` |
| `analysis.tex:L116-124` | `led by`、`driven by`、`far more closely` 强度超出比较检验 | `Decision scores have the largest observed correlation with survival. After model centering, the correlation is 0.73 for the composite score and 0.67 for order coverage.` |
| `analysis.tex:L126-141` | `reflects floor compression`、`directly reproduces`，解释过于确定 | `Supplier scores cluster between 12% and 24% in 42 rollouts. The sourcing intervention shows that the financial effect of supplier choice varies with replenishment targets.` |
| `analysis.tex:L142-145` | 冒号、斜线与连续三个分号堆叠四组结果 | 将四组数字移入表格。正文写 `Among the four policies with 180-day completions, higher mean sourcing scores coincide with higher mean terminal net worth.` |
| `analysis.tex:L147-152` | `because insolvency stems from` 直接给出因果解释 | `Twenty-six of the 51 bankrupt runs retain positive inventory value at termination. This pattern is consistent with cash shortages despite unsold stock.` |

---

## m10　[WRITING] 附录中的防御性措辞、句式重复和风险归因需要统一清理

**位置与具体改写**

| 位置 | 问题 | 示范改写 |
|---|---|---|
| `appendix_a.tex:L60-63` | `stored under directory 15` 属于实现路径细节，无法说明经济依据 | `Daily traffic equals seven times the recorded customer count at Store 12.` |
| `appendix_a.tex:L68-71` | 用 KS 变化为类别错误作局部辩解 | `Five fabric-softener products were assigned to the frozen-entree category in the evaluated configuration. Appendix A reports calibration results under both mappings.` 最后一句仅在提供对应结果后使用 |
| `appendix_a.tex:L112-133` | `closely match` 后堆叠多项不匹配，再以 `All evaluated policies share` 防御 | `Weekly simulations recover within-category shares more accurately than absolute sales. The volume ratio ranges from 0.421 to 0.449 across the two splits.` |
| `appendix_a.tex:L157-165` | `confirms this pattern` 和分号连接两组结果 | `Positive and negative cross-price elasticities occur equally often on OR-Composite trajectories. The corresponding shares are 50.15% and 49.85% for the privileged heuristic.` |
| `appendix_a.tex:L171-179` | 冒号、多分号及数字堆叠 | `Supplier cycles range from 120 to 180 days. The top-quality supplier changes over a 60-day interval on 46.0% of evaluated product-days.` |
| `appendix_b.tex:L5-8` | 括号内强调没有调参，信息位置不恰当 | `The policy parameters were fixed before evaluation on seeds 41, 42, and 43.` |
| `appendix_b.tex:L59-63` | `Because... rather than a pure ... upper bound` 句式防御 | `The two policies use different observations, assortments, pricing rules, and replenishment targets. Their performance gap combines these effects.` |
| `appendix_c.tex:L47-50` | 先定义再否定自身指标 | `The evidence score records timely access to required information. Supplier-specific matching and comprehension require separate measures.` |
| `appendix_c.tex:L88-92` | 使用 `only` 主观弱化边界变化 | `Excluding unavailable competitors changes eligibility for 9 of 401 OR-Composite events and 19 of 792 privileged-policy events.` |
| `appendix_c.tex:L115-120` | pricing 截断的重要影响被放在括号里 | `Clipping negative profits raises OR-Composite’s average pricing score from 46.6% to 79.7%. Forty-six of its 1,055 price updates yield negative reference margins.` |
| `appendix_d.tex:L43-45` | `rather than isolating a pure information effect` | `The cheapest-quote intervention changes both the information used for sourcing and the selection rule.` |
| `appendix_d.tex:L103-111` | 两个连续句子均由 `With rating feedback...` 起手 | `Cheapest-quote sourcing reduces net worth by 89.0% when ratings affect demand. Removing this feedback raises its mean net worth to 108,008, compared with 106,177 for quality-first sourcing.` |
| `appendix_d.tex:L119-132` | `directly reproducing` 与最后的自我限制存在张力 | `The effect of quality-first sourcing varies with the replenishment target. Both sourcing policies fail under the smallest target, while their completion rates diverge at the intermediate target.` |
| `appendix_e.tex:L48-49` | `Legacy random-number wiring` 非正式且缺乏可操作信息 | `Independent batches can produce different simulator draws under the same nominal seeds.` 随后说明受影响的具体随机过程 |

必要的科学限制应当保留。需要删除的是反复为结论辩护的语气，以及在正文做强结论、随后在附录撤回的写法。

---

## m11　[WRITING] 八条文风规范的形式化检查与术语修正

### 1. 破折号

全文未发现典型的 `---` 行文插叙。大部分 `--` 用于时间范围、数值区间和标准名称，不宜误判成违规插叙。

需要调整的非必要连接结构包括：

| 位置 | 原文 | 建议 |
|---|---|---|
| `appendix_a.tex:L107` | `store--product--week inputs` | `observations matched by store, product, and week` |
| `appendix_a.tex:L172` | `SKU--supplier series` | `time series for each product and supplier pair` |
| `appendix_d.tex:L123` | `S_3^{sup}--survival association` | `association between sourcing scores and survival` |

`Kolmogorov--Smirnov`、`41--43` 等属于标准专名或范围，保留即可。

### 2. 斜体与加粗

`environment_construction.tex:L169,L175-176` 发现三处正文 `\textit`。

建议直接改成：

> The sourcing component measures agreement with the highest-quality supplier. Pricing and order coverage use a shared reference demand function.

未发现大面积正文 `\textbf` 或 `\emph` 滥用。表格最佳值、表头和 prompt 原始结构中的强调不应机械删除。

Figure 和 Table caption 几乎统一使用首句加粗，可以保留一致的模板样式，也可以去掉。其优先级低于正文修改。

### 3. 分号与冒号

优先清理以下非必要标点密集位置。

| 文件 | 行号 |
|---|---|
| `abstract.tex` | L21 |
| `introduction.tex` | L95 |
| `environment_construction.tex` | L56,L99,L131,L161,L171 |
| `evaluation_protocol.tex` | L31 |
| `experiment.tex` | L19 |
| `analysis.tex` | L26,L31–33,L38–40,L53,L61,L64,L134–145,L151 |
| `conclusion.tex` | L10 |
| `limitations.tex` | L12 |
| `appendix_a.tex` | L69,L105–107,L130,L158–161,L173–178,L199,L287 |
| `appendix_b.tex` | L38,L51 |
| `appendix_c.tex` | L34,L39,L48,L67,L87,L89,L97,L119 |
| `appendix_d.tex` | L27,L36–38,L62,L107 |
| `appendix_e.tex` | L33,L39,L43,L54 |

公式引导、结构化列表、JSON、原始提示词以及文献格式中的必要标点不应被视为普通行文违规。

例如 `limitations.tex:L9-13` 可改为：

> Weekly replays underestimate sales volume and recover only part of the observed cross-price relationships. Changes in demand calibration may therefore alter policy rankings.

### 4. 首次出现缺少解释的术语

| 位置 | 问题 | 建议 |
|---|---|---|
| `introduction.tex:L77` | OR 缩写未显式展开 | `OR-Composite, a rule-based operations research (OR) policy, ...` |
| `appendix_a.tex:L96,L104-108` | C2ST、AUC、M-set 未充分定义 | `A classifier two-sample test (C2ST) measures distinguishability through the area under the receiver operating characteristic curve (AUC).` 同时定义 M-set 的选择标准 |
| `appendix_b.tex:L12` | Jeffreys upper bound 缺少直观作用 | `The policy ranks suppliers by a one-sided 95% upper credible bound on their return probabilities.` |
| `analysis.tex:L29` | `pp` 首次出现未展开 | `at least one percentage point` |
| `analysis.tex:L95-110` | CI 在表头首次出现 | `All rollouts [95% confidence interval]` |
| `appendix_e.tex:L35-37` | API 默认参数缺乏具体说明 | `GPT-5.5 uses the provider’s default sampling configuration.` 并在设置表中列出已知参数 |
| `evaluation_protocol.tex:L16` | Reflection 与引用的 Reflexion 名称不同 | `Reflection adapts Reflexion by adding an end-of-day critique.` |

`LLM`、`SKU`、`FIFO`、`KS` 在现稿中已有展开，不需要重复扣分。

### 5. 生造大写名称

未发现严重的大写伪专有名词问题。`RetailBench` 和 `OR-Composite` 可以作为作者定义并持续使用的名称。

`Privileged Heuristic`、`Decision Quality`、`Anomaly Response` 等在普通正文中应统一采用小写通用名词，图表标题可以保留 Title Case。

### 6. 相邻重复主语和机械句式

需要重点处理的连续结构包括：

- `introduction.tex:L29-33` 的 `Existing benchmarks / Several business benchmarks`。
- `introduction.tex:L56-74` 的多次 `To ... we ...`。
- `environment_construction.tex:L175-202` 的连续 `For ...`。
- `experiment.tex:L49-57` 的 `Decomposing / Performance / Cross-model comparison` 等抽象主语。
- `analysis.tex:L126-145` 的 `First / Second / Descriptively`。
- `appendix_d.tex:L103-108` 的连续 `With rating feedback ...`。
- `limitations.tex:L9-23` 的 `As Appendix ... / In addition / Finally`。

全文没有严重的连续 `We / We / We` 起句问题。主要问题是用名词化、被动结构和句首状语轮换来维持形式变化，导致实际语义主语不够清楚。

---

## m12　[WRITING] 图表、交叉引用、匿名性与结论段仍有提交风险

### Figure 1

**位置**　`tex/sections/introduction.tex:L1-9`，PDF 第 2 页。

当前图以两组抽象对照说明 benchmark 差异，`Poor decisions`、`Short-horizon decision`、`Poor quantitative calibration` 属于概念标签，读者无法从图中看到这些问题如何发生。

建议改成一个具体的经营轨迹。

- 读取供应商报价和退货记录。
- 选择一个供应商并提交数量。
- 展示对应评价变化和后续需求。
- 展示发生缺货之后的实际反应。

若采用示例数字，必须明确标注为 illustrative example，或直接选择真实的匿名运行片段。

### Figure 2

**位置**　`tex/sections/related_work.tex:L1-6`，`paper.txt:L222-236`。

存在明确的交叉引用错误。

| 图内标注 | 实际章节 |
|---|---|
| Data-Grounded Environment §3.2 | §3.1 |
| Agent Interface §3.3 | §3.2 |

建议在此图中突出日内时间顺序和隐藏状态的可见性，将当前供应商、库存、需求、评价等并列模块改成带有状态变化的交互流程。

建议 caption：

> Each trading day begins with an observable store snapshot. The agent inspects records and submits orders, prices, and shelf updates. The simulator then settles sales, refunds, ratings, inventory changes, and rent.

### Figure 3 与 Figure 5

**位置**

- `tex/sections/experiment.tex:L37-46`
- `tex/sections/appendix_c.tex:L6-15`

Figure 3 应标出有效样本量，特别是 \(S_4\) 的缺失值。参考策略的 \(S_1,S_2\) 建议显示为 `N/A` 或 `By design`，避免与实测百分数并列。

Figure 5 的 20% 参考线只适用于 supplier component，应通过单独面板或局部标注避免跨指标误读。

### Conclusion

**位置**　`tex/sections/conclusion.tex:L1-14`。

当前第一句话将环境、交互、评价和两种参考策略压缩成一个长名词串，后半段重复摘要的因果措辞。

推荐完整替换为：

> RetailBench evaluates how language agents manage purchasing, pricing, and replenishment under delayed customer feedback. Six of 57 rollouts complete 180 trading days. GPT-5.5 achieves 22.7% of the mean final net worth of OR-Composite. Order coverage shows the strongest association with survival among the decision components. Controlled sourcing experiments further show that customer ratings can amplify the financial cost of choosing cheaper suppliers. These results motivate testing whether explicit demand forecasts and inventory calculations improve agent decisions.

### 双盲提交检查

**位置**　`tex/main.tex:L74-87`。

PDF 首页正确显示 Anonymous ACL submission，但审稿包中的 LaTeX 源文件保留了未匿名化的作者信息。若这些源文件会作为公开审稿附件上传，存在双盲风险。

建议对实际上传的补充材料执行匿名化检查。本评审没有使用这些信息进行任何身份查询或评分。

---

# 六、建议新增或重组的关键图表

当前论文已经有足够多的数据，主要欠缺能够直观建立论证关系的展示形式。

## 1. 正文核心图应改为一张可追踪的经营决策案例

建议将 Figure 1 与 Figure 2 的部分内容合并。

| 时间 | Agent 可见信息 | Agent 行动 | 环境隐藏机制 | 轨迹评价 |
|---|---|---|---|---|
| Day \(t\) | 历史销量、库存、报价、退货 | 选择供应商并下单 | 批次质量锁定 | \(S_1,S_2,S_3\) |
| Day \(t+L\) | 到货与库存 | 上架、定价 | 顾客购买 | \(S_3^{price}\) |
| Subsequent days | 退货与平均评分 | 调整采购 | 评价改变需求 | 经营结果 |
| Stockout window | 库存与在途信息 | 补货或不补货 | 实际交货 | \(S_4\) |

该结构能把 benchmark 的设计和诊断直接连接起来，也避免使用大量抽象方块。

## 2. 把已有的关键消融移入正文

Table 11 已经提供足够清楚的 interaction。

**现有实验的净资产结果**

| Rating feedback | Quality-first | Cheapest quote | Quality-first advantage |
|---|---:|---:|---:|
| On | 94,333 | 10,334 | +83,999 |
| Off | 106,177 | 108,008 | −1,831 |
| Interaction | | | **+85,830** |

这张小表比正文 `analysis.tex:L34-42` 的长句更容易理解，并且直接说明为什么要在 Benchmark 中构造评价反馈机制。

## 3. 展示 order sizing 与供应商经济价值的交互

直接重组 Table 12 的已报告结果。

| Order-sizing scale | Quality-first 完成数 | Cheapest 完成数 | 净资产差额 |
|---|---:|---:|---:|
| \(0.25\times\) | 0/3 | 0/3 | −259 |
| \(0.45\times\) | 3/3 | 0/3 | +42,395 |
| \(1.00\times\) | 3/3 | 2/3 | +87,993 |

建议正文使用两个小型折线图，同时展示 survival 和 net worth。图中应保留单个种子的结果或不确定性范围。

---

# 七、Exemplar-Anchored Scoring

## A. 已录用论文锚点

本轮选取三篇有正式 ACL Anthology 录用证据的论文。以下分项为本审稿人的同量表回评，并非论文历史审稿分数。官方论文集页面可以确认录用类别，没有使用未经核实的 OpenReview 分数。

| 锚点 | 正式录用 | Soundness | Excitement | Presentation | Reproducibility | Overall |
|---|---|---:|---:|---:|---:|---:|
| [Market-Bench](https://aclanthology.org/2026.acl-long.1853/) | ACL 2026 Main Long | 3.5 | 4.0 | 3.5 | 4.0 | 4.0 |
| [LongDS-Bench](https://aclanthology.org/2026.emnlp-main.584/) | EMNLP 2026 Main | 4.0 | 4.0 | 4.0 | 4.0 | 4.0 |
| [EnterpriseBench](https://aclanthology.org/2026.findings-emnlp.932/) | Findings of EMNLP 2026 | 3.5 | 3.5 | 3.5 | 3.5 | 3.0 |
| **RetailBench** | 当前版本 | **2.5** | **3.5** | **3.0** | **2.5** | **2.5** |

### Anchor 1　Market-Bench

**Market-Bench: Benchmarking Large Language Models on Economic and Trade Competition**  
ACL 2026 Main Long · [全文](https://aclanthology.org/2026.acl-long.1853.pdf) · `full_text`

可迁移的优点集中在：

- §1 将市场竞争、语言策略和经营约束组织成一个机制问题。
- §3 明确给出采购、资金、定价、消费者选择和观察结构。
- §4.1 给出初始化参数。
- §4.3 讨论低活跃度对福利和经营指标解释的影响。
- Appendix A–I 系统提供规则、输入输出示例、指标定义和具体参数。

该工作也存在单一市场配置及部分模型能力解释偏强的问题，因此 Soundness 和 Presentation 不给满分。

RetailBench 的长期经营和控制机制具有独立价值，但当前指标有效性和样本来源说明弱于这一锚点。

### Anchor 2　LongDS-Bench

**LongDS-Bench: On the Failure of Long-Horizon Agentic Data Analysis**  
EMNLP 2026 Main · [官方论文](https://aclanthology.org/2026.emnlp-main.584/) · [全文](https://arxiv.org/html/2605.30434v1) · `full_text`

与本文最可比的部分是从长期交互失败中定位具体过程错误。

- §2–3 将持续状态、依赖关系和评价对象形式化。
- Figure 2 使用真实任务中的多个 turn 展示状态变化。
- §5.2 为错误类型设置人工复核。
- §5.3 对同一 Agent 执行环境重置干预。
- Appendix C.3 报告盲法重标注的一致性。
- Appendix C.5 明确干预样本选择及对照比较方式。

RetailBench 不需要复制其人工标注方法，但需要同样重视诊断指标是否真的测量了所声称的能力。

### Anchor 3　EnterpriseBench

**EnterpriseBench: Benchmarking LLM Agents on Enterprise-Level Strategic Reasoning and Decision-Making**  
Findings of EMNLP 2026 · [全文](https://aclanthology.org/2026.findings-emnlp.932.pdf) · `full_text`

其 Beer Game 是相邻的库存控制任务。

- §2.3 明确限定 Agent 观察、动作和延迟反馈。
- §4.2 展示不同 backbone 下决策方法的相对表现发生变化。
- §4.3 通过人工检查及提示词变化检验部分评价模块。
- Appendix A.5 给出需求变化、初始库存、订单延迟、运输延迟、成本和其他参与者策略。
- Appendix A.11 报告额外适配和调用预算。

它的环境机制组合没有 RetailBench 丰富，因此本文的研究潜力并不低于这篇 Findings 锚点。当前主要差距仍然来自证据和复现。

---

## B. 分项比较

以三个锚点的分项中位数为评分卡中的 `anchor_score`。

| 分项 | 锚点中位数 | 本文 | 对比 | 主要原因 |
|---|---:|---:|---|---|
| Soundness | 3.5 | 2.5 | below | 指标跨尺度比较、LLM 因果外推、存活分析与样本依赖 |
| Excitement | 4.0 | 3.5 | below | 机制组合有价值，过程诊断和真实数据经营已有直接近邻 |
| Presentation | 3.5 | 3.0 | below | 正文重复、图表抽象、核心消融安排在附录 |
| Reproducibility | 4.0 | 2.5 | below | 运行批次、完整轨迹、随机机制、供应商参数和 OR 信息访问不完整 |

上述差距与模型规模、算力、论文名气或实验数量无关。即使只保留当前 57 条 rollout，若能完成合理的样本说明和轨迹重评，并将结论限定在证据边界内，本文仍然有机会获得明显更高的分数。

---

# 八、修改优先级与收敛建议

## P0　提交下一轮前必须解决

| 优先级 | 修改内容 | 对应问题 | 预期收益 |
|---|---|---|---|
| 1 | 重建实验来源表，明确 57/19、各批次、随机变量和配对口径 | C3、M3、M4 | Reproducibility 2.5 → 3.5 |
| 2 | 将 LLM 相关性与 OR 干预分开，统一全文 Claim | C1、M8、M11 | Soundness 2.5 → 3.0 |
| 3 | 增加同一动作上 evidence 与 decision 的条件分析，重构四阶段解释 | C2、M5、M6、M7 | Soundness 3.0 → 3.5 |
| 4 | 修正最低价提示混淆，补充关键干预或明确收缩结论 | M9、M10 | Soundness 3.5 → 4.0 |
| 5 | 重写近邻定位，移入核心消融和具体轨迹案例 | M12、M13、m5–m12 | Excitement 3.5 → 4.0，Presentation 3.0 → 4.0 |

这些预估是条件性评分变化，不能简单相加。

## P1　最值得投入的新实验

按照对 ACL Main 接收概率的预期贡献排序：

1. **LLM 层面的 quantity/sourcing 最小配对干预。**
2. **去除最低价示例的 prompt sensitivity。**
3. **需求尺度与品类聚合参数的策略稳健性检查。**
4. **统一随机机制下的关键 OR factorial 重复实验。**

相较于继续增加新模型，优先处理这些直接影响论文核心解释的问题更有价值。

---

# 九、最终审稿判断

**当前档位为 Borderline Findings，Overall 2.5。**

我认为 RetailBench 具备发展成 ACL Main 论文的潜力。最有价值的部分是交易拟合的需求结构与供应商评价反馈形成的长期经营机制，以及已经开展的参考策略干预。

但当前稿件把观察到的记录访问率、规则一致性、存活相关性和 OR 策略实验组合成了较强的 LLM 失败机制解释。这些证据之间仍需要更严格的连接。与此同时，完整轨迹子集、参考策略随机批次和若干关键机制尚未充分定义。

如果只润色语言、调整图表和补充引用，预计仍然在 2.5–3.0 档位。若完成 C1–C3 的实质性修正，并补充对提示混淆及需求尺度的有效性检查，论文有机会达到 3.5–4.0。

**收敛状态为 `NEEDS_REVISION`。本轮不建议直接结束迭代。**

<!-- SCORECARD_BEGIN -->
```json
{
  "scale": "arr",
  "anchors": [
    {
      "key": "marketbench",
      "venue": "ACL 2026 Main Conference, Long Papers",
      "source": "https://aclanthology.org/2026.acl-long.1853.pdf",
      "acceptance_evidence": "https://aclanthology.org/2026.acl-long.1853/",
      "why_comparable": "Market-Bench: Benchmarking Large Language Models on Economic and Trade Competition 与本文共同研究零售采购、定价、资金限制和多轮经营轨迹，正式录用类别为 ACL Main Long。其配置与指标说明较完整，但部分模型能力归因及市场配置泛化仍有限，因此按 Main 档而非 award 档校准。",
      "evidence": [
        "https://aclanthology.org/2026.acl-long.1853.pdf#Section1",
        "https://aclanthology.org/2026.acl-long.1853.pdf#Section3.1-3.6",
        "https://aclanthology.org/2026.acl-long.1853.pdf#Section4.1-4.3",
        "https://aclanthology.org/2026.acl-long.1853.pdf#AppendixA-I"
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
      "key": "longds",
      "venue": "EMNLP 2026 Main Conference",
      "source": "https://arxiv.org/html/2605.30434v1",
      "acceptance_evidence": "https://aclanthology.org/2026.emnlp-main.584/",
      "why_comparable": "LongDS-Bench: On the Failure of Long-Horizon Agentic Data Analysis 是正式录用的 EMNLP Main 交互式长期 Agent Benchmark。与本文共同关注持续状态、过程诊断、失败归因和受控干预。其错误标签验证与同一 Agent 的 reset intervention 为诊断有效性提供可迁移的评分依据。",
      "evidence": [
        "https://aclanthology.org/2026.emnlp-main.584.pdf#page=2",
        "https://arxiv.org/html/2605.30434v1#S3",
        "https://arxiv.org/html/2605.30434v1#S4",
        "https://arxiv.org/html/2605.30434v1#S5.SS2",
        "https://arxiv.org/html/2605.30434v1#S5.SS3",
        "https://arxiv.org/html/2605.30434v1#A3.SS3",
        "https://arxiv.org/html/2605.30434v1#A3.SS5"
      ],
      "scores": {
        "soundness": 4,
        "excitement": 4,
        "presentation": 4,
        "reproducibility": 4,
        "overall": 4
      }
    },
    {
      "key": "enterprisebench",
      "venue": "Findings of EMNLP 2026",
      "source": "https://aclanthology.org/2026.findings-emnlp.932.pdf",
      "acceptance_evidence": "https://aclanthology.org/2026.findings-emnlp.932/",
      "why_comparable": "EnterpriseBench: Benchmarking LLM Agents on Enterprise-Level Strategic Reasoning and Decision-Making 的 Beer Game 直接涉及部分可观察库存管理和延迟反馈，正式录用类别为 Findings。其分 backbone 比较、评价可靠性检查、资源预算与经营参数说明有助于校准 Findings 档位。",
      "evidence": [
        "https://aclanthology.org/2026.findings-emnlp.932.pdf#Section1",
        "https://aclanthology.org/2026.findings-emnlp.932.pdf#Section2.3",
        "https://aclanthology.org/2026.findings-emnlp.932.pdf#Section4.2-4.3",
        "https://aclanthology.org/2026.findings-emnlp.932.pdf#AppendixA.5",
        "https://aclanthology.org/2026.findings-emnlp.932.pdf#AppendixA.11"
      ],
      "scores": {
        "soundness": 3.5,
        "excitement": 3.5,
        "presentation": 3.5,
        "reproducibility": 3.5,
        "overall": 3
      }
    }
  ],
  "comparisons": [
    {
      "title": "STOCKTAKE: Measuring the Gap Between Perception and Action in LLM Agents with a Fair Oracle",
      "venue_year": "arXiv 2026-07-15",
      "source": "https://arxiv.org/pdf/2607.13618",
      "access": "full_text",
      "overlap": "长期库存管理、隐藏供应商与经营状态、基于相同观察流的参考策略、异常识别与行动结果分离、缺货及严重程度混淆分析。",
      "our_delta": "RetailBench 将显式信念评估转为工具访问审计，并加入多商品定价、商品级评价和内生需求反馈。其记录访问指标对认知状态的解释能力仍需验证。",
      "relation": "partial_overlap",
      "dims_affected": [
        "excitement",
        "soundness",
        "reproducibility"
      ],
      "evidence": [
        "https://arxiv.org/pdf/2607.13618#Section3.1-3.4",
        "https://arxiv.org/pdf/2607.13618#Section4",
        "https://arxiv.org/pdf/2607.13618#Section5",
        "tex/sections/related_work.tex:L17-19",
        "tex/sections/environment_construction.tex:L127-240"
      ]
    },
    {
      "title": "AutoVend: Benchmarking LLM Agents on Long-Horizon Autonomous Vending Operations",
      "venue_year": "arXiv 2026-10-27",
      "source": "https://arxiv.org/pdf/2610.36980",
      "access": "full_text",
      "overlap": "180 日经营、真实销售数据校准、吸引力选择模型、库存竞争、交货和过期、规则库存控制基线及多维经营结果分析。",
      "our_delta": "RetailBench 增加商品级季节价格参数、动态供应商质量、客户评价反馈和记录访问至缺货反应的结构化审计。AutoVend 的重点是多地点资源配置和实体执行成本。",
      "relation": "partial_overlap",
      "dims_affected": [
        "excitement",
        "soundness",
        "presentation"
      ],
      "evidence": [
        "https://arxiv.org/pdf/2610.36980#Section3.2",
        "https://arxiv.org/pdf/2610.36980#Section3.3",
        "https://arxiv.org/pdf/2610.36980#Section4.1",
        "https://arxiv.org/pdf/2610.36980#Section5.1-5.5",
        "tex/sections/environment_construction.tex:L23-104",
        "tex/sections/appendix_a.tex:L73-133"
      ]
    },
    {
      "title": "E-Commerce Bench: Evaluating LLM Agents on Long-Horizon Autonomous Business Operation",
      "venue_year": "arXiv 2026-08-31",
      "source": "https://arxiv.org/pdf/2608.30730",
      "access": "full_text",
      "overlap": "采购、定价、履约、供应商缺陷、类别和商店容量竞争、退货与商店声誉改变后续需求。",
      "our_delta": "RetailBench 使用交易拟合的商品季节性价格斜率和随机品类选择机制，以商品评分传递供应商质量影响，同时增加易腐库存及动作级规则审计。",
      "relation": "partial_overlap",
      "dims_affected": [
        "excitement",
        "presentation"
      ],
      "evidence": [
        "https://arxiv.org/pdf/2608.30730#Section3.4.3",
        "https://arxiv.org/pdf/2608.30730#Section3.4.4",
        "https://arxiv.org/pdf/2608.30730#Section3.4.5",
        "tex/tables/benchmark_comparison.tex:L19-32",
        "tex/sections/related_work.tex:L13-15"
      ]
    },
    {
      "title": "AI Agents for Inventory Control: Human-LLM-OR Complementarity",
      "venue_year": "arXiv 2026-02-13",
      "source": "https://arxiv.org/pdf/2602.12631",
      "access": "full_text",
      "overlap": "InventoryBench 使用真实和合成需求、随机交货期、多期订单决策、OR 补货策略及 LLM 与 OR 的协作比较。",
      "our_delta": "RetailBench 将单商品外生需求库存决策拓展至多商品内生需求，联合评估供应商、价格、补货与现金流反馈。",
      "relation": "partial_overlap",
      "dims_affected": [
        "excitement",
        "soundness"
      ],
      "evidence": [
        "https://arxiv.org/pdf/2602.12631#Section3",
        "https://arxiv.org/pdf/2602.12631#Section3.1",
        "https://arxiv.org/pdf/2602.12631#Section4.1-4.5",
        "tex/sections/related_work.tex:L17-19",
        "tex/sections/appendix_b.tex:L4-45"
      ]
    }
  ],
  "literature_checked": [
    {
      "title": "Market-Bench: Benchmarking Large Language Models on Economic and Trade Competition",
      "venue_year": "ACL 2026 Main Long",
      "source": "https://aclanthology.org/2026.acl-long.1853.pdf",
      "access": "full_text",
      "used_for": "anchor",
      "note": "正式录用的多轮零售竞争环境，采购与定价机制、活动强度解释及附录复现细节可用于 M7、M12 和评分校准。"
    },
    {
      "title": "LongDS-Bench: On the Failure of Long-Horizon Agentic Data Analysis",
      "venue_year": "EMNLP 2026 Main",
      "source": "https://arxiv.org/html/2605.30434v1",
      "access": "full_text",
      "used_for": "anchor",
      "note": "官方录用页为 https://aclanthology.org/2026.emnlp-main.584/。错误分类人工复核、持续状态分析和匹配干预可用于 C1、C2、M13 的校准。"
    },
    {
      "title": "EnterpriseBench: Benchmarking LLM Agents on Enterprise-Level Strategic Reasoning and Decision-Making",
      "venue_year": "Findings of EMNLP 2026",
      "source": "https://aclanthology.org/2026.findings-emnlp.932.pdf",
      "access": "full_text",
      "used_for": "anchor",
      "note": "Beer Game 的观测、延迟、成本、库存控制设计与跨 backbone 对照适用于 M9 和复现性评价。"
    },
    {
      "title": "STOCKTAKE: Measuring the Gap Between Perception and Action in LLM Agents with a Fair Oracle",
      "venue_year": "arXiv 2026-07-15",
      "source": "https://arxiv.org/pdf/2607.13618",
      "access": "full_text",
      "used_for": "novelty",
      "note": "已直接研究库存控制中的识别与行动差距、同观测参考策略和缺货严重程度混淆，需在 C2、M12 中明确与本文记录审计的区别。"
    },
    {
      "title": "AutoVend: Benchmarking LLM Agents on Long-Horizon Autonomous Vending Operations",
      "venue_year": "arXiv 2026-10-27",
      "source": "https://arxiv.org/pdf/2610.36980",
      "access": "full_text",
      "used_for": "missing_related_work",
      "note": "直接相关的真实销售校准、商品竞争、长期经营和规则库存控制基准。§3.3 的基准预测和校准消融适用于 M1、M12。"
    },
    {
      "title": "E-Commerce Bench: Evaluating LLM Agents on Long-Horizon Autonomous Business Operation",
      "venue_year": "arXiv 2026-08-31",
      "source": "https://arxiv.org/pdf/2608.30730",
      "access": "full_text",
      "used_for": "citation_check",
      "note": "§3.4.3–3.4.5 明确具备品类容量竞争以及退货、声誉、需求反馈，需要修正 M12 中过于简单的对照。"
    },
    {
      "title": "AI Agents for Inventory Control: Human-LLM-OR Complementarity",
      "venue_year": "arXiv 2026-02-13",
      "source": "https://arxiv.org/pdf/2602.12631",
      "access": "full_text",
      "used_for": "comparison",
      "note": "InventoryBench 已评估真实销售实例、随机交货期及 OR 基线。本文新增的内生多品类反馈具有独立价值。"
    },
    {
      "title": "CoffeeBench: Benchmarking Long-Horizon LLM Agents in Heterogeneous Multi-Agent Economies",
      "venue_year": "arXiv 2026-06-15",
      "source": "https://arxiv.org/pdf/2606.16613",
      "access": "full_text",
      "used_for": "citation_check",
      "note": "§3.3–3.5 包含供应商可靠性、消费者在零售商间转移、价格与品牌忠诚度及易腐库存。M12 应限定本文所指的同店商品间需求交互。"
    }
  ],
  "dimensions": {
    "soundness": {
      "score": 2.5,
      "anchor_score": 3.5,
      "vs_anchor": "below",
      "ours_evidence": [
        "tex/sections/abstract.tex:L19-23",
        "tex/sections/environment_construction.tex:L127-240",
        "tex/sections/experiment.tex:L49-68",
        "tex/sections/analysis.tex:L87-152",
        "tex/sections/appendix_c.tex:L94-148",
        "tex/sections/appendix_d.tex:L97-132"
      ],
      "anchor_evidence": [
        "https://arxiv.org/html/2605.30434v1#S5.SS2",
        "https://arxiv.org/html/2605.30434v1#S5.SS3",
        "https://arxiv.org/html/2605.30434v1#A3.SS3",
        "https://aclanthology.org/2026.acl-long.1853.pdf#Section4.3",
        "https://aclanthology.org/2026.findings-emnlp.932.pdf#Section4.3"
      ],
      "rationale": "本文的 OR factorial 能支持环境内部的机制解释，但跨阶段指标不具备统一尺度，完整轨迹相关性与 LLM 的因果结论之间仍有缺口。锚点对具体诊断对象提供了更直接的验证、活动条件分析或同一 Agent 干预。",
      "linked_issues": [
        "C1",
        "C2",
        "C3",
        "M1",
        "M2",
        "M5",
        "M6",
        "M7",
        "M8",
        "M9",
        "M10",
        "M11"
      ]
    },
    "excitement": {
      "score": 3.5,
      "anchor_score": 4,
      "vs_anchor": "below",
      "ours_evidence": [
        "tex/sections/introduction.tex:L29-80",
        "tex/sections/related_work.tex:L8-19",
        "tex/tables/benchmark_comparison.tex:L12-33",
        "tex/sections/environment_construction.tex:L23-104",
        "tex/sections/appendix_d.tex:L47-114"
      ],
      "anchor_evidence": [
        "https://aclanthology.org/2026.acl-long.1853.pdf#Section1",
        "https://aclanthology.org/2026.acl-long.1853.pdf#Section3.3",
        "https://arxiv.org/html/2605.30434v1#S3.SS1",
        "https://arxiv.org/html/2605.30434v1#S5.SS3",
        "https://aclanthology.org/2026.findings-emnlp.932.pdf#Section2.3"
      ],
      "rationale": "季节性商品价格响应、内生品类需求、供应商质量、评价和经营诊断的组合具有明确增量。STOCKTAKE、AutoVend、E-Commerce Bench 和 InventoryBench 已分别覆盖主要单项思想，现稿尚未充分展示组合机制带来的独特科学发现。",
      "linked_issues": [
        "C1",
        "C2",
        "M1",
        "M11",
        "M12",
        "M13"
      ]
    },
    "presentation": {
      "score": 3,
      "anchor_score": 3.5,
      "vs_anchor": "below",
      "ours_evidence": [
        "tex/sections/abstract.tex:L1-23",
        "tex/sections/introduction.tex:L56-123",
        "tex/sections/environment_construction.tex:L127-240",
        "tex/sections/analysis.tex:L18-68",
        "tex/sections/analysis.tex:L126-152",
        "paper.txt:L222-236",
        "paper.txt:L445-513"
      ],
      "anchor_evidence": [
        "https://aclanthology.org/2026.acl-long.1853.pdf#page=3",
        "https://aclanthology.org/2026.emnlp-main.584.pdf#page=2",
        "https://arxiv.org/html/2605.30434v1#S5",
        "https://aclanthology.org/2026.findings-emnlp.932.pdf#Section4.2"
      ],
      "rationale": "文章整体结构和主要术语可以理解，正文符合八页限制。与锚点相比，具体经营案例不足，Introduction 重复，关键消融放在附录，分析段落过度依赖数字堆叠和强判断性措辞，Figure 2 的章节标注也存在错误。",
      "linked_issues": [
        "M12",
        "M13",
        "m1",
        "m4",
        "m5",
        "m6",
        "m7",
        "m8",
        "m9",
        "m10",
        "m11",
        "m12"
      ]
    },
    "reproducibility": {
      "score": 2.5,
      "anchor_score": 4,
      "vs_anchor": "below",
      "ours_evidence": [
        "tex/sections/evaluation_protocol.tex:L8-24",
        "tex/sections/appendix_a.tex:L40-71",
        "tex/sections/appendix_a.tex:L170-209",
        "tex/sections/appendix_b.tex:L5-58",
        "tex/sections/appendix_c.tex:L102-142",
        "tex/sections/appendix_d.tex:L13-27",
        "tex/sections/appendix_e.tex:L31-62"
      ],
      "anchor_evidence": [
        "https://aclanthology.org/2026.acl-long.1853.pdf#AppendixA-I",
        "https://arxiv.org/html/2605.30434v1#A3.SS1",
        "https://arxiv.org/html/2605.30434v1#A3.SS5",
        "https://aclanthology.org/2026.findings-emnlp.932.pdf#AppendixA.5",
        "https://aclanthology.org/2026.findings-emnlp.932.pdf#AppendixA.11"
      ],
      "rationale": "论文已提供大量公式、配置与提示说明，但同名种子的不同批次、19 条存档的选择规则、供应商生成函数、参考策略输入和价格成本重建仍无法从论文充分复核。已声明的代码发布不替代本轮论文内的协议说明。",
      "linked_issues": [
        "C3",
        "M1",
        "M2",
        "M3",
        "M4",
        "M5",
        "M8",
        "M9",
        "m2",
        "m3",
        "m4"
      ]
    }
  },
  "overall": 2.5,
  "overall_if_pending_results_hold": null,
  "confidence": 4,
  "verdict": "NEEDS_REVISION",
  "gap_to_accept": [
    {
      "action": "明确各实验批次、随机变量、种子配对关系及57条运行和19条存档的映射。统一环境和评分版本，并补齐供应商生成、评价参数及OR可见字段。",
      "issues": [
        "C3",
        "M3",
        "M4",
        "m2",
        "m3"
      ],
      "expected_gain": "reproducibility 2.5 -> 3.5，进一步提供可验证的统一运行协议可达到4"
    },
    {
      "action": "将LLM观察性结果与OR策略干预分开。保留强因果结论时增加相同Agent下的采购数量和供应商配对干预，并使用早期窗口重做生存分析。",
      "issues": [
        "C1",
        "M8",
        "M11",
        "m1"
      ],
      "expected_gain": "soundness 2.5 -> 3.5"
    },
    {
      "action": "验证四阶段指标的构念有效性。使用同一动作上的记录访问与决策结果分析，补充价格截断、库存覆盖和缺货事件筛选的敏感性检查。",
      "issues": [
        "C2",
        "M5",
        "M6",
        "M7",
        "m4"
      ],
      "expected_gain": "soundness 3.5 -> 4，presentation 3 -> 3.5"
    },
    {
      "action": "通过中性采购示例、分模型scaffold比较及需求尺度稳健性评估，分离提示诱导、决策策略和环境参数对核心结果的影响。",
      "issues": [
        "M1",
        "M2",
        "M9",
        "M10"
      ],
      "expected_gain": "soundness 3.5 -> 4，reproducibility 3.5 -> 4"
    },
    {
      "action": "补充AutoVend等紧邻工作，准确区分STOCKTAKE与本文的诊断对象。压缩重复背景，移入具体经营案例及核心factorial结果，统一术语、句式和图表交叉引用。",
      "issues": [
        "M12",
        "M13",
        "m5",
        "m6",
        "m7",
        "m8",
        "m9",
        "m10",
        "m11",
        "m12"
      ],
      "expected_gain": "excitement 3.5 -> 4，presentation 3 -> 4，核心证据缺口同步解决后Overall有望达到4"
    }
  ]
}
```
<!-- SCORECARD_END -->
