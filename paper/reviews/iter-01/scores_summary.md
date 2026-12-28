# Exemplar-Anchored Scores `iter-01`

Generated: 2026-12-28T16:06:37  |  Scale: ACL Rolling Review (ARR: ACL / EMNLP / NAACL)  |  Target overall ≥ 4  |  Final pass: primary

> 分数由审稿人在 paper-only 条件下对照审稿包 `anchors/` 中的已录用范文给出（`invalid_scope` 的审稿人不计分）；主持人须在 `decisions_and_plan.md` 的“评分核验”一节抽查锚点证据与分数一致性，不得改写审稿人分数，也不得为失败或缺失评分卡的审稿人代打分。

## Current Iteration

| Reviewer | Overall | If pending hold | soundness (ours/anchor, vs) | excitement (ours/anchor, vs) | presentation (ours/anchor, vs) | reproducibility (ours/anchor, vs) | Conf. | Verdict | Anchors | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| Claude Fable 5.2 | 2.5 | - | 2.5 / 3.5, below | 3.5 / 3.5, on_par | 3 / 4, below | 3 / 4, below | 4 | NEEDS_REVISION | crmarena-naacl2025=4, coffeebench-neurips2026=4 | `ok` |
| Codex 6.3 Astra | 2.5 | - | 2.5 / 3.5, below | 3.5 / 4, below | 3 / 3.5, below | 2.5 / 4, below | 4 | NEEDS_REVISION | marketbench=4, longds=4, enterprisebench=3 | `ok` |

- Mean overall: 2.5; min overall: 2.5
- All reviewers ≥ target: False
- Dimensions judged below anchor: {"fable": ["soundness", "presentation", "reproducibility"], "astra": ["soundness", "excitement", "presentation", "reproducibility"]}
- Missing scorecards: []
- Reviewers without a valid review (failed or invalid_scope; re-run with `--only`): []
- Scorecards with validation warnings (must be re-asked or explained before the gate counts): []
- Novelty risks (prior work judged to subsume ours; verify against full text): {}
- **Score gate passed: False**

## Validation Warnings

- (none)

## Comparison Papers

| Reviewer | Paper | Venue | Relation | Access | Our delta | Source |
|---|---|---|---|---|---|---|
| fable | STOCKTAKE: Measuring the Gap Between Perception and Action in LLM Agents with a… | arXiv 2026 (2026-07-15) | partial_overlap | full_text | 内生的价格-评分-需求回路;定价、采购、补货联合决策;基于工具调用审计的 S1/S2 而非 rationale 文本评分;180 天日粒度的现金与破产机制。 | https://arxiv.org/html/2607.13618v1 |
| fable | Vending-Bench: A Benchmark for Long-Term Coherence of Autonomous Agents | arXiv 2025 | partial_overlap | full_text | 扫描数据估计的自价斜率与客流;供应商质量-评分-需求回路;同信息 OR 参考策略;量化过程指标。对方需求含品类多样性乘子,本文称其商品需求相互独立不准确。 | https://arxiv.org/html/2502.15840v1 |
| fable | CoffeeBench: Benchmarking Long-Horizon LLM Agents in Heterogeneous Multi-Agent … | NeurIPS 2026 | distinct | full_text | 单店多 SKU 品类耦合需求、评分反馈、同信息 OR 策略与四项过程分;对方侧重多智能体谈判与 KPI 压力下的不当行为。 | https://arxiv.org/html/2606.16613v2 |
| fable | AIM-Bench: Evaluating Decision-making Biases of Agentic LLM as Inventory Manager | arXiv 2025 | partial_overlap | full_text | 定价与采购决策、易腐、现金约束、内生需求;订货判据是覆盖区间合规而非事后最优。 | https://arxiv.org/html/2508.11416 |
| fable | crmarena-naacl2025 (anchor outside library) | NAACL 2025 (Long Papers) | anchor | - | - | https://arxiv.org/html/2411.02305v2 |
| fable | coffeebench-neurips2026 (anchor outside library) | NeurIPS 2026 (poster) | anchor | - | - | https://arxiv.org/html/2606.16613v2 |
| astra | STOCKTAKE: Measuring the Gap Between Perception and Action in LLM Agents with a… | arXiv 2026-07-15 | partial_overlap | full_text | RetailBench 将显式信念评估转为工具访问审计，并加入多商品定价、商品级评价和内生需求反馈。其记录访问指标对认知状态的解释能力仍需验证。 | https://arxiv.org/pdf/2607.13618 |
| astra | AutoVend: Benchmarking LLM Agents on Long-Horizon Autonomous Vending Operations | arXiv 2026-10-27 | partial_overlap | full_text | RetailBench 增加商品级季节价格参数、动态供应商质量、客户评价反馈和记录访问至缺货反应的结构化审计。AutoVend 的重点是多地点资源配置和实体执行成本。 | https://arxiv.org/pdf/2610.36980 |
| astra | E-Commerce Bench: Evaluating LLM Agents on Long-Horizon Autonomous Business Ope… | arXiv 2026-08-31 | partial_overlap | full_text | RetailBench 使用交易拟合的商品季节性价格斜率和随机品类选择机制，以商品评分传递供应商质量影响，同时增加易腐库存及动作级规则审计。 | https://arxiv.org/pdf/2608.30730 |
| astra | AI Agents for Inventory Control: Human-LLM-OR Complementarity | arXiv 2026-02-13 | partial_overlap | full_text | RetailBench 将单商品外生需求库存决策拓展至多商品内生需求，联合评估供应商、价格、补货与现金流反馈。 | https://arxiv.org/pdf/2602.12631 |
| astra | marketbench (anchor outside library) | ACL 2026 Main Conference, Long Papers | anchor | - | - | https://aclanthology.org/2026.acl-long.1853.pdf |
| astra | longds (anchor outside library) | EMNLP 2026 Main Conference | anchor | - | - | https://arxiv.org/html/2605.30434v1 |
| astra | enterprisebench (anchor outside library) | Findings of EMNLP 2026 | anchor | - | - | https://aclanthology.org/2026.findings-emnlp.932.pdf |

## Trajectory

| Iter | Claude Fable 5.2 | Codex 6.3 Astra | Mean | Gate |
|---|---|---|---|---|
| iter-01 | 2.5 | 2.5 | 2.5 | False |
