# RetailBench `build/main.pdf` 三模型独立盲审汇总（PDF-Only）

- 审稿时间：2026-12-29T16:22:17
- 审稿对象：`/Users/linghuazhang/Desktop/Project/RetailBench_Paper/build/main.pdf`（修改时间：2026-12-29T16:06:51，788496 bytes）
- 盲审隔离目录：`/Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf`（仅含 `main.pdf, main.txt`）

| 审稿人 | 实际模型 | 状态 | 越界审计 | 对话 ID | 回复文件 |
|---|---|---|---|---|---|
| Claude Fable 5.2 | `claude-fable-5-2` | `ok` | 0 | `21795bca-ff22-4deb-8aee-ff398a20c21a` | `/Users/linghuazhang/Desktop/Project/RetailBench_Paper/reviews/pdf-only-20261229/fable/round-01-response.md` |
| Gemini 4 Carbon | `gemini-4-carbon-high` | `ok` | 0 | `94fda4ca-99ae-4097-91a7-0633296ade31` | `/Users/linghuazhang/Desktop/Project/RetailBench_Paper/reviews/pdf-only-20261229/carbon/round-01-response.md` |
| Codex 6.3 Astra | `gpt-6.3-astra` | `ok` | 0 | `01a2c0e4-9d0a-79f2-9a2c-b327f01c87e6` | `/Users/linghuazhang/Desktop/Project/RetailBench_Paper/reviews/pdf-only-20261229/astra/round-01-response.md` |

---

## Claude Fable 5.2 (`claude-fable-5-2`)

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

---

## Gemini 4 Carbon (`gemini-4-carbon-high`)

# ACL / ARR 匿名投稿独立审稿报告

审稿材料：[main.pdf](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.pdf)（17 页匿名编译稿，含审稿行号 `001–1165`）及辅助文本索引 [main.txt](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.txt#L1-L3802)。

---

### 1. 总体印象与核心判断（Summary & Verdict）

本文提出 **RetailBench**，一个面向大语言模型智能体（LLM Agents）长程零售运营决策的仿真评测基准（[main.pdf](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.pdf) p. 1, lines `009–030`）。智能体需在最多 180 个交易日、部分可观测条件下，通过 21 个工具（含只读查询、Python 沙箱与业务执行动作）管理一家超市横跨 19 个品类的 96 个易腐商品（SKUs），协同完成货架选品（40 个货位）、动态定价、供应商选择与库存补货，并在连续 5 日现金为负时触发破产提前终止（p. 3, lines `179–189`；p. 4, lines `263–280`）。为突破以往商业仿真仅看最终净资产的“黑盒评测”，作者利用真实超市扫描数据（Dominick’s Finer Foods）拟合基础需求与季节性价格斜率，叠加合成的供应商质量漂移、退货/评分反馈与市场新闻冲击，并构建了两个规则参考策略（同观测接口的 `OR-Composite` 与读取隐状态的 `Privileged Heuristic`）以及覆盖商品监控（$S_1$）、证据收集（$S_2$）、决策质量（$S_3$）与缺货响应（$S_4$）的四阶段诊断指标（pp. 3–5, Sections `3.1–3.4`）。在 7 个 LLM、3 种脚手架共 57 条轨迹上的实验表明：仅 6 条轨迹存活满 180 天，最强模型 `GPT-5.5` 的平均期末净资产仅为 `OR-Composite` 的 `22.9%`；多数模型能收集证据却难以转化为定量校准的补货与兼顾长期口碑的供应商选择，而在 `DeepSeek-V4-Pro (ReAct)` 上用 `OR-Composite` 规则接管补货量与供应商选择可弥合 `55.6%` 的净资产差距（pp. 6–8, Sections `4–5`）。

**核心裁决判断（Borderline Findings，倾向大修后方可录用，当前版本不建议进入 ACL Main）：**
- **最关键优势**：问题切入点精准，“四阶段过程诊断 + 同信息边界 OR 参考策略 + 执行层因果干预（$2\times 2$ wrapper intervention）”构成了一套逻辑闭环的分析框架，超越了单纯刷榜式的 Agent Leaderboard。
- **决定拒稿/降档的最关键短板**：深入核查数学公式与附录细节后，本文存在**三项直接动摇核心指标有效性与机制归因的硬伤（CRITICAL）**及多项实验/定位缺陷：（1）**主指标期末净资产 $\text{NW}_{H_\tau}$ 在可变破产时刻 $H_\tau$ 结算存在严重跨期不可比与可刷分漏洞**——第 1 天花光现金买货、第 5 天现金破产的空转策略即可获得 `+27,000` 净资产，直接击败存活 180 天的最强模型 `GPT-5.5`（`21,881`），且该失真已在 Table 2（`Grok-4.3` 存活 43.3 天却净资产排第二）和 Table 6 中实际发生；（2）**过程评估参考需求 $\hat{d}_{jt}(p)$（Eq. 17）遗漏了评分反馈 $\rho_{jt}^{\text{rev}}$ 与新闻冲击 $\rho_{jt}^{\text{news}}$**，导致当评分下滑使真实需求萎缩近半时，按真实需求理性下单反而会被 $S_3^{\text{qty}}$ 与 $S_4$ 系统性误判为“订货不足（under-ordering）”，且缺货率指标公式与文字定义自相矛盾；（3）**需求聚合模型（Eqs. 2–3）违背 McFadden 嵌套 Logit 一致性**（三次方聚合配一次方份额），导致约一半同品类竞品在数学上呈现**互补品而非替代品**的交叉价格弹性（Appendix A.3 自认），同时所谓“贪图低价供应商的短视性”完全依赖未经验校准的合成评分悬崖函数 $g_c(r)$（Table 10 显示关闭该合成通道后，选最低报价反而净资产更高）。此外，作为 ACL 投稿，文中耗时合成的 93,727 条评论文本**根本未向 Agent 开放**，唯一开放的新闻文本既未被 `OR-Composite` 读取也未被 $S_1$–$S_4$ 与实验分析触及，语言交互核心性偏弱。

---

### 2. ARR 量表打分（1–5 分，步长 0.5）

- **Soundness: 2.5** — 仿真工程与 `OR-Composite` 消融设计扎实，但可变终止时刻净资产 $\text{NW}_{H_\tau}$ 的跨期失真、Eq. 17 参考需求遗漏评分/新闻乘子、Eqs. 2–3 嵌套 Logit 指数不匹配导致的竞品互补伪影，以及 50k token 截断对“收集了证据却不用”的混淆，削弱了核心定量结论的严密性。
- **Excitement: 3.5** — 将运筹学（OR）参考策略与过程级归因引入长程零售 Agent 评测具有较高跨学科启发价值，但自然语言模态（评论未开放、新闻未分析）在决策闭环中的边缘化降低了对 ACL 读者的兴奋度。
- **Presentation: 3.5** — 正文行文简练克制、表格排版干净无溢出，但关键符号（如 $V_{ct}$、`Stockout (%)` 公式）在正文缺失定义，180 天长程基准缺乏任何时间序列演化曲线图，且表图间模型排序不一致。
- **Reproducibility: 3.0** — 附录给出了大量方程与离线合成 Prompt，但缺少全部 7 个闭源/开源模型的精确 API 快照版本号、采样温度、推理/思考 token 预算、`execute_code` 内部查询的计分规则，且部分文字与公式存在出入。
- **Overall: 2.5**（*Borderline Findings*；低于 Findings 稳妥录用线 3.0 与 ACL Main 录用线 4.0）
- **Confidence: 4.5** — 完整精读并推演了全部 17 页正文与附录方程、逐表核算了数值关系，并联网核查了 2024–2026 年商业/供应链/库存 Agent 近邻基准。

#### 与近两年顶会同类 LLM Agent Benchmark 录用论文的对标说明
对标近期顶会代表性 Agent 基准——如 **WebArena**（Zhou et al., ICLR 2024）、**SWE-bench**（Jimenez et al., ICLR 2024）、**TheAgentCompany**（Xu et al., NeurIPS 2025）以及 ACL 社区同领域的 **SupChain-Bench**（Guan et al., ACL 2026 Findings, `arXiv:2602.07342`, `abstract_only`）——高水平主会 Benchmark 通常具备两项特质：（1）**主评测指标不可被退化策略轻易博弈（non-gameable）且仿真底层机制内部自洽**；（2）**在 NLP 顶会中，非结构化语言理解/交互是任务成败的一等公民（first-class citizen）**。RetailBench 在“过程诊断 + OR 对照干预”的方法论设计上优于许多仅报告最终资产的商业沙盒预印本，但指标可博弈性（`C1`）、评估基准偏差（`C2`）与计量模型内部不一致（`C3`）使其严谨度尚不及上述顶会主会工作。

#### ACL / ARR 契合度简评与“距 ACL Main 录用线的核心差距（Gap to Accept）”
1. **NLP / 语言模态契合度断层**：本文在 Appendix A.4 与 Figure 4 大篇幅展示用 DeepSeek-V3.2 合成了 93,727 条商品评论与 29,343 篇新闻，但 Table 5 却注明 `(individual review texts are not exposed)`——Agent 只能看结构化数值表格和每日 20 篇新闻；而完全不读新闻文本的纯数值规则 `OR-Composite` 就能拿到 `95,653` 净资产，正文甚至没有任何实验检验 LLM 是否阅读或受益于新闻文本。这使任务实质退化为“结构化数据库 API 上的数值运筹控制”，与 ACL 核心关切脱节。
2. **主指标与诊断指标的计量可信度缺口**：必须修正破产时刻净资产 $\text{NW}_{H_\tau}$ 的跨期偏差（`C1`）、对齐 Eq. 17 参考需求与真实动态需求（`C2`）、修复嵌套 Logit 份额公式或量化其影响（`C3`），并排除 50,000 input tokens 强制截断对“证据—决策鸿沟”的干扰（`M2`）。
3. **实验设计的统计覆盖与归因完整性**：仅 3 个随机种子、最强模型 `GPT-5.5` 仅跑单一脚手架、缺失 Claude 与 Gemini 两大主流模型家族、干预实验仅在单一模型上进行且仍有 `44.4%` 的净资产差距未解释（选品与下单时机缺位）。

---

### 3. 主要优点（Strengths）

1. **“同信息边界 OR 策略 + 特权启发式”双锚点与四阶段诊断设计具有方法论示范价值**（[main.pdf](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.pdf) pp. 4–5, Sections `3.3–3.4`, lines `281–386`；[main.txt](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.txt#L845-L1183)）：不同于仅汇总期末收益的商业评测，本文将轨迹拆解为 $S_1$（商品监控）、$S_2$（行动前新鲜证据收集）、$S_3$（供应商/定价/补货量三维决策质量）和 $S_4$（缺货后 7 日恢复响应），清晰区分了“信息获取失败”与“定量执行失败”。
2. **多耦合长程零售运营闭环设计贴近真实商业张力**（pp. 3–4, Section `3.1`, lines `190–262`；pp. 11–12, Appendix `A`）：在 180 天跨度内同时纳入 96 个易腐 SKU 的保质期损耗（$\ell_j \in [21, 60]$）、2–7 天随机交货期、40 货位容量限制、每日固定租金（600/天）导致的现金流破产约束，以及 FIFO 批次质量驱动的退货与滞后评分反馈，使早期补货失误与长期口碑侵蚀产生真实的跨期复利后果。
3. **超越被动观测的受控消融与在线包装器因果干预（Wrapper Intervention）**（p. 8, Sections `5.3–5.4`, lines `555–591`；pp. 15–17, Tables `9–12`）：作者不仅在 `OR-Composite` 上通过 $2\times 2$（开关评分反馈通道，并扩展至 10 个种子 `41–50` 验证，p. 15, lines `1081–1084`）和 $2\times 3$（缩放订货量）消融拆解了机制交互，还通过拦截 `place_order` 在 `DeepSeek-V4-Pro (ReAct)` 上实施 $2\times 2$ 在线干预，定量展示了补货校准与供应商校准的超可加协同增益（交互项 `+26,463`）。
4. **跨模型与跨脚手架方差对比揭示了有价值的实证现象**（p. 6, Section `4.2`, lines `423–430`；p. 8, Table `3`；p. 14, Table `6`）：控制模型差异后，$S_1/S_2$ 与存活天数的组内秩相关降至 `0.18 / 0.16`，而补货量质量 $S_3^{\text{qty}}$ 保持 `+0.67`（Table 3），且模型能力差异远大于 ReAct / Reflection / Plan-and-Act 提示结构差异，对 Agent 工程实践有直接参考意义。

---

### 4. 分级问题清单（Issues: CRITICAL / MAJOR / MINOR）

---

#### CRITICAL Issues（直接影响结论可信度与录用判断）

##### C1. `[CONTENT]` 期末净资产 $\text{NW}_{H_\tau}$ 在可变破产日 $H_\tau$ 结算导致跨期严重不可比，且存在“首日梭哈破产即可击败所有 LLM”的指标漏洞
- **位置**：[main.pdf](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.pdf) p. 3, lines `184–189`；p. 7, Table `2`；p. 8, lines `550–552`；p. 12, Appendix `A.4`, Eq. `(14)`, lines `913–917`；p. 14, Table `6`（[main.txt](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.txt#L597-L601), [main.txt](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.txt#L2607-L2661)）。
- **问题与根因**：
  1. 论文规定连续 5 日负现金在有效跨度 $H_\tau \le 180$ 提前终止，并以终止时刻的 `terminal net worth NW_{H_\tau}` 作为主指标（p. 3, lines `185–188`）。根据 Eq. `(14)`：
     $$\text{NW}_t = F_t + \sum_{b \in \mathcal{I}_t} c_b \max\!\left(0, 1 - \frac{d_{bt}^{\text{age}}}{\ell_b}\right) + \sum_{o \in \mathcal{P}_t} C_o$$
     在途订单按 **100% 采购成本 $C_o$** 计入净资产，库存按采购成本线性折旧计入净资产，且**一旦在 $H_\tau < 180$ 破产终止，后续 $(180 - H_\tau)$ 天共 $600 \times (180 - H_\tau)$ 的固定房租不再扣除**！
  2. **退化刷分策略反例**：假设一个零智能策略在第 1 天用全部 `30,000` 初始现金下单购买交货期 7 天的商品（不上架销售）。第 1–5 天每日扣除房租 `600`，第 5 天收盘现金 $F_5 = -3,000$，触发连续 5 日负现金破产（$H_\tau = 5$）。此时按 Eq. `(14)` 计算其期末净资产为 $\text{NW}_5 = -3,000 + 30,000 = \mathbf{+27,000}$——**无需卖出一件商品，即可在主指标 Net worth 上击败存活满 180 天的最强模型 `GPT-5.5`（`21,881`，累计支付了 `108,000` 房租）以及其余全部 6 个 LLM！**
  3. **该失真已实际污染核心实验表格**：正文 p. 8, lines `550–552` 提到 `"Of the 51 runs that end in bankruptcy, 26 retain positive net worth after accounting for inventory."` 在 Table 2（p. 7）中，`Grok-4.3` 平均仅存活 **43.3 天**（全场最短），却凭借破产时未变现库存录得 **`6,057`** 的平均净资产，高居 **所有 LLM 第二名**，远超存活 139.0 天的 `DeepSeek-V4-Pro`（`2,613`）和存活 101.6 天的 `Kimi-K2.6`（`-497`）；同理 `Qwen3.5-397B-A17B`（存活 58.9 天，净资产 `2,652`）也反超 `DeepSeek-V4-Pro`。在 Table 6（p. 14）中，`Plan-and-Act` 存活天数少于 `ReAct`（`78.2` vs. `85.0` 天），净资产却高出 6 倍（`4,050` vs. `651`），同样受早期破产截断房租与库存估值影响。
- **可执行修改建议**：
  1. **修正 180 天统一跨度净资产核算（Horizon-Normalized Net Worth, $\text{NW}_{180}$）**：若轨迹在 $H_\tau < 180$ 破产，要么（a）破产清算时库存与在途易腐品按清算折扣率（如 `0` 残值，与过期零残值一致，或固定折价率）估值，或继续计提破产锁定状态直至第 180 天（或至少将主财务指标改为 **Cumulative Operating Cash Profit / Net Worth at Day 180 with bankruptcy liquidation**）；要么（b）采用双层字典序主指标（先按是否存活 180 天分层，或报告仅限 180 天完赛轨迹的净资产 + 全跨度日均净现金流）。
  2. 在 Table 2、Table 6 和 Table 12 中补充修正后的统一跨度财务指标，重新检验模型与脚手架排名是否翻转。

##### C2. `[CONTENT]` 评估器参考需求 $\hat{d}_{jt}(p)$（Eq. 17）遗漏评分与新闻乘子，系统性扭曲 $S_3^{\text{qty}}$、$S_3^{\text{price}}$ 与 $S_4$；且缺货指标公式与文字定义自相矛盾
- **位置**：[main.pdf](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.pdf) p. 4, Eq. `(1)` & Eq. `(3)`；p. 5, lines `311–343`, Eqs. `(7)–(10)`；p. 7, Table `2` & lines `503–525`；p. 14, Appendix `C`, Eq. `(17)`, lines `987–1002`（[main.txt](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.txt#L3089-L3166)）。
- **问题与根因**：
  1. **参考需求 $\hat{d}_{jt}(p)$ 与真实环境需求脱钩**：真实环境中（Eq. 1, line `210`），商品吸引力为 $A_{jt} = e^{\alpha_j + \tilde{\beta}_{jt} p_{jt} + \epsilon_{jt}}[1 + \rho_{jt}^{\text{rev}} + \rho_{jt}^{\text{news}}]_+$。然而 Appendix C 的 Eq. `(17)`（p. 14, line `990`）在定义 $S_3^{\text{price}}$、$S_3^{\text{qty}}$ 与 $S_4$ 所依赖的确定性参考需求 $\hat{d}_{jt}(p)$ 时，令 `"noise-free attraction a_{it}(p) = \exp(\alpha_i + \tilde{\beta}_{it} p)"`，**完全丢弃了评分反馈项 $\rho_{it}^{\text{rev}}$ 和新闻冲击项 $\rho_{it}^{\text{news}}$**！
     - **致命评估偏差**：如 Table 10 所示，当 Agent 选择低价低质供应商导致评分下降时，真实销量会萎缩约 **46%**（`380.9k` $\rightarrow$ `206.1k`）。此时若 Agent 根据近期真实低销量理性下调订货量 $q_a$，由于分母 $\hat{d}_{jt}$ 仍按第 0 天未受损吸引力计算（约为真实需求的 2 倍），Eq. `(8)` 中的覆盖天数 $(\text{IP}_a^{\text{pre}} + q_a)/\hat{d}_{jt}$ 会被人为腰斩，从而被 $S_3^{\text{qty}}$ 和 $S_4$ **误判为“订货不足（under-ordering）”**！反之，若 Agent 真按未折减的 $\hat{d}_{jt}$ 订货，在真实低需求下商品必将大量过期！同理，若 Agent 读懂负面/正面新闻（$\rho_{jt}^{\text{news}} \in [-0.5, 0.5]$）并相应减单/加单，也会被无视新闻的 Eq. `(17)` 反向惩罚（这也解释了为何读取真实新闻乘子的 `Privileged Heuristic` 在 Figure 5 中的 $S_3^{\text{qty}}$ 得分反而低于完全不看新闻的 `OR-Composite`）。
     - 此外，当现金紧缺时，Agent 为避免连续 5 日负现金破产而进行小批量保守补货（小于 $L_{jkt}^{\max} \hat{d}_{jt}$）在 Eq. `(8)` 中一概得 `0` 分；而 `OR-Composite` 在缺钱时直接跳过低优先级订单（line `962–965`），由于 $S_3^{\text{qty}}$ 仅对*已执行订单行*求平均，**完全不下单不扣分，部分补货反而扣分**。
  2. **缺货率（Stockout %）公式与文字矛盾及 Table 2 悖论**：p. 5, lines `332–333` 写出 $B_{jt} = \mathbf{1}\{j \in V_{ct}, D_{jt} > I_{jt}^{\text{sell}}\}$，紧接着文字却写 `"occurs when sampled demand strictly exceeds positive sellable stock"`（要求 $I_{jt}^{\text{sell}} > 0$，而指示函数中漏写了 $I_{jt}^{\text{sell}} > 0$）；同时 Table 2 中的 `"Stockout (recorded stockout-day rate, Section 4.1)"` 在 Section 4.1、Section 3.3 和 Appendix C 中**均无数学定义**。若代码按文字要求“正可售库存（$I_{jt}^{\text{sell}} > 0$）”才记录缺货，则某商品彻底断货归零后连续空架 50 天反而记为 **0 次缺货**！这直接导致了 Table 2 中未加解释的反常悖论：56 天破产、仅卖出 `5.3k` 件商品的 `GLM-5.1` 拥有全场“最低”缺货率（`29.8%`），而净资产最高（`137,891`）、卖出 `268.6k` 件的 `Privileged Heuristic` 缺货率却高达 `68.9%`！
- **可执行修改建议**：
  1. 澄清评估器代码中 Eq. `(17)` 是否确实遗漏了 $[1 + \rho_{it}^{\text{rev}} + \rho_{it}^{\text{news}}]_+$。若是，**必须用包含当日真实 $\rho_{it}^{\text{rev}}$ 与 $\rho_{it}^{\text{news}}$ 的期望需求 $\bar{D}_{jt}(p)$（即无噪声版 Eq. 3）重新计算所有轨迹的 $S_3^{\text{price}}$、$S_3^{\text{qty}}$ 与 $S_4$**，检验“40.5% under-ordering”结论是否稳健。
  2. 统一 $B_{jt}$ 的公式与文字定义，在正文或 Appendix C 明确给出 Table 2 `Stockout (%)` 的精确聚合公式，并补报标准库存服务水平指标（如 **Demand Fill Rate** $\sum Y_{jt} / \sum D_{jt}$ 或包含 $I_{jt}^{\text{sell}} = 0$ 的真实断货率），消除“空架零库存反而低缺货率”的误导。

##### C3. `[CONTENT]` 需求模型（Eqs. 2–3）违背嵌套 Logit 随机效用一致性导致约半数同品类竞品变成“互补品”，且“低价供应商短视陷阱”高度依赖未校准的合成评分悬崖函数 $g_c(r)$
- **位置**：[main.pdf](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.pdf) p. 1, lines `055–058`；p. 4, Eqs. `(2)–(4)`, lines `218–250`；p. 11, Appendix `A.1–A.3`, Eqs. `(12)–(13)`, lines `805–858`；p. 12, lines `884–889`；p. 16, Table `10`；p. 17, Figure `6`（[main.txt](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.txt#L2391-L2500)）。
- **问题与根因**：
  1. **嵌套 Logit 指数不匹配导致的“竞品互补”数学伪影**：在 McFadden (1974) 的标准嵌套 Logit（Nested Logit）模型中，若品类包容值（inclusive value）采用幂指数 $1/\mu = 3$ 聚合 $G_{ct} = (\sum_{i \in V_{ct}} A_{it}^3)^{1/3}$（Eq. 2），则与随机效用最大化一致的**品类内条件选择概率必须同样使用三次方权重** $v_{jt} = A_{jt}^3 / \sum_{i \in V_{ct}} A_{it}^3$（此时对任意 $\tilde{\beta}_{it} < 0$，交叉价格弹性 $\eta_{ji,t} > 0$ 恒成立，同品类商品严格互为替代品）。但作者在 Eq. `(3)` 中却混用了一次方份额 $w_{jt} = A_{jt} / \sum_{i \in V_{ct}} A_{it}$！如 Appendix A.3（lines `848–858`）求导所示，$\eta_{ji,t} = p_{it}\tilde{\beta}_{it}(\frac{v_{it}}{1+G_{ct}} - w_{it})$，当 $G_{ct} \ll 1$ 时高吸引力商品满足 $\frac{v_{it}}{1+G_{ct}} > w_{it}$，导致 $\eta_{ji,t} < 0$（即**给畅销品涨价反而导致同品类竞品销量下跌，给畅销品降价反而带动竞品销量上升**），且在双商品货架下出现比例高达约 **50%**（`"producing roughly equal shares of positive and negative sensitivities"`, lines `854–855`）！这不仅与引言批评前人“忽略竞品替代（overlook substitution among competing products, line `056`）”及系统提示词告知 Agent 的 `"same-category products interact and may substitute/cannibalize demand"`（Figure 6）直接冲突，而且 Eq. `(12)` 在拟合 Dominick’s 单品购买奇数比时既未过滤零销量截断偏差（仅在 `sales > 0` 上回归，line `810`），也未扣除历史货架上同品类竞品的共存效应。
  2. **供应商评分—需求悬崖缺乏实证校准，且 `OR-Composite` 规则针对该合成机制定制**：Dominick’s 1989–1992 线下超市扫描数据完全不包含供应商报价、退货率或 1–5 星线上评分。Table 10（p. 16）揭示了一个极其关键的事实：当关闭合成的评分—需求反馈通道（`Rating -> demand: Off`）、仅保留真实需求弹性与高达 `13.8%` 的全额零售价退货损失时，**始终选最低报价供应商的净资产（`107,051`）竟然高于 `OR-Composite` 的质量优先采购（`106,759`）**！换言之，按直接采购成本与退货期望成本（Total Cost of Ownership）权衡，选低价供应商在单元经济上原本是最优或无损的；LLM 之所以亏损 `87.7%`，完全源于 Appendix A.4（lines `884–889`）人工设计的分段折线平滑函数 $g_c(r) = 0.04(r-2)_+ + 0.20(r-3)_+ + (X_c - 0.24)(r - r_c^\star)_+$（$r_c^\star \in [3.7, 4.1], X_c \in [0.30, 1.25]$）在 3.8 星以上设置了极陡峭的需求悬崖（从 4.6 星跌至 2.5 星可令 $\rho_{jt}^{\text{rev}} \approx -0.9 \sim -1.4$，直接抹平甚至归零全部商品需求），且每售出 1 件仅有 `5%` 概率产生评分并平滑在 60 天窗口上，Agent 极难在短期内从噪声中辨识该隐式悬崖。与此同时，`OR-Composite` 采用**完全无视采购价格、纯粹按退货率上界字典序优先**的采购规则（Appendix B, line `946`），恰好迎合了该合成悬崖，而 $S_3^{\text{sup}}$ 也仅考核是否选中最高隐质量 $\theta_{jkt}$ 而不考虑性价比（Appendix C, lines `1006–1008`）。
- **可执行修改建议**：
  1. 在正文中坦诚区分哪些模块来自 Dominick’s 实证估计（基础吸引力、季节性价格斜率、客流）、哪些属于人工设计的合成压力测试机制（供应商周期、退货曲线、$g_c(r)$ 评分反馈、新闻冲击），并为 $g_c(r)$ 的斜率参数 $X_c$ 提供文献依据或敏感性分析（例如当评分弹性减半时结论是否仍成立）。
  2. 解释为何 Eq. `(3)` 不采用与 McFadden 嵌套 Logit 自洽的三次方条件份额 $A_{jt}^3 / \sum A_{it}^3$，并在正文 Section 3.1 与 Limitations 中明确交代“品类扩张溢出导致半数同品类商品呈现负交叉价格弹性”，同时修正 Figure 6 系统提示词中仅提替代/蚕食的表述偏差。
  3. 补充一个真正符合运筹学总拥有成本（TCO）的对比基线（如最大化预期单品毛利 $p_j(1-\hat{u}_{jkt}) - c_{jkt}$ 而非无视报价字典序排 $\hat{u}_{jkt}$），并在 $S_3^{\text{sup}}$ 旁补充经济最优采购一致率。

---

#### MAJOR Issues（显著影响审稿评价与论证严密性）

##### M1. `[CONTENT]` 作为 ACL 投稿，语言模态严重边缘化：合成的 93,727 条评论根本未向 Agent 开放，唯一开放的新闻文本既未被 `OR-Composite` 使用也无任何实验分析
- **位置**：[main.pdf](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.pdf) p. 2, Figure `1(a)`；p. 11, Table `4`；p. 12, Table `5` & lines `918–927`；p. 13, Figure `4`；p. 17, Figure `6`（[main.txt](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.txt#L2573-L2606), [main.txt](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.txt#L2664-L2786)）。
- **问题与根因**：
  1. **93,727 条合成评论成为“幽灵语料”**：Appendix A.4（lines `918–926`）和占据第 13 页半页篇幅的 Figure 4 详细描述了如何用 DeepSeek-V3.2 离线合成 93,727 条商品评论文本，甚至特别强调 `"without stating hidden numerical labels and frozen before evaluation"`（暗示防止向 Agent 泄露数值标签）。然而 Table 5 标题（p. 12）却括号注明：`(individual review texts are not exposed)`，21 个工具中也仅有返回数值均值的 `view_sku_avg_ratings`！同时，环境需求方程（Eq. 4）也仅使用 1–5 星数值均值 $\bar{r}_{jt}$。这意味着 93,727 条评论文本在**环境动力学和 Agent 观测两端均完全闲置**！更矛盾的是，Figure 6 系统提示词还告诉 Agent `"Customer reviews dynamically influence product demand... with recent reviews having stronger effects"`（实际上 Agent 看不到评论，且 60 天均值 $\bar{r}_{jt}$ 对窗口内评分等权平均，并无近期加权）。
  2. **市场新闻（23,281 篇）缺乏任何诊断与消融**：每日 20 篇新闻是 Agent 唯一接触的自然语言语料，但（a）`OR-Composite` 完全不读任何新闻仍取得 `95,653` 高分；（b）$S_1$ 与 $S_2$（Table 8）完全不考核新闻查询工具；（c）全文没有任何统计说明 LLM Agent 调用 `view_today_news` / `view_news_detail` 的频率，或新闻阅读对业绩是否有正向贡献。
- **可执行修改建议**：
  1. 明确交代 93,727 条评论文本为何未接入工具接口：若属于冗余遗留描述，应删减 Figure 4 左栏与 Table 4 中的误导性篇幅（把宝贵版面留给核心实验图）；若希望增强 ACL 相关性，强烈建议开放 `view_product_reviews` 工具（或提供“仅暴露评论文本、隐藏数值星级均值”的 NLP 评测变体）。
  2. 在 Section 5 中增加对**市场新闻语言理解**的专项分析（例如统计各模型调用新闻工具的比例、新闻冲击期间的价格/补货响应准确度，以及在 `Privileged Heuristic` / Agent 中消融新闻信号的收益差）。

##### M2. `[CONTENT]` 单日 50,000 input tokens 强制历史截断及 $S_1 / S_2$ 统计规则可能严重混淆“收集了证据却不会用”的核心结论
- **位置**：[main.pdf](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.pdf) pp. 4–5, lines `288–301`；p. 7, Table `2`；p. 14, lines `981–986`；p. 16, Appendix `E`, lines `1104–1112`；p. 17, Figure `6`（[main.txt](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.txt#L3561-L3568)）。
- **问题与根因**：
  1. **上下文截断导致“被计分的证据在下单前已被删除”**：Appendix E（lines `1106–1109`）规定：`"whenever the preceding execution prompt exceeds 50,000 input tokens, the runner prunes the oldest two assistant interaction rounds (or one round when two remain) before the next call."` 对比 Table 2 可见，各模型日均消耗高达 **`178.7k`–`1,054.2k` tokens/day**！这意味着除 `GPT-5.5`（`178.7k/d`）外，多数模型在单日多轮工具调用中极可能频繁触发 50,000 input tokens 阈值（对支持 128k–1M 上下文的现代大模型而言，50k 上限非常苛刻），导致**当天早些时候查询到的库存、销量、供应商退货率在日末调用 `place_order` 前已被运行器从 Prompt 中静默裁掉**！然而 $S_1$ 和 $S_2$ 仅回溯完整日志轨迹 $\tau$（`"S_2 checks only that required records were queried prior to action a"`, line `984`），不检查下单时刻该证据是否仍留在未被裁剪的上下文中！同时，若单日耗尽 50 轮上限自动强制日结（`"turn exhaustion closes the day"`, line `1111`），也会直接造成“查完证据来不及下单”（Section 5.2 中高达 `41.9%` 的可行动缺货在 7 天内没有任何新订单！）。
  2. **$S_1$ 排除全局查询与 `execute_code` 计分规则不明**：line `290` 与 `982` 规定 $S_1$ 排除全店全局列表查询（`excluding store-wide global listings`）。若某个模型为了节省轮数与 token 调用全店查询或通过 `execute_code` Python 沙箱内置镜像函数（Figure 6: `"helpers mirror read-only view_* tools"`）批量读取全店 96 个 SKU，其高效行为在 $S_1$（甚至可能 $S_2$，文中未说明沙箱内部 helper 调用是否计入 $S_1/S_2$）中反而会被判低分！（例如 `GLM-5.1` 的 $S_1=25.3\%, S_2=31.5\%$ 极低，但定价得分 $80.7\%$ 全场第一且 $S_3$ 与 $S_2=97.5\%$ 的 `Kimi-K2.6` 持平）。
- **可执行修改建议**：
  1. 统计并报告各模型单日触发 `50,000 input tokens` 截断的频率、触发 `50 turns` 耗尽强制日结的频率，以及调用 `place_order` 时所需证据**仍保留在当前未截断上下文窗口内**的真实留存率（Effective In-Context $S_2$）。
  2. 明确说明 `execute_code` 沙箱内调用只读 helper 是否计入 $S_1 / S_2$，并报告包含全局列表查询的广义商品监控覆盖率，验证 `GLM-5.1` 与 `Grok-4.3` 的低 $S_1/S_2$ 是否源于查询粒度偏好而非漏查数据。

##### M3. `[CONTENT]` 实验设计的统计功效、公平性与因果干预归因覆盖不足
- **位置**：[main.pdf](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.pdf) p. 6, Section `4.1`, lines `393–406`；p. 7, Table `2` & Figure `2`；p. 8, Table `3` & Section `5.4`；pp. 16–17, Appendix `F` & Table `12`（[main.txt](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.txt#L1200-L1255), [main.txt](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.txt#L3580-L3744)）。
- **问题与根因**：
  1. **非均衡脚手架对比拔高了 `GPT-5.5` 的相对优势**：其余 6 个模型均在 3 种脚手架上运行并取 9 条轨迹均值，唯独最强模型 `GPT-5.5` 仅运行了 **ReAct**（3 条轨迹，未解释原因）。由 Table 6 可知，Reflection 的平均存活天数比 ReAct 低 `17.1` 天（`67.9` vs. `85.0` 天；如 `DeepSeek-V4-Pro` 单看 ReAct 存活 `147.0` 天，混入另两个脚手架后降至 `139.0` 天）。在 Table 2 与 Figure 2 中将 `GPT-5.5` 的单脚手架成绩与其余模型的三脚手架均值并列比较并不公平。
  2. **仅 3 个种子且缺失主流模型家族与复现实验元数据**：主实验仅用 seeds `41–43`，标准差极大（如 `DeepSeek-V4-Pro` 净资产 `2,613 ± 6,657`），且 Table 10、11、12 多处遗漏标准差；Table 3 的 `All rollouts` 自举置信区间将同一模型/种子的非独立轨迹当作独立样本处理，且只算了与 `Survival` 的相关性而未算与 `Net worth` 的相关性（导致影响长期利润的 `Supplier` 相关系数仅为 `+0.08 / -0.26`）。模型覆盖上缺失了国际评测必备的 **Claude** 与 **Gemini** 系列，且未披露任何模型的精确 API 版本日期、温度（temperature）、推理模式（thinking budget）及单次运行美元成本。
  3. **“欠订 vs. 过订”叙事张力未消解，且干预实验仅测单一模型、留下 `44.4%` 缺口未拆解**：Section 5.1 强调 LLM 错误主要是**订货不足**（`40.5%` under-ordering vs. `5.8%` over-ordering），但 Section 5.3 显示 26/51 的破产轨迹死于库存占压现金导致的流动性枯竭，且 Section 5.4 对 `DeepSeek-V4-Pro` 实施数量校准的主要效果之一是将**过期率从 `6.2%` 降至 `1.6%`**（减少过量/错配订货）！此外，Table 12 显示当 `DeepSeek-V4-Pro` 同时获得数量与供应商两项校准后，其 $S_3^{\text{qty}}$（`91.2%`）与 $S_3^{\text{sup}}$（`50.1%`）已追平甚至略超 `OR-Composite`（`92.4%` 与 `49.6%`），但净资产仍相差 **`43,235`（`52,418` vs. `95,653`，即 `44.4%` 的缺口尚未解释）**——因为货架选品（`set_shelf_skus`，96 选 40）、下单触发时机与定价均未被纳入干预拆解（$S_3$ 也完全漏掉了选品质量维度），且未在 `GPT-5.5` 或弱模型上验证干预泛化性。
- **可执行修改建议**：
  1. 补齐 `GPT-5.5` 在 Reflection 与 Plan-and-Act 上的实验（或在主表统一按 ReAct 对齐比较），至少补充 1–2 个 Claude / Gemini 前沿模型，将核心配置扩充至 5–10 个种子，并在附录列出完整模型版本号、解码参数、思考 token 设置与 API 成本。
  2. 在 `GPT-5.5 (ReAct)` 和一个早期破产模型（如 `MiniMax-M2.5` 或 `Qwen3.5-397B-A17B`）上补充 $2\times 2$ 干预实验；同时进一步消融剩余 `44.4%` 净资产缺口来自**货架选品（assortment）**、**补货触发时机（order timing / $S_4$）**还是**定价（pricing）**，并在 Table 12 中补齐 `± SD`、$S_3^{\text{price}}$ 与 $S_4$。
  3. 在 Table 3 中增加过程指标与 180 天归一化净资产的相关性列，并采用按模型/种子聚类的统计检验。

##### M4. `[CONTENT]` Related Work 遗漏多项同领域重要基准，对近邻工作的归因定位与 Table 1 标注不够准确
- **位置**：[main.pdf](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.pdf) pp. 1–3, Section `1–2` & Table `1`, lines `052–075`, `137–177`（[main.txt](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.txt#L313-L591)）。
- **问题与根因**：
  1. **遗漏 ACL 及供应链/定价近邻文献**：未讨论 ACL 社区直接相关的供应链长程工具编排基准 **SupChain-Bench**（*SupChain-Bench: Benchmarking Large Language Models for Real-World Supply Chain Management*, Guan et al., 2026, ACL Findings / `arXiv:2602.07342`, https://arxiv.org/abs/2602.07342, `abstract_only`）、多智能体供应链库存控制代表作 **InvAgent**（*InvAgent: A Large Language Model based Multi-Agent System for Inventory Management in Supply Chains*, Quan & Liu, 2024, `arXiv:2407.11384`, https://arxiv.org/abs/2407.11384, `abstract_only`）、延迟反馈库存协同基准 **BeerGameBench**（*BeerGameBench: An API-Mediated Protocol for Studying Agent Coordination Under Delayed Feedback*, Liiv & Sildoja, 2026, OpenReview, `abstract_only`）、扩展至一年期供应商议价的 **Vending-Bench 2**（Andon Labs, 2025, https://andonlabs.com, `abstract_only`），以及 LLM 动态定价奠基工作（*Algorithmic Collusion by Large Language Models*, Fish et al., 2024/2025, ACM EC / `arXiv:2404.00806`, https://arxiv.org/abs/2404.00806, `abstract_only`）。
  2. **对已引用近邻工作的先驱贡献交代不足**：已引用的 **STOCKTAKE**（*STOCKTAKE: Measuring the Gap Between Perception and Action in LLM Agents with a Fair Oracle*, Deb & Krishnan, 2026, `arXiv:2607.13618`, https://arxiv.org/abs/2607.13618, `abstract_only`）已经通过同观测流的贝叶斯公平神谕（fair oracle）系统揭示了库存 Agent“感知准确但行动定量校准失败（perception-action / knowing-doing gap）”的核心现象。本文在引言与 Section 4.3 将“能收集证据却无法转化为校准决策”作为核心新发现呈现时，应明确致敬并区分 `STOCKTAKE`（外生需求单决策感知—行动拆解）与本文（内生需求多决策耦合及采购—评分滞后反馈）的边界。此外，`MerchantBench`（Shi et al., 2026, `arXiv:2607.28956`, `abstract_only`）与 `Business Arena`（Pan et al., 2026, `arXiv:2608.08621`, `abstract_only`）均包含**人类操作员基线（Human Baseline）**，Table 1 未列出 Human Baseline 维度。
  3. **Table 1 列名缺乏定义且实证/合成混标**：Table 1 中 `Sales`、`Cross`、`Source`、`Events`、`Stock.` 等缩写均未在表注中定义（如用 `Sales` 指代“基于真实交易数据校准需求”极易误解）；且将 `RetailBench` 的 `Cross`、`Review`、`Events` 全部标为满格 `✓`，掩盖了后两者纯属离线合成、评论文本未暴露、且 `Cross` 存在半数负交叉弹性伪影的事实。
- **可执行修改建议**：
  1. 在 Section 2 补齐 `SupChain-Bench`、`InvAgent`、`BeerGameBench`、`Vending-Bench 2` 与 `Fish et al. (2024)`，并在引言和 Section 4.3 明确与 `STOCKTAKE` 的知行鸿沟结论做对比对话。
  2. 在 Table 1 表注中逐列给出严格定义，区分“实证数据拟合（empirically calibrated）”与“合成机制（synthetic）”，并讨论缺少人类基线与 `MerchantBench` / `Business Arena` 的差异。

##### M5. `[CONTENT]` 数据再分发合规/伦理说明缺失，且 Limitations 过于单薄
- **位置**：[main.pdf](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.pdf) p. 9, Section `7`, lines `610–623`（[main.txt](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.txt#L1863-L1892)）。
- **问题与根因**：
  1. **数据源许可与再分发合规未说明**：lines `621–623` 声明 `"Our code, processed data, evaluation scripts, and reproduction instructions are publicly available"`（注：双盲审稿期未附匿名链接时宜写 `will be made publicly available`，或说明已随投稿附上匿名补充材料）。更重要的是，本文打包分发了基于 **Dominick’s Finer Foods**（Chicago Booth Kilts Center）、**Amazon Reviews 2023**（Hou et al., 2026）及 HuggingFace 财经新闻数据集 **`ashraq/financial-news-articles`** 派生的处理数据与合成文本，但全文没有任何 Ethics / Data License 段落核查这三项数据源的学术再分发条款与版权许可。
  2. **Limitations 避重就轻**：全文仅 10 行（4 句话），只提了单店无竞争、无人类基线和超市业态泛化性，完全未提及：（a）仅 3 个随机种子与非均衡模型评估；（b）除基础周需求外的供应商、退货、评分悬崖与新闻均为合成假设；（c）Eqs. 2–3 在低吸引力区间产生半数负交叉价格弹性；（d）评论文本未暴露且 50k token 截断限制了长上下文能力。
- **可执行修改建议**：
  1. 增加 **Ethics and Data Licensing** 小节，逐一说明 Dominick’s、Amazon Reviews 2023、`ashraq/financial-news-articles` 及 DeepSeek-V3.2 生成语料的使用协议与公开分发合规性。
  2. 充实 Section 7 Limitations，诚实覆盖上述统计规模、半合成环境边界与计量假设局限。

---

#### MINOR Issues（细节、写作、符号与视觉排版问题）

##### m1. `[VISUAL/LAYOUT]` 180 天长程基准缺少时间序列演化图，核心图 Figure 5 被置于附录而无效合成模板 Figure 4 占据半页，且表图间模型排序与基准绘制存在误导
- **位置**：[main.pdf](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.pdf) p. 7, Table `2` & Figure `2`；p. 12, Figure `3`；p. 13, Figure `4`；p. 14, Figure `5`；pp. 16–17, Tables `10–12`。
- **问题与根因**：
  1. **缺少长程动态轨迹图**：全文围绕“早期定量失误威胁存活、长期低质采购侵蚀评分与需求”展开，却没有任何一张 $t = 1 \dots 180$ 天的动态演化曲线图（如现金 $F_t$、净资产 $\text{NW}_t$、平均评分 $\bar{r}_{jt}$ 与存活率随时间的变化曲线），视觉说服力受限；同时 Section 5.1 核心依赖的 `Figure 5` 被放到了第 14 页附录，而从未向 Agent 开放的评论合成 Prompt（`Figure 4` 左栏）却占用了半页。
  2. **表图行序与名称不一致**：Table 2 中第 4、5 行依次为 `MiniMax-M2.5`、`Qwen3.5-397B-A17B`，而紧邻下方的 Figure 2 以及 Figure 5 中两者顺序却对调为 `Qwen3.5-397B`、`MiniMax-M2.5`（且截断了 `-A17B` 后缀），容易造成跨表图读数错位。
  3. **Figure 2 中规则策略的 `100.0%` 柱状图具有误导性**：`OR-Composite` 与 `Privileged Heuristic` 直接读取观测记录/隐状态而不调用 LLM 工具接口（Table 2 中 `Tokens` 为 `–`），在 Figure 2 中将其 $S_1$ 和 $S_2$ 画成实心 `100.0` 满分长条并非真实工具查询得分。
  4. **Tables 10–12 漏报标准差，Table 1 半圆符号纯文本提取丢失**：Table 12 全部指标及 Tables 10–11 的销售额/退货率等列均未报告跨种子 `± SD`；Table 1 中的橙色半圆图形在 PDF 视觉渲染正常，但在 `pdftotext` 提取时变为空白（[main.txt](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.txt#L337)），影响无障碍阅读。
- **可执行修改建议**：
  1. 新增一张 180 天时间序列对比图（展示 `OR-Composite`、`GPT-5.5`、`DeepSeek-V4-Pro` 干预前后的现金、评分与累计销售额轨迹），并将 `Figure 5` 移入或整合进正文；压缩 `Figure 4`。
  2. 统一 Table 2、Figure 2 与 Figure 5 的模型排列顺序与命名；在 Figure 2 中将两个规则策略的 $S_1, S_2$ 标为 `N/A (deterministic access)` 或斜线虚框；在 Tables 10–12 中补齐 `± SD`。

##### m2. `[WRITING]` 正文关键集合符号 $V_{ct}$ 未定义先使用、保质期下标不一致、货币单位缺失
- **位置**：[main.pdf](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.pdf) p. 4, lines `221–227`, `258`；p. 5, lines `315`, `326`；p. 12, Eq. `(14)`, line `914`；p. 14, lines `998–1000`。
- **问题与根因**：
  1. 符号 $V_{ct}$ 在 p. 4, line `221` 及 Eqs. `(2)–(3)` 中首次出现时**没有任何文字定义**，读者无法判断它是品类 $c$ 的全部目录商品、当日上架商品（p. 5, line `315` 另写了 $V_{ct}^{\text{shelf}}$），还是**当日上架且有正可售库存的商品**（直到 p. 14, lines `998–999` `"items participating in the realized demand draw"` 才侧面暗示断货上架品不参与实际需求抽样！这一关键机制在 Section 3.1 完全缺失）。
  2. 保质期在 p. 4, line `258` 与 Eq. `(8)` 记为按 SKU 索引的 $\ell_j$，而在 p. 12, Eq. `(14)` 中突变为按批次索引的 $\ell_b$ 且未声明 $\ell_b = \ell_{j(b)}$。
  3. 初始资金 `30,000`、日租金 `600`、净资产等全程未注明货币单位（如 USD / `$`，仅 Figure 1 图标出现 `$`）。
- **可执行修改建议**：
  - 在 p. 4, line `220` 明确定义 $V_{ct}$（例如：`"Let V_{ct} \subseteq V_{ct}^{\text{shelf}} denote the set of currently shelved SKUs in category c with positive sellable inventory on day t"`），统一 $\ell_{j(b)}$ 符号并在首次出现财务数值时说明货币单位。

##### m3. `[WRITING]` 摘要末尾介词搭配语法错误、附录标题大小写与单复数不规范等语言瑕疵
- **位置**：[main.pdf](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.pdf) p. 1, Abstract, lines `028–030`；p. 13, line `972`；p. 16, Appendix `F`, line `1119`。
- **问题与根因**：
  1. 摘要末句（lines `028–030`）：`"closes 55.6% of the net worth gap between DeepSeek-V4-Pro with OR-Composite."` 存在明显语法错误（`between X with Y` 介词搭配不当），且漏写了 `ReAct` 脚手架限定（Table 2 中 `DeepSeek-V4-Pro` 全脚手架均值为 `2,613`，只有 ReAct 下才是 `-1,737`，对应 `55.6%`）。
  2. Appendix F 标题（p. 16, line `1119`）：`"F Interventions experiment"` 名词复数作定语不自然，且与 Appendices A–E 的首字母大写（Title Case）体例不一致。
  3. Appendix B（p. 13, lines `971–973`）：`"sets retail prices to their historical profit-maximizing levels over the preceding 30 days"` 表意含糊（究竟是基于已知真参数 $\alpha_j, \tilde{\beta}_{jt}$ 在过去 30 天状态上的反事实最优价格，还是过去 30 天实际尝试过的离散历史价格中的最高利润点？）。
- **可执行修改建议（示范改写句）**：
  - Abstract lines `027–030` 建议改为：
    > *"Addressing both weaknesses with OR-Composite’s ordering and supplier-selection rules closes 55.6% of the net-worth gap between DeepSeek-V4-Pro (ReAct) and OR-Composite."*
  - Appendix F line `1119` 建议改为：
    > *"F Intervention Experiments"*

##### m4. `[WRITING]` 参考文献 BibTeX 专有名词大小写多处失范
- **位置**：[main.pdf](file:///Users/linghuazhang/.cache/retailbench-pdf-only-review/20261229-main-pdf/main.pdf) pp. 9–10, References, lines `633`, `639`, `642–643`, `668`, `675`, `738–739`, `750–751`, `763–764`。
- **问题与根因**：BibTeX 条目未用花括号保护专有名词缩写，导致编译后出现大量小写错误：`"Ai agents for inventory control: Human-llm-or complementarity"`（line `633`）、`"Ceo-bench"`（line `639`）、`"Stocktake... in llm agents"`（lines `642–643`）、`"E-commerce bench: Evaluating llm agents"`（line `668`）、`"Can llm agents be cfos? benchmarking..."`（line `675`）、`"Business arena: Benchmarking llm agents"`（lines `738–739`）、`"Merchantbench: Benchmarking llm agents"`（lines `750–751`）、`"Coffeebench: Benchmarking long-horizon llm agents"`（lines `763–764`）。
- **可执行修改建议**：在 `.bib` 文件中对 `{AI}`、`{LLM}`、`{OR}`、`{CEO-Bench}`、`{STOCKTAKE}`、`{CFOs}`、`{MerchantBench}`、`{CoffeeBench}` 等统一加花括号保护并重新编译。

---

### 5. 给作者的关键问题（Questions for Authors / Rebuttal）

以下 5 个问题的回答将直接决定我是否上调 Soundness 与 Overall 评分：

1. **关于期末净资产 $\text{NW}_{H_\tau}$ 的跨期公平性与破产刷分风险（对应 `C1`）**：如果将早于 180 天破产的轨迹统一扣除直至第 180 天的固定房租（或对破产时的易腐库存/在途订单做清算折价），Table 2 中各 LLM 的净资产排名（如 43.3 天破产却排第二的 `Grok-4.3` vs. 存活 139 天的 `DeepSeek-V4-Pro`）以及 Table 6 中 `Plan-and-Act` vs. `ReAct` 的对比会发生怎样的变化？
2. **关于评估器参考需求 $\hat{d}_{jt}(p)$（Eq. 17）与缺货率定义（对应 `C2`）**：评估代码中计算 Eq. `(17)` 时是否确实如公式所写排除了当日真实评分乘子 $\rho_{it}^{\text{rev}}$ 和新闻乘子 $\rho_{it}^{\text{news}}$？若将 $[1 + \rho_{it}^{\text{rev}} + \rho_{it}^{\text{news}}]_+$ 纳入参考需求重新计算 $S_3^{\text{qty}}$、$S_3^{\text{price}}$ 和 $S_4$，各模型得分及“40.5% 属于订货不足”的比例变为多少？此外，请给出 Table 2 `Stockout (%)` 的精确公式并解释为何 `GLM-5.1`（`29.8%`）显著低于 `Privileged Heuristic`（`68.9%`）。
3. **关于 `50,000 input tokens` 强制截断与 `execute_code` 计分对“证据—决策鸿沟”的影响（对应 `M2`）**：在现有 57 条轨迹中，各模型单日触发 50k token 历史裁剪和 50 轮上限强制日结的比例分别是多少？当模型执行 `place_order` 时，其当天早些时候查询过的必需证据有多少比例仍保留在**未裁剪的当前 Prompt** 中？`execute_code` 沙箱内部调用只读 helper 是否计入了 $S_1$ 和 $S_2$？
4. **关于嵌套 Logit 交叉价格弹性符号反转与合成评分悬崖敏感性（对应 `C3`）**：为何 Eq. `(3)` 未采用与 McFadden 嵌套 Logit 一致的三次方条件份额 $A_{jt}^3 / \sum A_{it}^3$？若改用自洽的三次方份额（消除竞品变互补品的现象）或将合成评分映射 $g_c(r)$ 的陡峭度降低 50%，核心结论是否依然成立？
5. **关于自然语言模态的作用与干预实验泛化性（对应 `M1, M3`）**：为何合成了 93,727 条评论却不向 Agent 暴露？LLM Agent 实际阅读并利用每日 20 篇市场新闻了吗？此外，在 `DeepSeek-V4-Pro` 双重校准后仍剩余的 `44.4%` 净资产差距（`52,418` vs. `95,653`）主要来自选品（`set_shelf_skus`）、下单时机还是定价？同样的干预在 `GPT-5.5` 上效果如何？

---

### 6. 迈向 ACL Main（Overall ≥ 4.0）的最优先 3–5 项改动（Top Action Items）

按投入产出比（ROI）由高到低排序：

1. **【最高优先级】修复主财务指标与过程参考需求，重算现有轨迹指标（无需重跑 LLM API，极高 ROI，解决 `C1, C2`）**
   - 引入 180 天跨度对齐的净资产/累计经营现金利润指标（消除早期破产少交房租且按原价计入库存的漏洞）；将当日真实评分与新闻乘子纳入 Eq. `(17)` 参考需求 $\hat{d}_{jt}(p)$ 重算 $S_3, S_4$；明确定义 `Stockout (%)` 并补充真实需求满足率（Fill Rate）。
2. **【高优先级】排查并量化 50k token 截断与沙箱查询日志，夯实“知行鸿沟”因果链（无需或仅需少量重跑，解决 `M2`）**
   - 从现有运行日志中统计各模型触发 50k token 裁剪、50 轮耗尽的频率，报告下单时刻的“上下文内有效 $S_2$（In-Context $S_2$）”，修正 $S_1$ 对全店查询/`execute_code` 的统计口径，并对高上下文前沿模型放宽 50k token 限制做对照验证。
3. **【高优先级】激活并量化 NLP 语言接地价值（大幅提升 ACL 契合度，解决 `M1`）**
   - 要么开放 `view_product_reviews` 工具让 Agent 从非结构化评论中推断质量风险（兑现 93,727 条合成评论的设计初衷），要么至少对现有的 23,281 篇市场新闻语料做完整的工具调用率、新闻冲击期决策响应度及消融分析，并清理未使用的评论合成赘述。
4. **【中高优先级】修正/检验嵌套 Logit 份额规范与评分悬崖敏感性，并补齐 TCO 参考策略（仅需跑低成本仿真器消融，解决 `C3`）**
   - 对比自洽嵌套 Logit 份额 $A_{jt}^3/\sum A_{it}^3$ 与当前线性份额的行为差异，补充评分弹性参数 $X_c$ 的敏感性曲线及兼顾报价与退货率的 TCO 参考基线，清晰划定实证拟合与合成机制的边界。
5. **【中优先级】补齐实验矩阵与剩余 `44.4%` 差距归因（需适量 API 预算，解决 `M3, M4, M5`）**
   - 补齐 `GPT-5.5` 的其余两个脚手架、补充 Claude / Gemini 代表模型并将核心实验扩至 $\ge 5$ 个种子；将在线干预推广至 `GPT-5.5` 与一个弱模型，并把货架选品（`set_shelf_skus`）和补货时机纳入干预拆解；补全 `SupChain-Bench` 等相关工作、数据许可合规说明及 180 天动态轨迹图。

**预期提分空间评估**：
- 若仅完成文字澄清与小修而未解决 `C1–C2` 的指标失真，分数将维持在 **2.5**；
- 若扎实完成第 **1、2、4** 项（彻底修复财务与过程指标偏差、厘清上下文截断影响并校准经济模型假设），Soundness 可升至 `3.5`，Overall 可稳步提升至 **3.5（Findings 强录用 / Borderline Main）**；
- 若在此基础上进一步完成第 **3、5** 项（兑现语言模态核心价值并补齐跨模型均衡实验与完整归因），本文将成为兼具计量严谨度与诊断深度的标杆性长程 Agent 基准，Overall 可提升至 **4.0–4.5（稳健的 ACL Main 录用水准）**。

---

## Codex 6.3 Astra (`gpt-6.3-astra`)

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
