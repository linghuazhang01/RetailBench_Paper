# RetailBench（匿名 ACL 投稿）独立审稿报告

**审阅范围**：通读了 `main.pdf` 全部 17 页（含图表页面图像）和 `main.txt`，未访问工作目录外的任何本地文件。联网核查均为 `abstract_only`（arXiv 摘要页或检索摘要）。两处未能读取：Kilts Center 的 Dominick's 页面（HTTP 500）和 aclanthology `2026.acl-long.1853`（TLS 失败），相关判断已标注为未核实。论文内的提示词模板（Figure 4、6）属于被审材料，未发现试图指挥审稿人的嵌入指令。

---

## 1. 总体印象与核心判断

**论文内容**：一个 180 天、96 SKU、19 品类的单店超市长程运营基准。需求参数由 Dominick's 扫描数据拟合，叠加模拟的供应商质量周期、评分反馈、新闻事件。配套两条规则参考策略（OR-Composite、Privileged Heuristic）和四个过程分数 S1–S4。评测 7 个 LLM、3 种 scaffold、57 条 rollout。结论是 agent 能收集证据但不能转化为决策，两大弱点是订货量校准差和偏好最便宜供应商。

**最关键优势**：
- 工程完成度高，附录细节密集，消融较同类论文更自觉（尤其 Table 10 的 2×2）。
- 我复算的所有关键数字内部自洽：22.9%、15.9%、63.7%、55.6%、61.8%、26,463、84,181；Figure 2 加权均值 75.4/68.0/42.1；Table 6 与 Table 2 互相吻合；Table 10 的现金流恒等式成立。

**最关键短板**：
1. 两大发现之一（最便宜供应商 → 评分 → 需求）完全由一个手工设定、未经数据校准的反馈函数驱动。作者自己的消融显示关掉它惩罚即为零。
2. S3/S4 以 agent 不可见的隐藏状态为参照，信息对等策略的上限只有约 50–58%，且两个"弱点"在度量上机械耦合。
3. 头条数字来自单模型、单 scaffold、n=3；LLM 只跑 3 个 seed。
4. 每日清空上下文加 50k token 裁剪的 harness，直接混淆"收集了证据却不会用"的核心叙事。

**判断**：目前是 Findings 水平，距 Main 有明确但可弥补的差距。

---

## 2. ARR 量表打分

| 维度 | 分数 | 一句话理由 |
|---|---|---|
| Soundness | 2.5 | 数字自洽，但关键结论依赖人为机制和隐藏状态度量，统计功效不足 |
| Excitement | 3.0 | 联合定价、供应商、补货并配 OR 参照有价值；"看得到做不好"的结论已被近邻工作报告过 |
| Presentation | 3.5 | 正文叙事清晰；附录过密，关键证据全在附录，符号有冲突 |
| Reproducibility | 3.0 | 参数披露多且声称开源；但提示词是"reconstructed"，模型版本、解码参数、预仿真历史生成方式缺失 |
| **Overall** | **3.0** | Findings；介于 2.5 与 3.0 之间，取 3.0 是因为工程和消融扎实 |
| Confidence | 4 | 全文和附录逐项核算过；未读代码，近邻工作仅核到摘要 |

**对标**：
- 论文自己引用的同期工作在覆盖面上明显更强（均为 `abstract_only`）：E-Commerce Bench 评 18 个前沿模型，Business Arena 15 个，EnterpriseArena 23 个 LLM × 4 框架，STOCKTAKE 用 50 个 seed，MerchantBench 有人类参与者基线。
- 本文是 7 个模型、3 个 seed、无人类基线，闭源前沿模型只有 GPT-5.5 且仅 ReAct。
- CEO-Bench 摘要（2026-06）已出现 GPT-5.6 Sol 和 Claude 系列，所以 "even the strongest agent, GPT-5.5" 只能说是被测集合中最强。

**ACL 契合度**：中等。任务本质是运筹仿真加工具调用。唯一的语言理解成分（新闻）不进入任何过程指标，评论文本根本不暴露给 agent（见 M6）。更像 NeurIPS D&B 的稿件；投 ACL 需强化语言成分的评测。

**Gap to Accept**：
- 证明结论对评分反馈强度稳健，而非该机制的产物。
- 过程指标改为信息对等的参照。
- 更多 seed、更多前沿模型，并排除 harness 混淆。

---

## 3. 主要优点

1. **决策空间耦合度高于近邻**：同时包含定价、供应商、补货、陈列、保质期、现金约束（§3.1–3.2，Table 1）。库存类基准多把需求视为外生。
2. **双层参考策略设计合理**：可见信息的 OR-Composite 与读取隐藏状态的 Privileged Heuristic 并列（§3.4，App. B），给出信息价值的上下界。
3. **消融较坦诚**：Table 10 明确显示评分通道关闭后惩罚消失。L1007–1010 承认 S3sup "tracks agreement with contemporaneous quality rankings rather than full economic optimality"。L1060–1064 承认 Table 9 不能隔离纯信息效应。
4. **有干预实验而非只做相关性**：§5.4 和 Table 12 的 2×2 wrapper 干预是正确的方法论方向，Table 11 的 2×3 交互也有信息量。
5. **数值一致性好**：正文、图表、附录交叉核算未发现矛盾。

---

## 4. 分级问题清单

### CRITICAL

**C1 [CONTENT] "短视选最便宜供应商"这一核心发现由未校准的人为机制驱动**

- **位置**：p4 L208–209 "designed rating and news feedback"；p12 L883–888（g_c(r)，X_c∈[0.30,1.25]）；p16 Table 10；p15 L1074–1080。
- **问题**：
  - Table 10 显示评分→需求通道关闭时，最便宜采购没有任何净值惩罚（107,051 vs 106,759）；开启时损失 87.7%。惩罚的存在和量级完全取决于手工设定的 f_c^rev，论文没有给出任何数据校准或文献依据。
  - 按未平滑的 g_c 粗算，X_c=1.25、r*=3.7 时，均分从 4.5 降到 3.7 会使 ρ^rev≈−1.0，即 [1+ρ]_+ 归零、需求清空；X_c=0.30 时约 −24%。这是我的估算，但量级说明该通道在部分品类下是"断崖式"的。
  - 最便宜采购的退货率达 13.2–14.6%（Table 9/10），暗示报价与质量之间有内置负相关。但 A.4（L861–869）只说 "quotes cycle around product base cost while hidden quality drifts"，没有交代两者如何耦合。
  - Privileged 比 OR-Composite 高 44% 也主要来自这一通道。整个基准的排名被单一合成杠杆主导，与标题中的 "Data-Grounded" 不相称。
- **修改建议**：
  - 对 f_c^rev 强度做扫描（0、0.25×、0.5×、1×），报告 LLM 与 OR 的差距和模型排名是否稳健。
  - 明确写出报价–质量耦合的生成方式。
  - 把摘要和结论改为条件性表述，例如 "under the simulator's designed rating-feedback channel, cheapest-quote sourcing…"。

**C2 [CONTENT] S3/S4 以隐藏状态为参照，上限不可达，两个"弱点"机械耦合**

- **位置**：p5 L302–343（Eq. 7–10）；p14 L987–1010（Eq. 17）；p7 Figure 2；p8 Table 3；p14 Table 7、Figure 5。
- **问题**：
  - **S3sup 上限约 50%**：它用隐藏的当期 θ 打分。只用可见信息的 OR-Composite 只有 49.6%，Table 12 中套用 OR 规则的干预也只有 49.2–50.1%。由正文数字反推，LLM 的 S3sup 均值约 20.9%（3×42.1−64.0−41.3），基本等于 Figure 5 的 20% 随机线。
  - **S3sup 与生存无关**：Table 3 中全体相关 +0.08，模型内 −0.26。论文没有讨论这个与叙事相反的负相关。
  - **参考需求不含评分和新闻**：Eq. 17 的 d̂ 用无噪声隐藏参数，不含 ρ^rev、ρ^news。选了低质供应商、评分下滑的 agent 真实需求已低于 d̂，此时理性的少订会被判为 "under-ordering"。所以 "40.5% under-ordering" 与供应商问题不是两个独立弱点。
  - **S4 不是独立阶段**：它是 S3qty 在缺货后 7 天内的条件版本（L339–342 直接复用 Eq. 8）。OR-Composite 自己在 43.9% 的可行动缺货上不合格（Table 7）。净值最高的 Privileged 缺货日占比 68.9%，高于多数 LLM（Table 2，该列无方向箭头）。
  - **只对已执行动作打分，不惩罚不作为**：初始零售价是随机的（L826–827 "uniformly initialized retail prices"），从不调价不扣分；|B_p|=0 时 S3price 如何处理没有说明。
  - **S3price 参照不是店铺最优**：p* 是单品、单期、不计库存约束和保质期、不计同品类自家商品蚕食的利润最大化。
  - **S1 是风格指标**：它排除全店查询（L289–292），高效使用全表或 `execute_code` 的 agent 被扣分；参考策略的 100 分是构造性的。`execute_code` 内的读取是否计入 S1/S2 没有说明。
- **修改建议**：
  - 用信息对等上限归一化，例如以可见证据下的后验最优供应商为准，或像 STOCKTAKE 那样构造同观测流的 Bayes 滤波 oracle。
  - d̂ 纳入当期 ρ^rev、ρ^news，或改用已实现需求。
  - 加入"应动作而未动作"的遗憾型指标。
  - 明确承认 S4 与 S3qty 重叠并报告二者相关。
  - Figure 2 中标注可见信息上限。

**C3 [CONTENT] 统计证据不足，跨不同存活期比较净值**

- **位置**：摘要 L016–020；p6 L389–406、L413–430；Table 2、3、6、12；p15 L1081–1084。
- **问题**：
  - 头条 "22.9%" 来自 GPT-5.5 仅 ReAct 的 3 条 rollout；其余模型是 3 scaffold × 3 seed 混合求均值和标准差。对比口径不一致。
  - 每个配置每个 seed 只跑 1 次，无法区分环境方差与 LLM 采样方差。
  - Table 12 只有均值，无 SD/CI。"超加性 26,463" 和 "closes 55.6%" 建立在 3 个 seed 上。
  - Table 3 把 57 条按模型和 seed 聚簇的 rollout 当独立样本做 bootstrap；Within 列没有 CI。
  - 破产 run 的 "final net worth" 取自各自的 H_τ，不可比。Grok-4.3 平均只活 43.3 天，净值 6,057 却是除 GPT-5.5 外最高；51 个破产 run 中 26 个净值为正（L549–552）。
  - 过程分数同样在不同长度、不同阶段构成的轨迹上计算，与生存的相关存在构成效应。
  - 作者能为 OR 消融跑 10 个 seed，却只给 LLM 跑 3 个。
- **修改建议**：
  - 主表改为 ReAct-only 的均衡对比，至少 5–10 个 seed，核心模型同 seed 重复。
  - 报告配对差值和聚簇 bootstrap CI。
  - 净值按同一截止日（如第 30/60/90 天）或清算口径比较。
  - 过程分数按固定时间窗报告。

**C4 [CONTENT] Harness 设计混淆"证据到决策的鸿沟"的归因**

- **位置**：p15–16 L1099–1112；Table 2 Tokens 列；Figure 6。
- **问题**：
  - 每个交易日开启新对话。输入超过 50k token 时裁剪最早的交互轮次。跨日记忆只靠 notes。`execute_code` 每次调用隔离且只读。
  - 多数模型日均消耗 450k–1,054k token（Table 2），在 ≤50 轮内极可能频繁触发裁剪。S2 只检查"是否查询过"，被裁掉的证据仍然得分。这直接动摇 "reliably collect evidence but struggle to translate it" 的解释。
  - 表现最好的 GPT-5.5 恰好是 token 最少的（178.7k/d），与该混淆一致。
  - 论文没有报告以下数据：因轮次耗尽或连续 5 轮无效调用而结束的天数占比、各模型的工具调用失败率、推理强度/温度/API 版本。弱模型的失败可能是格式或循环问题，而非决策能力。
- **修改建议**：
  - 报告裁剪触发率，以及决策时证据仍在上下文中的比例。
  - 增加不裁剪或大上下文、跨日保留摘要的对照。
  - 给出逐模型的无效调用和轮次耗尽统计。
  - S2 改为检查证据在动作时刻是否仍在上下文中。

### MAJOR

**M1 [CONTENT] "identical information access" 掩盖了先验知识和状态的不对等**

- **位置**：L016、L105–107、L345–351、p13 L929–965。
- **问题**：
  - OR-Composite 的结构内嵌了仿真器设计者的知识：60 天窗口正好对应评分回看窗口；按退货风险字典序优先选供应商；每品类上架 2 个 SKU，与立方聚合（Eq. 2）下品类扩张的边际递减相匹配。
  - 它持有跨日程序状态，LLM 每日清零。
  - "not tuned on seeds 41–43"（L932–934）不排除在其他 seed 上调参。
  - 另外，OR-Composite 换成最便宜采购后净值只有 11,763–15,796，低于 GPT-5.5 的 21,881。也就是说 GPT-5.5 与 OR 的差距有很大一部分可能就是 C1 的那个通道。
- **修改建议**：
  - 改写为 "same observable records, but with designer-encoded structural priors"。
  - 增加朴素基线：随机供应商或最便宜供应商加 base-stock。
  - 增加"把 OR-Composite 规则写入提示词或作为工具提供"的 LLM 条件。
  - 增加由 LLM 一次性写出策略代码再执行的 code-as-policy 基线。

**M2 [CONTENT] "transaction-grounded" 的范围和验证被高估**

- **位置**：p11 L805–842；Table 4；p4 L229–232。
- **问题**：
  - 真正来自数据的只有单品 logit 的 α_j、季节性价格斜率和客流。品类内交互是把独立拟合的单品参数代入固定指数 3 的聚合器（"fixed exponent of 3"），没有估计。
  - A.3 承认约一半交叉价格敏感度为负，是 "category-expansion mechanics" 而非真实互补，即同品类内出现"互补"的人工产物。
  - Eq. 12 没有处理价格内生性（促销、陈列）。只用正销量观测，且按 β_j<0、季节幅度、残差方差挑选 SKU，存在选择偏差。
  - 季节性只进入价格斜率，没有截距项，设定不寻常且未论证。
  - 验证只在周度、无评分/新闻、无 7× 缩放、84/96 个 SKU 上做了边际分布 KS，没有朴素模型对照、样本外似然或价格响应误差。日度分解（σ²/25）、7× 客流、成本基准、保质期 21–60 天、租金均无依据。
  - 论文没有列出 19 个品类。凭我对该数据集的记忆（未能在线核实），Dominick's 以包装品和日化为主，"perishable" 很可能是人为标签。
  - 所有 rollout 共享同一门店、同一 180 天窗口（1991-09-07 起），场景多样性约等于 1。
- **修改建议**：
  - 用一张表列出各机制是 fitted、literature 还是 designed。
  - 报告聚合指数的拟合或敏感性分析，以及对朴素基线的样本外误差。
  - 列出品类和 SKU 清单。
  - 增加多门店、多起始日场景。

**M3 [CONTENT] 干预实验的因果外推不足**

- **位置**：§5.4 L569–591；App. F L1119–1165；Table 12。
- **问题**：
  - 只在 DeepSeek-V4-Pro + ReAct 上做，3 个 seed，无方差。
  - wrapper 用 Eq. 16 重算数量后，若 IP 已高于目标，订单是否被取消没有说明。这会改变声称保留给 LLM 的 "order timing"。
  - agent 看到被改写的成交回执，其后续行为分布发生偏移。
  - 结论更准确地说是"OR 规则好"，而非对各模型弱点的普适归因。剩余 44.4% 的差距（时机、陈列、定价）没有分解。
- **修改建议**：
  - 至少在 GPT-5.5（存活但净值低）和一个弱模型上复现。
  - 报告逐 seed 结果和 CI。
  - 增加定价和时机的干预臂。
  - 说明 q≤0 时的处理规则。

**M4 [CONTENT] 模型和 scaffold 覆盖不足**

- **位置**：L395–406。
- **问题**：
  - 没有 Claude、Gemini 系列；GPT-5.5 只跑 ReAct。
  - 7 个模型都没有引用、版本号或访问日期。
  - "model choice has a greater influence than prompting structure"（L427–430）建立在标准差高达 25–52 的 18 条 rollout 上，没有做检验。
- **修改建议**：补 2–3 个前沿闭源模型，GPT-5.5 补全三种 scaffold，对该结论做方差分解或混合效应模型。

**M5 [CONTENT] 相关工作：同名公开预印本未被讨论，新意定位偏强**

- **位置**：§2 L137–177；Table 1。
- **问题**：
  - 按主题检索时出现两条同名 arXiv 条目：2603.16453（2026-03，v3 修订于 2026-07）和 2606.15862（2026-06，已撤回，撤回说明称系误作新稿提交）。两者摘要描述的是单店超市、data-grounded、7 个 LLM、180 天评测、privileged oracle、净值/销量/存活，与本文高度重合。
  - 我只核对了内容，刻意没有查看作者信息，无法也不应判断它们是否是本文的前身。
  - 两种情形都需要处理：若是他人工作，必须引用并区分，且存在命名冲突；若是同一工作的早期版本，按 ARR 预印本政策不影响录用，但请 AC 知悉。
  - "看得到但做不好"的核心结论已由 STOCKTAKE（perception–action gap，fair oracle，50 seeds）和 EnterpriseArena（"failures compounded across observation, action timing, and capital sizing"）报告，正文没有承认这一重合。
  - Business Arena 摘要称有 skill-level 指标和动作级损益归因，是 Table 1 "过程诊断"新意最近的对手，值得正面比较。
  - 未引用：EcoGym（arXiv 2602.09514，NeurIPS 2026）、Vending-Bench 2 / Arena、Market-Bench（arXiv 2604.05523）；以及 RL/OR 环境如 OR-Gym（后者凭记忆，未检索核实）。
- **修改建议**：补引并在 Table 1 加行；把新意收敛为"联合决策 + 可见/特权双参照 + 动作级审计"。

**M6 [CONTENT] 语言相关组件没有被评测，部分是摆设**

- **位置**：Table 5 标题 "(individual review texts are not exposed)"；L918–927；L892–903；Figure 1；Figure 6。
- **问题**：
  - 93,727 条合成评论文本根本不暴露给 agent，对基准没有任何作用，却出现在 Table 4、Figure 1 和 Table 1 的 "Review ✓" 中。
  - 新闻占每日 20 条中约 10% 相关，但 S1–S4 和 S2 的证据集都不含新闻。OR-Composite 完全忽略新闻仍得 95k。没有"关闭新闻"的消融。
  - 系统提示词写 "recent reviews having stronger effects"，而机制是 60 天等权均值（L249–250）。提示词与环境不一致。
- **修改建议**：
  - 要么暴露评论文本并评测其利用，要么从贡献中删去该语料。
  - 增加新闻利用度指标和新闻开关消融。
  - 修正提示词。

**M7 [CONTENT] 可复现性缺口**

- **位置**：Figure 6（"reconstructed from the run logs"）；L1113–1115（"summarized"）；L264–266；L966–978。
- **问题**：
  - 没有给出原始提示词。
  - 3 个月预仿真历史由什么策略、什么供应商组合生成没有说明。这直接决定 r̄_j0 和 OR-Composite 的初始退货统计。
  - Privileged 的 "baseline demand estimate Ȳ_j" 没有定义，且需求被供给侧新闻乘子缩放（L973–976），逻辑可疑。
  - "recorded stockout-day rate" 标注见 "Section 4.1"，而 §4.1 只是提了名字，没有定义。
  - 没有 API 费用或总 token 成本。按 Table 2 粗算，单条 180 天 GPT-5.5 rollout 约 3,200 万 token。
- **修改建议**：附原始提示词全文、历史生成过程、成本表和所有指标的显式定义。

**M8 [CONTENT] Limitations、许可、伦理、匿名性不充分**

- **位置**：p9 L610–623。
- **问题**：
  - Limitations 只有 10 行，没有提合成反馈机制、3 个 seed、单场景、模型覆盖、harness 限制。
  - 声称公开 "processed data"，但没有讨论 Dominick's 数据的使用和再分发条款。二手来源称其仅限学术研究并需致谢，官方页面我未能打开。Amazon Reviews 2023 和 HF `ashraq/financial-news-articles` 的许可也没有讨论。
  - L621 的 "code" 是超链接，我没有点开。请确保它指向匿名化仓库。
  - 没有 Ethics Statement。
- **修改建议**：补许可合规段落和伦理声明，扩写 Limitations。

### MINOR

- **m1 [WRITING]** 摘要 L026–030："closes 55.6% of the net worth gap between DeepSeek-V4-Pro with OR-Composite" 有语病。建议改为："Replacing the agent's order quantities and supplier choices with OR-Composite's rules closes 55.6% of the net-worth gap between DeepSeek-V4-Pro (ReAct) and OR-Composite."
- **m2 [WRITING]** L233–236："with quoted lead times of 2–7 days and cyclical quotes and hidden quality scores" 连用两个 and。L257 "stochastic quoted delays" 自相矛盾，应说明报价是区间、实际到货在区间内采样。
- **m3 [WRITING]** 符号冲突或未定义：
  - σ_j 同时表示回归残差（L819）和 OR 的需求标准差（L947）。
  - b 同时表示批次和缓冲天数（L954）。
  - ℓ 同时表示保质期和求和下标（L844）。
  - 𝓑 是动作集，B_jt 是缺货指示。
  - V_ct、I^sell 没有正式定义。
  - L^max、L_j（midpoint）、L̃ 三种提前期没有统一说明。
- **m4 [WRITING]** 术语不一致：Figure 1(b) 写 "Short-horizon decision"，正文写 "short-sighted decision-making"。"Privileged Heuristic" 与 "privileged heuristic" 大小写混用。
- **m5 [VISUAL/LAYOUT]** Table 1（p3）字号过小，列组用 "Cash|"、"Events|" 的竖线拼凑，只在表头和末行出现。建议用 `\cmidrule` 分组，并在附录说明各 ✓/◐/✗ 的判定依据。
- **m6 [VISUAL/LAYOUT]** 支撑核心论断的 Figure 5、Tables 10–12 全在附录，审稿人没有义务阅读附录。建议把 Table 12 和 Table 10 的精简版放进正文，可压缩 Table 3 或 §2 腾出版面。
- **m7 [VISUAL/LAYOUT]** 
  - p14：Table 6、Figure 5、Table 7、Table 8 与 Eq. 17 交错，公式的 "where…" 被隔到右栏顶部。
  - p17：Figure 6 下方孤悬 5 行正文（L1161–1165）。
  - p12：Eq. 14 被 Table 5 隔断。
  - p8：Table 3 下方孤行 "replenishment."（L526）。
  - Figure 5 的 "random supplier" 标注贴近坐标轴。
- **m8 [WRITING]** Table 2：
  - Tokens 列没有定义是输入加输出还是其一，"↓" 的方向性存疑。
  - Return/Expired 在不同存活期之间不可比。MiniMax 平均存活 63 天，而保质期为 21–60 天，过期率天然偏低，却被加粗为最佳。
  - Table 9 标题 "matched controls from an independent ablation batch" 表述含糊。
- **m9 [WRITING]** 参考文献：
  - 多条标题大小写没有保护："Ai agents…Human-llm-or"、"Ceo-bench"、"Can llm agents be cfos?"、"Merchantbench"、"Coffeebench"、"Stocktake"。
  - Sahoo et al. 应引正式版：Information Systems Research 29(3):723–738, 2018（检索确认，`abstract_only`）。
  - 用 Ellram (1995) 支撑 "hidden quality scores"、用 Sahoo et al. 支撑退货概率区间 [0.02, 0.30]，引用关系牵强。
- **m10 [WRITING]** Table 3 的 "Seeds" 列含义需要一句话说明（配置排名在 seed 间的一致性）。"Within" 列应补 CI。
- **m11 [WRITING]** Table 4 把 α_j 列在 "Demand slopes" 下。"40 shelf slots"（L390–391）与 "40 SKUs" 口径应统一。Limitations 被编号为 §7，ACL 模板通常不编号。
- **m12 [CONTENT]** 破产规则（连续 5 天负现金）叠加空货架开局，对流动性极敏感。OR-Composite 半年回报约 219%，毛利约 47%（由 Table 10 推算），远超真实超市水平。"realistic" 的措辞应收敛。

---

## 5. 给作者的关键问题

1. 把 f_c^rev 的强度缩放到 0、0.25×、0.5× 时，GPT-5.5 与 OR-Composite 的净值比、各模型排名分别是多少？报价与质量是如何耦合生成的？
2. S3qty 和 S4 的参考需求若纳入当期 ρ^rev、ρ^news（或用已实现需求），"under-ordering 40.5%" 以及 S3qty 与生存的相关还剩多少？可见信息下 S3sup 的理论上限是多少？
3. 各模型每日触发上下文裁剪的频率是多少？下单时所需证据仍在上下文中的比例是多少？因轮次耗尽或无效调用结束的天数占比是多少？不裁剪时结论是否保持？
4. 三个月预仿真历史由何种策略生成？OR-Composite 的超参数（60 天、z=1.28、b=2、T_cyc=6、每品类 2 个 SKU）是如何、在哪些 seed 上确定的？
5. 干预实验在 GPT-5.5 和一个弱模型上的结果如何？Table 12 的逐 seed 数值是多少？数量 wrapper 在 q≤0 时如何处理？
6. arXiv 2603.16453 与 2606.15862 两篇同名工作与本文是什么关系？（请以不破坏匿名的方式经 AC 说明。）

---

## 6. 迈向 ACL Main 的最优先改动

按投入产出比排序：

1. **评分反馈强度敏感性扫描，并明示报价–质量耦合**（对应 C1）。只需跑规则策略和少量 LLM，成本最低，直接决定第二个核心发现能否成立。
2. **过程指标改为信息对等口径**（对应 C2）。多为离线重算、无需新 rollout：d̂ 纳入 ρ，S3sup 以可见证据最优为准并标注上限，加入不作为惩罚，说明 S4 与 S3qty 的关系。
3. **Harness 混淆诊断**（对应 C4）。先从已有日志统计裁剪率和无效调用率，再补一个不裁剪对照。
4. **扩充统计与覆盖**（对应 C3、M3、M4）。ReAct-only 均衡主表，≥5 个 seed；补 2–3 个前沿模型；干预实验扩到 ≥3 个模型并报告 CI；净值按统一截止日比较。
5. **定位与合规**（对应 M5–M8）。处理同名预印本和近邻工作；删除或真正启用评论文本和新闻评测；补许可、伦理和原始提示词。

**预估**：
- 1–3 到位且结论基本稳健：Overall 可到 **3.5**。
- 1–5 全部到位、主要发现在更强模型和更多 seed 下保持：可到 **4.0**。
- 若扫描显示结论对评分通道强度高度敏感，则应重写主张，届时上限约 3.0–3.5。

---

## 联网核查来源

全部为 `abstract_only`：

- [InventoryBench, arXiv 2602.12631](https://arxiv.org/abs/2602.12631)
- [STOCKTAKE, arXiv 2607.13618](https://arxiv.org/abs/2607.13618)
- [CEO-Bench, arXiv 2606.18543](https://arxiv.org/abs/2606.18543)
- [E-Commerce Bench, arXiv 2608.30730](https://arxiv.org/abs/2608.30730)
- [MerchantBench, arXiv 2607.28956](https://arxiv.org/abs/2607.28956)
- [CoffeeBench, arXiv 2606.16613](https://arxiv.org/abs/2606.16613)
- [AIM-Bench, arXiv 2508.11416](https://arxiv.org/abs/2508.11416)
- [Business Arena, arXiv 2608.08621](https://arxiv.org/abs/2608.08621)
- [EnterpriseArena, arXiv 2603.23638](https://arxiv.org/abs/2603.23638)
- [DeepSeek-V3.2, arXiv 2512.02556](https://arxiv.org/abs/2512.02556)
- 同名预印本（仅核对内容，未查看作者）：[arXiv 2603.16453](https://arxiv.org/abs/2603.16453)、[arXiv 2606.15862](https://arxiv.org/abs/2606.15862)
- [EcoGym, arXiv 2602.09514](https://arxiv.org/abs/2602.09514)
- [Market-Bench, arXiv 2604.05523](https://arxiv.org/abs/2604.05523)
- [Sahoo et al., ISR 2018](https://pubsonline.informs.org/doi/fpi/10.1287/isre.2017.0736)
- [Hou et al., ACL 2026](https://aclanthology.org/2026.acl-long.147/) / [arXiv 2403.03952](https://arxiv.org/abs/2403.03952v1)
- [Vending-Bench 2 (Epoch AI 页面)](https://epoch.ai/benchmarks/vending-bench-2)
- Dominick's 数据概况（二手来源）：[UN scanner-data catalogue](https://un-task-team-for-scanner-data.github.io/price-stats-data-catalogue/dominiks.html)

本文引用的上述 arXiv 条目均真实存在，题名和作者与参考文献列表一致。
