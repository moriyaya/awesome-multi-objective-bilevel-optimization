<div align="center">

# Awesome Multi-Objective Bilevel Optimization

<!-- stats -->

[![Papers](https://img.shields.io/badge/Papers-47-10776D?style=flat-square&labelColor=18354D)](#papers) [![2026](https://img.shields.io/badge/2026-13-10776D?style=flat-square&labelColor=18354D)](#papers) [![Author code](https://img.shields.io/badge/Author%20code-13-10776D?style=flat-square&labelColor=18354D)](#resources)

<!-- /stats -->

Selected papers, code and benchmarks for problems where the leader, the follower or both face competing objectives.

**[中文导读](GUIDE.zh-CN.md)** &ensp; · &ensp; **[Latest work](#latest)** &ensp; · &ensp; **[Paper list](#papers)** &ensp; · &ensp; **[Code & benchmarks](#resources)** &ensp; · &ensp; **[CSV](papers.csv)**

<img src="assets/pareto-geometry.svg" width="100%" alt="Three different leader decisions each give the follower a set of efficient responses. Arrows connect selected responses in gold to their upper-level outcomes in blue.">

Each teal curve shows the follower’s efficient responses to one leader decision.<br>
Follow each gold point up to see how the leader evaluates that response. [中文图解](GUIDE.zh-CN.md#geometry)

</div>

<a id="latest"></a>

## Latest work

[18 Dec 2026](CHANGELOG.md) · Reviewed on Fridays · [How papers are selected](MAINTENANCE.md)

| Question | Read first | What to look for |
|:---|:---|:---|
| How can a leader choose among weakly efficient responses? | [Huang, Nie & Wang](#paper-moment-sos) · JOTA, 7 Dec | Polynomial structure allows a hierarchy of relaxations. Compare the assumptions with [ParetoM³](#paper-paretom3). |
| Can upper preferences influence which training response emerges? | [PAOS](#paper-paos) · arXiv, 29 Nov | Follow the preference signal from one Pareto subproblem into the next training step. |
| When do KKT conditions become sufficient for fractional objectives? | [Pandey et al.](#paper-fractional-kkt) · 2026 | Check the generalized convexity assumptions in Section 4, then compare the Wolfe dual with [Lara et al.](#paper-fractional-duality). |
| Which samples should train a classifier? | [MOODS](#paper-moods) · arXiv, 2025 | Trace how the two validation F1 scores determine whether to keep a proposed training set. |

<a id="papers"></a>

## Papers by question

[Gradients](#gradients) · [Response selection](#responses) · [Evolutionary search](#evolution) · [Theory](#theory) · [Benchmarks](#benchmarks) · [Applications](#applications) · [Preprints](#preprints)

**Which level has multiple objectives?** Read each column from the leader down to the follower. **M** means multiple objectives and **S** means a single objective.

<img src="assets/objective-settings.svg" width="100%" alt="MS has multiple objectives at the upper level only. SM has multiple objectives at the lower level only. MM has multiple objectives at both levels.">

The descending curves illustrate Pareto fronts. The U-shaped curves each show one minimum, though a single objective can have several minimizers.

| Setting | What is being optimized? | Reading path |
|:---|:---|:---|
| **MS** | Multiple upper objectives with a scalar training or response problem | [MOML](#paper-moml) → [FORUM](#paper-forum) → [WC-MHGD](#paper-wc-mhgd) |
| **SM** | One upper criterion over an efficient set of lower decisions | [Risk models](#paper-risk) → [Merit functions](#paper-merit) → [ParetoM³](#paper-paretom3) |
| **MM** | Trade-offs at both levels, with lower efficiency restricting upper choices | [BLEMO](#paper-blemo) → [BLMOL](#paper-blmol) → [PSP-BLEMO](#paper-psp-blemo) |

<details>
<summary>Scope, publication status and code labels</summary>

Each paper appears once. The year follows the conference or journal issue, with the online year used for articles awaiting an issue. Accepted work carries its own label. Standalone [preprints](#preprints) count toward the total. A linked arXiv version of a published paper does not add another entry.

**All** covers several formulations. **SM/MM** covers a vector follower with either kind of leader. SM includes optimizing a scalar preference over a fixed Pareto set, a special case without a separate leader parameter in the follower problem.

**Code** links to author implementations, sometimes only one component. **Community** links to an implementation whose author provenance is unconfirmed or independent. **Benchmark** indicates test data or reference fronts. A dash means no linked implementation was verified during this review. Publication status and resource availability are checked separately. Experiments have not been independently reproduced.

</details>

<!-- catalog -->

<a id="gradients"></a>

### Gradients and learning

| Year | Paper and approach | Resources |
|:---:|:---|:---|
| 2026 | <a id="paper-stochastic"></a>[Hessian-Inverse-Free Stochastic Gradient Method for Stochastic Multi-Objective Bilevel Optimization](https://doi.org/10.1007/s10915-026-03450-1)<br>`MS` **Journal of Scientific Computing** · Decouples stochastic updates and smooths gradient estimates to avoid inverting a Hessian. | — |
| 2026 | <a id="paper-wc-penalty"></a>[A Tale of Two Problems: Multi-Task Bilevel Learning Meets Equality Constrained Multi-Objective Optimization](https://proceedings.mlr.press/v306/zhang26er.html)<br>`MS` **ICML** · Recasts multi-task bilevel learning with a convex lower problem as equality-constrained vector optimization. | —<br>[arXiv](https://arxiv.org/abs/2605.09094) |
| 2026 | <a id="paper-wc-mhgd"></a>[Multi-Objective Bilevel Learning](https://doi.org/10.1609/aaai.v40i34.40097)<br>`MS` **AAAI** · WC-MHGD changes Chebyshev preferences to explore different upper trade-offs. | —<br>[arXiv](https://arxiv.org/abs/2511.07824) |
| 2024 | <a id="paper-forum"></a>[A First-Order Multi-Gradient Algorithm for Multi-Objective Bi-Level Optimization](https://doi.org/10.3233/faia240793)<br>`MS` **ECAI** · FORUM uses a lower value-function constraint to combine first-order directions. | [Code](https://github.com/Baijiong-Lin/FORUM)<br>[arXiv](https://arxiv.org/abs/2401.09257) |
| 2024 | <a id="paper-gmoba"></a>[Gradient-based algorithms for multi-objective bi-level optimization](https://doi.org/10.1007/s11425-023-2302-9)<br>`MS` **Science China Mathematics** · gMOBA updates the gradient approximation alongside the decision variables. | —<br>[arXiv](https://arxiv.org/abs/2406.05455) |
| 2023 | <a id="paper-morbit"></a>[Min-Max Multi-Objective Bilevel Optimization with Applications in Robust Machine Learning](https://openreview.net/pdf?id=PvDY71zKsvP)<br>`MS` **ICLR** · MORBiT targets the worst upper loss with a single-loop descent–ascent method. | [Code](https://github.com/minimario/MORBiT)<br>[arXiv](https://arxiv.org/abs/2203.01924) |
| 2021 | <a id="paper-moml"></a>[Multi-Objective Meta Learning](https://proceedings.neurips.cc/paper_files/paper/2021/hash/b23975176653284f1f7356ba5539cfcb-Abstract.html)<br>`MS` **NeurIPS** · MOML combines meta-gradients across competing validation objectives. | [Code](https://github.com/Baijiong-Lin/MOML)<br>[arXiv](https://arxiv.org/abs/2102.07121) |

<a id="responses"></a>

### Preferences and response selection

| Year | Paper and approach | Resources |
|:---:|:---|:---|
| 2026 | <a id="paper-moment-sos"></a>[Optimization Over the Weakly Pareto Set and Multi-task Learning](https://doi.org/10.1007/s10957-026-03167-z)<br>`SM` **JOTA** · Represents weakly efficient decisions with polynomial constraints and solves a hierarchy of relaxations. | —<br>[arXiv](https://arxiv.org/abs/2504.00257) |
| 2026 | <a id="paper-paretom3"></a>[ParetoM³: Learning on the Pareto Set under Preference Guidance via Min-Max-Min Optimization](https://neurips.cc/virtual/2026/poster/155972)<br>`SM` **NeurIPS · poster · accepted** · ParetoM³ optimizes a preference over a nonconvex weak Pareto set. The release covers MultiMNIST. | [Code](https://github.com/tpgoodboy/ParetoM3)<br>[arXiv](https://arxiv.org/abs/2611.18252) |
| 2025 | <a id="paper-pco"></a>[Preference Optimization on Pareto Sets: On a Theory of Multi-Objective Optimization](https://proceedings.neurips.cc/paper_files/paper/2025/hash/fe99bbb4d620e54c9f98b121cdef2d44-Abstract-Conference.html)<br>`SM` **NeurIPS** · Studies preference optimization over a Pareto set with direct or pairwise feedback. | [Code](https://github.com/geelon/preference-pareto) |
| 2025 | <a id="paper-merit"></a>[Efficient First-Order Optimization on the Pareto Set for Multi-Objective Learning under Preference Guidance](https://proceedings.mlr.press/v267/chen25bw.html)<br>`SM` **ICML** · Uses a merit function and a penalty to enforce weak Pareto efficiency. | —<br>[arXiv](https://arxiv.org/abs/2504.02854) |
| 2025 | <a id="paper-delta"></a>[A Study on Optimistic and Pessimistic Pareto-Fronts in Multiobjective Bilevel Optimization via δ-Perturbation](https://doi.org/10.1007/978-981-96-3506-1_8)<br>`MS` **EMO** · Perturbs a scalar lower problem with tied minima to approximate optimistic and pessimistic upper fronts. | — |
| 2024 | <a id="paper-risk"></a>[Bilevel optimization with a multi-objective lower-level problem: risk-neutral and risk-averse formulations](https://doi.org/10.1080/10556788.2024.2318707)<br>`SM` **Optimization Methods and Software** · Compares averaging over responses with guarding against unfavorable follower choices. | [Code](https://github.com/GdKent/BMOLL_OPT_RN_RA)<br>[arXiv](https://arxiv.org/abs/2302.05540) |
| 2021 | <a id="paper-moderate"></a>[New concepts and an algorithm for multiobjective bilevel programming: optimistic, pessimistic and moderate solutions](https://doi.org/10.1007/s12351-019-00534-9)<br>`SM/MM` **Operational Research** · Defines intermediate attitudes to follower choice and contrasts optimistic and pessimistic fronts. | — |
| 2015 | <a id="paper-pso"></a>[A PSO Approach to Semivectorial Bilevel Programming: Pessimistic, Optimistic and Deceiving Solutions](https://doi.org/10.1145/2739480.2754644)<br>`SM` **GECCO** · Uses particle swarms to compare favorable, adverse and deceiving follower responses. | — |

<a id="evolution"></a>

### Evolutionary search and surrogates

| Year | Paper and approach | Resources |
|:---:|:---|:---|
| 2026 | <a id="paper-ppsl"></a>[Accelerating Bilevel Evolutionary Multi-objective Optimization via Offline Parametric Pareto Set Learning](https://doi.org/10.1007/978-3-032-36223-0_3)<br>`MM` **PPSN** · Learns a parametric Pareto set offline, then refines predicted responses with the host solver. | — |
| 2026 | <a id="paper-psp-blemo"></a>[Pareto Set Prediction Assisted Bilevel Bi-objective Optimization](https://doi.org/10.1145/3807504)<br>`MM` **ACM TELO · online** · PSP-BLEMO adds an auxiliary variable to predict multiple follower responses for one leader. | —<br>[arXiv](https://arxiv.org/abs/2409.03328) |
| 2026 | <a id="paper-blemo-mls"></a>[Bilevel Evolutionary Multiobjective Algorithm With Multiple Lower-Level Search Modes](https://doi.org/10.1109/tevc.2025.3544821)<br>`MM` **IEEE TEVC** · BLEMO-MLS switches among three modes that prioritize lower feasibility or upper progress. | [Community](https://github.com/wlx334228-commits/BLEMO_MLS) |
| 2025 | <a id="paper-selective"></a>[Selective Evaluations for Expediting Multi-objective Bilevel Optimization](https://doi.org/10.1007/978-981-96-3506-1_3)<br>`MM` **EMO** · Selects lower solutions by direction to reduce the number of upper evaluations. | — |
| 2024 | <a id="paper-tkdea"></a>[A Knee Point Driven Evolutionary Algorithm for Multiobjective Bilevel Optimization](https://doi.org/10.1109/tcyb.2024.3377272)<br>`MM` **IEEE TCYB** · TKDEA targets a knee of the lower front. The authors provide MBOP12–15 reference fronts. | [Benchmark](https://github.com/JiaxinChen-Archive/TKDEA) |
| 2024 | <a id="paper-blmfo"></a>[A Multiform Evolutionary Search Paradigm for Bilevel Multiobjective Optimization](https://doi.org/10.1109/tevc.2023.3332676)<br>`MM` **IEEE TEVC** · Uses related problem formulations to transfer information during evolutionary search. | — |
| 2024 | <a id="paper-cg-blemo"></a>[Conditional Generative Adversarial Network-Based Bilevel Evolutionary Multiobjective Optimization Algorithm](https://doi.org/10.1109/tevc.2023.3296536)<br>`MM` **IEEE TEVC** · Uses a conditional generator to propose lower solutions for new upper decisions. | [Community](https://github.com/VVVVzhhh/cG-BLEMO) |
| 2022 | <a id="paper-dpl"></a>[A multi-objective bilevel optimisation evolutionary algorithm with dual populations lower-level search](https://doi.org/10.1080/09540091.2022.2077312)<br>`MM` **Connection Science** · Two lower populations account for how follower trade-offs affect the leader. | — |
| 2020 | <a id="paper-surrogates"></a>[Evolutionary algorithm using surrogate models for solving bilevel multiobjective programming problems](https://doi.org/10.1371/journal.pone.0243926)<br>`MM` **PLOS ONE** · Approximates weighted follower optima with surrogates inside a decomposition algorithm. | — |
| 2010 | <a id="paper-hybrid"></a>[An Efficient and Accurate Solution Methodology for Bilevel Multi-Objective Programming Problems Using a Hybrid Evolutionary-Local-Search Algorithm](https://doi.org/10.1162/evco_a_00015)<br>`MM` **Evolutionary Computation** · Combines evolutionary and local search. The community link provides DS test functions. | [Community](https://github.com/jmejia8/BilevelHeuristics.jl/blob/main/src/TestProblems/DS/DS.jl) |
| 2009 | <a id="paper-blemo"></a>[Solving Bilevel Multi-Objective Optimization Problems Using Evolutionary Algorithms](https://doi.org/10.1007/978-3-642-01020-0_13)<br>`MM` **EMO** · BLEMO nests lower population searches within an upper evolutionary algorithm. | [Community](https://github.com/jmejia8/BilevelHeuristics.jl) |

<a id="theory"></a>

### Theory and exact methods

| Year | Paper and approach | Resources |
|:---:|:---|:---|
| 2026 | <a id="paper-fractional-kkt"></a>[Nonsmooth KKT-type optimality and duality for multiobjective fractional bilevel optimization via tangential subdifferentials](https://doi.org/10.1016/j.rinam.2026.100774)<br>`MS` **Results in Applied Mathematics** · Uses tangential subdifferentials to derive KKT conditions and Wolfe duality for an optimistic leader with fractional objectives. | — |
| 2026 | <a id="paper-fractional-duality"></a>[Optimality conditions and duality for multiobjective fractional bilevel optimization problems](https://doi.org/10.1007/s40314-026-03644-1)<br>`MS` **Computational and Applied Mathematics** · Uses directional convexificators to derive optimality conditions and a Mond–Weir dual for upper-level ratios. | —<br>[arXiv](https://arxiv.org/abs/2511.18176) |
| 2026 | <a id="paper-charnes-cooper"></a>[Charnes-Cooper scalarization to non-smooth semivectorial bilevel optimization problems](https://doi.org/10.23952/jnva.10.2026.5.07)<br>`SM` **J. Nonlinear and Variational Analysis** · Derives necessary conditions for locally Lipschitz data using Charnes–Cooper scalarization. | — |
| 2024 | <a id="paper-notes"></a>[Notes on the value function approach to multiobjective bilevel optimization](https://doi.org/10.1080/02331934.2024.2323107)<br>`MM` **Optimization** · Examines closedness and existence when the follower uses efficiency or weak efficiency. | —<br>[arXiv](https://arxiv.org/abs/2303.15824) |
| 2023 | <a id="paper-frontier"></a>[Extension of the value function reformulation to multiobjective bilevel optimization](https://doi.org/10.1007/s11590-022-01948-9)<br>`MM` **Optimization Letters** · Uses a frontier mapping to generalize the scalar lower value function. | —<br>[arXiv](https://arxiv.org/abs/2111.07522) |
| 2023 | <a id="paper-survey"></a>[Multiobjective Bilevel Optimization: A Survey of the State-of-the-Art](https://doi.org/10.1109/tsmc.2023.3271125)<br>`All` **IEEE TSMC Systems** · Surveys mathematical programming, metaheuristics and applications across problem classes. | — |
| 2022 | <a id="paper-exact"></a>[A new exact method for linear bilevel problems with multiple objective functions at the lower level](https://doi.org/10.1016/j.ejor.2022.02.047)<br>`SM` **EJOR** · Searches efficient extreme points to solve an optimistic linear model exactly. | — |
| 2020 | <a id="paper-methods"></a>[Methods for Multiobjective Bilevel Optimization](https://doi.org/10.1007/978-3-030-52119-6_15)<br>`All` **Springer · Bilevel Optimization** · Introduces scalarization and optimality conditions for vector objectives at either level. | — |
| 2012 | <a id="paper-milp"></a>[Computing the Pareto frontier of a bi-objective bi-level linear problem using a multiobjective mixed-integer programming algorithm](https://doi.org/10.1080/02331934.2010.511674)<br>`MS` **Optimization** · Computes a bi-objective leader frontier using a mixed-integer formulation. | — |
| 2010 | <a id="paper-eichfelder"></a>[Multiobjective bilevel optimization](https://doi.org/10.1007/s10107-008-0259-0)<br>`MM` **Mathematical Programming** · Uses adaptive scalarization to trace feasible decision pairs and approximate the optimistic front with two objectives per level. | [Code](https://github.com/GEichfelder/MOBO) |

<a id="benchmarks"></a>

### Benchmarks and evaluation

| Year | Paper and approach | Resources |
|:---:|:---|:---|
| 2025 | <a id="paper-detector"></a>[An Efficient Data-Driven Framework for Detecting Infeasible Solutions in Multiobjective Evolutionary Bilevel Optimization](https://doi.org/10.1109/tevc.2024.3469156)<br>`MM` **IEEE TEVC** · Detects infeasible candidate pairs. The repository implements the archive labeling step. | [Code](https://github.com/jmejia8/mobo-infeasibility-detector) |
| 2023 | <a id="paper-transfer"></a>[An Evaluation of Simple Solution Transfer Strategies for Bilevel Multiobjective Optimization](https://doi.org/10.1109/cec53210.2023.10254108)<br>`MM` **IEEE CEC** · Compares full and selective population transfer from neighboring upper decisions. | [Code](https://mdolab.net/research_resources.html) |
| 2021 | <a id="paper-followers"></a>[Generating multi-objective bilevel optimization problems with multiple non-cooperative followers](https://doi.org/10.1145/3449726.3459495)<br>`MM` **GECCO Companion** · Generates problems with a tunable number of non-cooperative followers and varying interactions. | — |
| 2009 | <a id="paper-ds"></a>[Constructing test problems for bilevel evolutionary multi-objective optimization](https://doi.org/10.1109/cec.2009.4983076)<br>`MM` **IEEE CEC** · Constructs test cases for assessing evolutionary search at both levels. | — |

<a id="applications"></a>

### Applications

| Year | Paper and approach | Resources |
|:---:|:---|:---|
| 2025 | <a id="paper-mbl-cpdp"></a>[MBL-CPDP: A Multi-Objective Bilevel Method for Cross-Project Defect Prediction](https://doi.org/10.1109/tse.2025.3577808)<br>`MS` **IEEE TSE** · Searches software defect prediction pipelines while tuning their hyperparameters below. | [Code](https://github.com/COLA-Laboratory/MBL-CPDP)<br>[arXiv](https://arxiv.org/abs/2411.06491) |
| 2025 | <a id="paper-modnas"></a>[Multi-objective Differentiable Neural Architecture Search](https://proceedings.iclr.cc/paper_files/paper/2025/file/43d7bc009cf5171e7af77a91ee4bb890-Paper-Conference.pdf)<br>`MS` **ICLR** · Conditions architecture search on device features and preferences over accuracy and hardware costs. | [Code](https://github.com/automl/MODNAS)<br>[arXiv](https://arxiv.org/abs/2402.18213) |
| 2024 | <a id="paper-blmol"></a>[Bi-Level Multiobjective Evolutionary Learning: A Case Study on Multitask Graph Neural Topology Search](https://doi.org/10.1109/tevc.2023.3255263)<br>`MM` **IEEE TEVC** · Searches graph topologies jointly with the preferences used to train multi-task weights. | [Code](https://github.com/xiaofangxd/BLMOL)<br>[arXiv](https://arxiv.org/abs/2302.02565) |
| 2024 | <a id="paper-codesign"></a>[Evolutionary Semi-Vectorial Bilevel Optimization in the mechanical and control design of systems](https://doi.org/10.1016/j.engappai.2024.108640)<br>`SM` **Engineering Applications of AI** · Couples mechanical design and control through a multiobjective follower. | — |

<a id="preprints"></a>

### Preprints

| Year | Paper and approach | Resources |
|:---:|:---|:---|
| 2026 | <a id="paper-paos"></a>[Closing the Pareto-Response Loop: Preference-Aware Optimistic Selection for Multi-Objective Bilevel Learning](https://arxiv.org/abs/2611.39769)<br>`MS` **arXiv** · PAOS feeds preference signals from successive upper problems back into the next training response. | — |
| 2026 | <a id="paper-momeha"></a>[Efficient Hessian-Free Methods for Multi-Objective Bilevel Optimization with a Nonconvex Lower-Level Objective](https://arxiv.org/abs/2608.12704)<br>`MS` **arXiv** · MOMEHA uses a Moreau envelope to target lower stationarity under nonconvexity. | — |
| 2025 | <a id="paper-moods"></a>[Sampling Imbalanced Data with Multi-objective Bilevel Optimization](https://arxiv.org/abs/2506.11315)<br>`MS` **arXiv** · MOODS selects training samples using minority-class F1 and macro F1 on validation data after fitting a classifier. | [Code](https://github.com/kkmedlin/MOODS) |

<!-- /catalog -->

<a id="resources"></a>

## Code and benchmarks

| Start with | Resource | First check |
|:---|:---|:---|
| Nested evolutionary search | [BilevelHeuristics.jl](https://github.com/jmejia8/BilevelHeuristics.jl) · [DS problems](https://github.com/jmejia8/BilevelHeuristics.jl/blob/main/src/TestProblems/DS/DS.jl) | Keep lower and upper evaluation budgets separate. |
| Reference fronts | [TKDEA](https://github.com/JiaxinChen-Archive/TKDEA) · MBOP12–15 | Check the objective order and normalization before computing IGD. |
| Validity of archived pairs | [Infeasibility detector](https://github.com/jmejia8/mobo-infeasibility-detector) | Inspect the labeling rule and tolerance before comparing hypervolume. |
| Follower choice | [Optimistic, risk-neutral and risk-averse examples](https://github.com/GdKent/BMOLL_OPT_RN_RA) | Change the selection rule while holding the problem fixed. |
| Gradient methods | [MOML](https://github.com/Baijiong-Lin/MOML) · [FORUM](https://github.com/Baijiong-Lin/FORUM) | Compare gradient construction and the cost of approximating a lower response. |

For a broader publication index, see [Awesome Bilevel Multiobjective Optimization](https://github.com/moriyaya/awesome-bilevel-multiobjective-optimization).

[Suggest a paper](CONTRIBUTING.md) · [Update log](CHANGELOG.md) · [Selection and verification](MAINTENANCE.md)
