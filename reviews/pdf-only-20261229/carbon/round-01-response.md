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
