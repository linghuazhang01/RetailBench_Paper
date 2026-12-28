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
