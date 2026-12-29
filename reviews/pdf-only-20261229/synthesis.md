# RetailBench (`build/main.pdf`) 三模型 PDF-Only 盲审综合报告

- **审稿对象**：`build/main.pdf`（17 页匿名 ACL 投稿，2026-12-29 16:06 编译）
- **盲审隔离**：仅提供 `main.pdf` 与 `pdftotext` 提取的 `main.txt`，未接触 `.tex` 源码、笔记或本地数据；三位审稿人越界审计均为 **0 violations**。
- **完整原始审稿记录**：见 `reviews_collated.md` 及各审稿人目录（`fable/`、`carbon/`、`astra/`），均已保留 `conversation_id`，支持后续续聊或交叉复审。

## 1. ARR 量表打分总览（1–5 分，步长 0.5）

| 审稿人 | 实际模型 | Soundness | Excitement | Presentation | Reproducibility | **Overall** | Confidence | 定位判断 |
|---|---|---:|---:|---:|---:|---:|---:|---|
| **Claude Fable 5.2** | `claude-fable-5-2` | 2.5 | 3.0 | 3.5 | 3.0 | **3.0** | 4.0 | Findings（介于 2.5–3.0） |
| **Gemini 4 Carbon** | `gemini-4-carbon-high` | 2.5 | 3.5 | 3.5 | 3.0 | **2.5** | 4.5 | Borderline Findings |
| **Codex 6.3 Astra** | `gpt-6.3-astra` | 2.5 | 3.5 | 3.5 | 2.5 | **2.5** | 4.0 | Borderline Findings / Weak Reject |
| **三方均值** | — | **2.50** | **3.33** | **3.50** | **2.83** | **2.67** | **4.17** | **Borderline Findings（距 ACL Main 4.0 差 1.0–1.5 分）** |

> 主持人核验注：三位审稿人未互相看到意见，却在 **Soundness = 2.5**、**Presentation = 3.5** 以及绝大多数核心硬伤上高度独立收敛，且所有关键页码、公式与数值均已回 `main.pdf` 核实属实。

---

## 2. 三方高度共识的核心硬伤（按致命度排序）

1. **【三方共识 · 致命】核心发现“低价供应商短视陷阱”完全由未校准的人工评分悬崖函数 $g_c(r)$ 驱动**（Fable C1 / Carbon C3 / Astra C3）
   - **原文核验**：Table 10 显示关闭 `Rating -> demand` 后，最低价采购净资产（`107,051`）甚至略高于 `OR-Composite`（`106,759`），`87.7%` 损失完全来自 Appendix A.4（p.12 L884–889）手工设计的 $g_c(r)$（$X_c \in [0.30, 1.25], r_c^\star \in [3.7, 4.1]$）。缺乏评分反馈强度敏感性扫描（如 $0, 0.25\times, 0.5\times, 1\times$）及报价—质量耦合的生成公式说明。
2. **【三方共识 · 致命】评估参考需求 $\hat{d}_{jt}(p)$（Eq. 17）遗漏评分与新闻乘子，且四阶段指标存在构念错位与隐藏状态不可达上限**（Fable C2 / Carbon C2 / Astra C2, M2, M3）
   - **原文核验**：p.14 Eq. (17) 中 $a_{it}(p)=\exp(\alpha_i + \tilde{\beta}_{it} p)$ 未包含 $\rho_{it}^{\text{rev}}$ 和 $\rho_{it}^{\text{news}}$。当评分下跌导致真实销量萎缩近半时，按真实需求理性少订反而被 $S_3^{\text{qty}}$ / $S_4$ 误判为“under-ordering”，使两个“独立弱点”机械耦合。
   - **连带问题**：$S_3^{\text{sup}}$ 以隐藏当期 $\theta$ 打分，同信息边界的 `OR-Composite` 上限仅 `49.6%`；`Stockout (%)` 缺少数学定义且要求 $I_{jt}^{\text{sell}}>0$，导致 56 天破产、仅卖 `5.3k` 的 `GLM-5.1` 缺货率仅 `29.8%`，远低于最强基准 `Privileged Heuristic`（`68.9%`）。
3. **【三方共识 · 致命】可变破产时刻的期末净资产 $\text{NW}_{H_\tau}$（Eq. 14）存在跨期不可比与“首日买货破产刷分”漏洞**（Carbon C1 / Fable C3 / Astra M8）
   - **原文核验**：p.12 Eq. (14) 将在途订单按 100% 采购成本计入净资产，且提前破产后不再扣减剩余 $(180-H_\tau)$ 天房租。Carbon 给出反例：首日花光 `30,000` 买 7 天交货期商品并空转，第 5 天破产时 $\text{NW}_5 = +27,000$，直接击败存活 180 天的 `GPT-5.5`（`21,881`）。该扭曲已出现在 Table 2（`Grok-4.3` 存活 43.3 天却净资产 `6,057` 排 LLM 第二，高于存活 139 天的 `DeepSeek-V4-Pro` `2,613`）及 Table 6。
4. **【三方共识 · 致命/重要】需求校准验证不足 & 嵌套 Logit 指数不匹配导致半数竞品呈“互补品”**（Astra C1 / Carbon C3 / Fable M2）
   - **原文核验**：Eq. (2) 三次方聚合配 Eq. (3) 一次方份额违背 McFadden 嵌套 Logit 一致性，Appendix A.3 自认约半数交叉价格敏感度为负（与 Intro L056 及 Fig. 6 提示词冲突）；Astra 指出单品 logit（Eq. 12）直接代入品类聚合（Eq. 3）会在绝对销量规模上失配（两相同 SKU 约为 $0.63a$），仅报 within-category share KS 无法验证绝对销量规模。
5. **【三方共识 · 重要】作为 ACL 投稿，语言模态被边缘化**（Fable M6 / Carbon M1 / Astra M9）
   - **原文核验**：p.12 Table 5 明确标注 `(individual review texts are not exposed)`，耗时合成并占半页 Fig. 4 的 93,727 条评论对环境和 Agent 均零作用；唯一可见的新闻文本未被 `OR-Composite` 读取、未进入 $S_1$–$S_4$，也没有新闻消融实验。且 Fig. 6 提示词写 `"recent reviews having stronger effects"`，与 60 天等权均值机制矛盾。
6. **【Fable + Carbon 共识 · 重要】50,000 input tokens 强制截断混淆“收集了证据却不会用”的核心归因**（Fable C4 / Carbon M2）
   - **原文核验**：Appendix E 规定输入超 50k tokens 即裁剪最早 2 轮，而 Table 2 多数模型日均耗 `450k–1,054k tokens/day`；$S_2$ 只查完整日志，不检查下单时刻证据是否仍在上下文中。此外 `execute_code` 内部查询是否计入 $S_1/S_2$ 未交代。
7. **【三方共识 · 重要】实验统计功效、对比公平性与干预泛化不足**（Fable C3, M1, M3, M4 / Carbon M3 / Astra M1, M4, M5, M6）
   - `GPT-5.5` 仅跑 ReAct（3 rollouts），其余 6 模型混均 3 scaffolds（9 rollouts），主表对比口径不一致；
   - 仅 3 个环境 seed（`41–43`），缺 Claude/Gemini，缺 API 版本号/温度/成本；
   - 干预仅测 `DeepSeek-V4-Pro (ReAct)`，Table 12 缺 `± SD`，且双校准后仍有 `44.4%` 差距（选品/时机/定价）未拆解；
   - `OR-Composite` 含设计者结构先验（60 天窗口、每品类 2 SKU、按退货风险字典序），且未说明能否完全通过 21 个工具接口获取全部统计量，不宜称 `"identical information access"`。

---

## 3. 各审稿人的独特高价值发现

- **Fable 5.2**：联网检索发现两条同名 arXiv 预印本（`2603.16453` 与已撤回的 `2606.15862`），谨慎未查作者信息但提醒按 ARR 政策向 AC 确认关系与命名冲突；指出 Fig. 6 提示词 `"reconstructed from the run logs"` 及 3 个月预仿真历史生成方式缺失。
- **Gemini 4 Carbon**：精确构造 Eq. (14) 第 5 天破产 `+27,000` 刷分反例；发现 Table 2 与 Figure 2 / Figure 5 中 `MiniMax-M2.5` 和 `Qwen3.5-397B-A17B` 行序对调且名称截断；指出全篇 180 天长程基准缺少任何时间序列演化曲线图。
- **Codex 6.3 Astra**：精确检测出 **p.7 Table 2 最右侧 `Tokens (k/d)` 列超出正文右边界约 26 pt（9 mm）**（已通过高分辨率 PDF 图像复核确认）；全文核查了 `AutoVend (2610.36980)`、`Market-Bench (ACL 2026 Main)`、`STOCKTAKE (2607.13618)`、`Vending-Bench (2502.15840)`（指出 Table 1 将 Vending-Bench 的 `Source` 标为 `✗` 不准确）及 `E-Commerce Bench (2608.30730)`。

---

## 4. 三方共同抓出的必改写作与排版细节

1. **摘要末句语法错误（p.1 L028–030）**：`between DeepSeek-V4-Pro with OR-Composite` → 应改为 `between DeepSeek-V4-Pro (ReAct) and OR-Composite`。
2. **Table 2 右边界溢出（p.7）**：`Tokens (k/d)` 列超出正文右边距 ~9 mm，需压缩列宽或拆分效率表。
3. **BibTeX 大小写失范（pp.9–10）**：`Ai agents`, `Human-llm-or`, `Ceo-bench`, `Stocktake`, `E-commerce bench`, `cfos`, `Merchantbench`, `Coffeebench` 需加花括号保护。
4. **符号与标题不一致**：$V_{ct}$ 未定义先使用（p.4 L221）；保质期 $\ell_j$ vs. $\ell_b$ 混用；Appendix F 标题 `"F Interventions experiment"` → `"F Intervention Experiments"`；Limitations 仅 10 行且缺 Dominick's / Amazon Reviews 2023 / `ashraq/financial-news-articles` 数据再分发许可与 Ethics Statement。
5. **数字核对结论**：Fable 与 Astra 独立复算了全部核心数字（22.9%、15.9%、55.6%、61.8%、87.7%、26,463 等），**核心算术基本一致，无造假或严重算错**（仅 Table 10/11 交互项因四舍五入差 1，加注即可）。

---

## 5. 冲刺 ACL Main（≥4.0）的最优改动路线图

1. **离线重算 + 零 API 成本修硬伤（最高 ROI）**：
   - 修复 Eq. (14) 跨期净资产（引入 180 天统一跨度/破产清算口径），重排 Table 2 / Table 6；
   - 将真实当日 $\rho^{\text{rev}}, \rho^{\text{news}}$ 纳入 Eq. (17) 重算 $S_3, S_4$，修正 `Stockout (%)` 定义并补 Fill Rate；
   - 从现有日志统计 50k token 裁剪率、50 轮耗尽率与“下单时仍在上下文内的有效 $S_2$”，澄清 `execute_code` 计分。
2. **低成本仿真器消融（只跑规则策略，无 LLM 费用）**：
   - 补评分反馈强度敏感性扫描（$0, 0.25\times, 0.5\times, 1\times$）及报价—质量耦合说明；
   - 补 Eq. (12)/(3) 绝对销量规模 held-out 验证与自洽三次方嵌套 Logit 对照；
   - 补纯低复杂度基线（no-op / base-stock / TCO 采购）。
3. **补强 ACL 语言定位与关键实验**：
   - 处理 93,727 条未暴露评论（删减误导篇幅或开放评论工具），补市场新闻读取率与新闻消融分析；
   - 主表统一 ReAct 口径，扩至 $\ge 5$ 个 seed 并补 Claude/Gemini；将干预实验扩至 `GPT-5.5` + 弱模型，并补齐 Table 12 `± SD` 与剩余 44.4% 缺口（选品/时机）拆解。
4. **写作、图表、文献与合规打磨**：
   - 修复 Table 2 溢出、摘要语法、BibTeX 大小写、$V_{ct}$ 定义、模型顺序一致性，新增 180 天动态轨迹图，补充 `SupChain-Bench`/`AutoVend`/`Market-Bench` 讨论及数据许可与 Ethics 声明。
