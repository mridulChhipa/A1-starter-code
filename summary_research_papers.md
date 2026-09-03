# Research Papers — What They Say, What We Can Use

Summary of [`ResearchPapers/Paper1.md`](ResearchPapers/Paper1.md) and [`ResearchPapers/Paper2.md`](ResearchPapers/Paper2.md), and where the ideas can be borrowed for our Part A / Part B.

---

## Paper 1 — Alade, Amusat, Adedeji (2019)

*"Solving Nurse Scheduling Problem Using Constraint Programming (CP) Technique"*, Asian Journal of Research in Computer Science 3(2):1–8.

### What they claim
Frame the Nurse Scheduling Problem (NSP) as a Constraint Programming problem in Python, evaluate on 14 and 20 nurses over 29 days with 4 possible shifts (M / A / N / Off).

### The actual algorithm (from their pseudocode)
Not really CP. It's a **greedy shift-by-shift allocator with local swap repair**:

1. Discard nurses that cannot take the current shift type this week.
2. Sort the eligible nurses by *the date of their last such shift* — a fairness heuristic.
3. For each day of the week, walk the sorted list and try to assign the current shift. If the chosen nurse is unavailable, attempt in order:
   - swap with an already-assigned nurse,
   - swap with a later position in the same list,
   - swap with a previously discarded nurse,
   - replace with an already-assigned nurse,
   - otherwise output `"No shift can be allocated"`.
4. Move on to the next day.

No search tree. No backtracking. No arc consistency. No MRV / LCV. No forward checking.

### Their constraints (HC1–HC5)

| Their | Statement |
|---|---|
| HC1 | Each day has three 8-hour shifts (M / A / E). |
| HC2 | Each day, all nurses go to different shifts and one has the day off. |
| HC3 | Each nurse works 5–6 days a week. |
| HC4 | No shift is staffed by more than two different nurses in a week. |
| HC5 | If a nurse works shifts 2 or 3 (afternoon/evening) on a day, they must work the same shift on the previous or the following day. |

### Their objective
A weighted "fitness value" combining shift-balance and coverage; they report averages around **7.19 (14 nurses) and 7.20 (20 nurses)** across 4 runs, with runtimes ~40–44 s.

### Is it the same problem as our assignment?
**No.** The constraint set is completely different:

- No day-type distinction (`S` vs `G` doesn't exist).
- No surgical shift `B`.
- No preapproved leaves (`L`).
- No exact `(m, a, e)` daily cover (they enforce "one nurse per shift + one off" — HC2).
- HC5 (consecutive-A/E requirement) is nothing like our H2/H3/H6.
- The K-shift budget (H8) is absent; instead HC3 forces exactly 5–6 workdays.

Their soft goal (shift-balance) is *vaguely* similar in spirit to our Part B fairness cost, but they don't formalise it and their algorithm doesn't optimise it — they just observe that their greedy happens to be reasonably balanced.

### What we can actually take from Paper 1
- **Not much.** Their algorithm is weaker than what we already have (no search, no propagation, no proof of feasibility on infeasible instances).
- The one useful pattern they mention: *sort nurses by "date of last shift of this type"* — a poor-man's fairness heuristic. We already do the equivalent inside our `build_day` LCV rank via `streak[i]` and `used[i]`, so nothing to import.

**Recommendation: ignore this paper for algorithmic ideas.** Cite it only for context in the report if needed.

---

## Paper 2 — Ben Said & Mouhoub, IEEE SSCI 2022

*"A Constraint Satisfaction Problem (CSP) Approach for the Nurse Scheduling Problem"*, DOI [10.1109/SSCI51031.2022.10022250](https://doi.org/10.1109/SSCI51031.2022.10022250).

### What they claim
Model the NSP as a **Weighted CSP (WCSP)** with hard constraints + soft constraints (preference costs). Solve it with **Branch & Bound (B&B)** augmented by constraint propagation and value/variable ordering heuristics. Certify optimality (unlike metaheuristics).

### CSP modelling — a very different variable structure from ours
This is the key insight and the key difference.

- **Variables**: one variable per **nurse** — `X_1, …, X_n`.
- **Domain**: the set of *whole-week shift patterns* the nurse could work.
  For their setup (5 days × 4 shifts = 20-bit patterns) the raw domain is `2^20 ≈ 1e6`.
- **Constraints**:
  - `c_1` (each nurse has exactly one pattern) — implicit in the CSP model.
  - `c_2` (daily coverage `≥ h_k`) — a **global** constraint over all `n` variables.
  - `c_3` (≤ 2 shifts per day) — **unary** on each `X_i`.
  - `c_4` (no night→morning) — **unary**.
  - `c_5` (≤ `y_i` shifts/week) — **unary**.
  - `f_i` — **soft** cost `p_{ij}` = nurse `i`'s aversion to pattern `j`.
- **Objective**: maximise `Σ_i p_{i, j_i}` (sum of preference weights).

Contrast: our starter code models the problem cell-by-cell (`N × D` variables, domain `{M, A, E, B, R}`). Their model is per-nurse (`N` variables, domain of ~ tens of thousands of surviving patterns after propagation).

### Their solving stack

| Layer | What it does |
|---|---|
| **Node Consistency (NC)** — pre-processing | For each variable, drop every pattern in its domain that violates any unary constraint (`c_3`, `c_4`, `c_5`). Enforced once, before search. |
| **Generalized Arc Consistency (GAC)** — pre-processing + during search | For the *global* daily-coverage constraint `c_2`. A value `a` in `dom(X_i)` is GAC iff there exists a consistent combination in `dom(X_j)` for every `j ≠ i` that jointly satisfies `c_2`. All values without such support are removed. |
| **Branch & Bound (B&B)** | Depth-first search over variables. Maintains a **Lower Bound (LB)** = best full solution found so far, and an **Upper Bound (UB)** = optimistic estimate of the current sub-problem (current partial weight + max attainable weights for the remaining variables). Prune whenever `UB ≤ LB`. |
| **Variable ordering** | "Fail-first" — pick the variable most likely to dead-end next. (Standard MRV-style heuristic.) |
| **Value ordering** | Try high-weight patterns first. Because the optimum is likely near the top of the weighted list, B&B tightens LB fast and prunes the rest of each variable's domain aggressively. |

### Their results
For 5 nurses × 5 days × 4 shifts/day, sampling 100–1500 patterns from the `2^20` space:

- Pre-processing with NC + GAC alone cut the domain from `~1e6` patterns to `57,809` (a **94% reduction**).
- On a 1500-pattern domain, NC + GAC dropped it to 97 patterns and cut B&B runtime from ~21 s to ~0.15 s (a **99% speedup**).

### Is it the same problem as our assignment?

**Same problem class, different specifics.** Both are:

- NSP with **hard + soft** constraints.
- Modelled as a **CSP** (in their case a WCSP).
- Solved with **exact search + propagation + heuristics** (no metaheuristic guessing).

Different specifics:

|  | Paper 2 | Our assignment |
|---|---|---|
| Time granularity | 4 shifts/day for 5 days = 20 slots | Per-cell with `{M, A, E, B, R}` for `D` days |
| Variable model | Per-nurse, whole-week pattern as value | Per-cell (N×D vars) or per-day column (our current) |
| Hard constraints | c_3, c_4, c_5 (all *unary* on `X_i`) + c_2 (global) | H1–H9 (mix of unary, binary, per-day cardinality, capacity) |
| Nurse types | Homogeneous | Surgical vs general with the `B` shift |
| Soft objective | Maximise `Σ p_{ij}` (linear, per-nurse-pattern) | Minimise variance-of-counts (**convex quadratic**, per-nurse) |
| Domain size | `2^20` per nurse | `5^D` per nurse ≈ `10^21` at D=30, unusable |

The per-nurse-whole-pattern encoding **won't scale** to D=30 for us — you can't materialise 5^30 patterns per nurse and prune them. So we cannot directly copy their model. But **many of the techniques transfer**.

---

## What we can actually adopt

Here is what maps cleanly onto our current [`part_a.py`](part_a.py) / [`part_b.py`](part_b.py) and would improve them.

### Already present (from Paper 2's toolbox)

| Their idea | Where it already lives in our code |
|---|---|
| Node Consistency (unary propagation) | `static_dom` construction — H1 / H4 (B-only-on-S) / H9 forced into cell domains before any search. |
| GAC-style propagation | `ac3()` + `propagate()` on chain constraints H2/H3/H6, plus the H7-cardinality rule inside `propagate()`. |
| Variable ordering ("fail-first") | Day-level MRV inside `build_day` — role with least slack goes first; degree heuristic on ties. |
| Value ordering (LCV) | Nurse rank tuple in `build_day.rank()` — least alternatives first. |
| DFS with pruning | The chronological `search()` recursion. |
| Forward checking | `lookahead()` after each day commit + the two capacity lower bounds (`enough_capacity`, `enough_b_capacity`). |

### Not yet present — worth adding

1. **Branch & Bound with a real soft-cost lower bound (Part B).**
   Paper 2's UB/LB pruning is the reason they can certify optimality. In our Part B:
   - Every nurse's shift totals `T_i` and B-count `#B_i` are **invariants** under our current same-day 2-swap neighbourhood.
   - Given `T_i` and `#B_i`, the minimum achievable `cost_of(cM, cA, cE)` is a closed-form integer (constrained: `cM ≥ #B_i`, `cA ≥ #B_i`, `cM + cA + cE = T_i + #B_i` because a `B` contributes to both `cM` and `cA`).
   - Sum this over all nurses to get `LB_hill` — the hill climber can **stop the instant `best == LB_hill`** with a proven optimality certificate, not just when `best == 0`.
   - Even stronger, do the same LB at each node of Phase 1's day-by-day backtracking — if the residual instance's LB > current best-known cost, prune. This turns Part A's solver into a real B&B optimiser for Part B.

2. **Soft-cost-aware value ordering in Phase 1 (Part B).**
   Currently `build_day` picks nurses only from hard-constraint pressure. In Part B, once a valid roster exists, run Phase 1 again with a modified `rank()` that also prefers nurses whose `(cM, cA, cE)` counts get *more balanced* by taking this shift. Paper 2's principle: "value ordering that prioritizes solutions the objective likes → LB tightens fast → more pruning."

3. **A neighbourhood that changes `T_i` (Part B).**
   Same-day 2-swap preserves `T_i` and `#B_i` for every nurse. That's a hard ceiling on how much the hill climber can improve — even ILS kicks can't cross it. Better moves to add:
   - **"Rest ↔ work" chain**: pick nurse `i` and day `j` with `roster[i][j] == R`. Change it to a work shift `v` while giving some other nurse `i'` on that day a rest. To keep H4 exact, `i'` must have been working the shift that would otherwise be gained. Implemented as a 2-swap where one leg is `R` on both sides — exactly what our code *already excludes* by treating `R` as forbidden in `place_ok`. Loosening that (with H5 rechecked properly) gives a strictly larger neighbourhood.
   - **3-cycle**: rotate three shifts on the same day among three nurses. Sometimes reachable by pairs but not always in one step.
   - **Variable Neighborhood Search (VNS)**: cycle between 2-swap, R↔work-swap, 3-cycle. Tassopoulos et al. (cited by Paper 2, ref [14]) use two-phase VNS for NSP with strong results.

4. **Node Consistency on soft constraints (WCSP-style, Part B).**
   Paper 2 uses NC/GAC on hard constraints only. But **soft NC** in the WCSP literature is: shift a portion of a soft constraint's cost onto the domain so that at least one value in every domain has zero incremental cost; the rest is added to a global constant lower bound. For us, the per-nurse fair-cost decomposes cleanly along `(cM_i, cA_i, cE_i)`; a soft-NC step per nurse would tighten `LB_hill` further. Full soft-arc consistency is more machinery than we probably have time for, but plain soft-NC (per-nurse) is cheap.

5. **Aggressive value-ordering in Phase 1 to speed up Part A.**
   Paper 2 emphasises: "if the optimum is found early, the entire rest of the tree gets pruned." For **Part A**, the "optimum" is *any valid roster*, so this reduces to: value ordering that heads for a leaf as fast as possible. That's exactly what our `build_day` already does — but Paper 2 suggests we could go further by *learning* which nurse-role assignments most often lead to successful completions and biasing the rank towards them (they explore this via ML in ref [13], but that's out of scope).

### What NOT to adopt

- **Per-nurse-whole-pattern variable model.** Blows up for our `D = 30`, `|shifts| = 5`. Their `2^20` becomes `5^30` for us.
- **Paper 1's greedy sweep.** Strictly weaker than what we have; also solves a different constraint set.
- **Full WCSP + branch-and-price / column generation** (Paper 2 refs [12], [13]): too much implementation work, and no external solvers allowed by the assignment.

---

## Highest-leverage next steps (if we do anything)

Ranked by expected impact on Part B score:

1. **Compute `LB_hill` per instance** using `T_i` and `#B_i` from the current best roster; stop the hill climber the instant `best == LB_hill`. Cheap, one-time, gives real optimality certificates in most instances.
2. **Add an R↔work-swap neighbourhood** so `T_i` can shift by ±1. Combined with (1), the search space is dramatically larger and (1)'s LB becomes reachable more often.
3. **Rerun Phase 1 with a soft-cost-aware `rank()`** as a warm start alternative before hill climbing (Paper 2's "value ordering biased by objective"). Cheap; often lets Phase 2 start much closer to the optimum.
4. **VNS shell** cycling 2-swap → R↔work-swap → 3-cycle → ILS kick. Nice-to-have; only after (1)–(3) are in.

---

## One-line answers

- **Paper 1**: same problem *name*, different constraints, weaker algorithm than ours. Not useful.
- **Paper 2**: same problem *class*, related but different formulation. Their **B&B + LB pruning + value ordering by objective** is the template we should mine — apply it to Part B by computing `LB_hill = Σ_i min-per-nurse-cost(T_i, #B_i)` and stopping when the hill climber matches it. Their per-nurse variable model doesn't fit our scale, but the propagation ideas (NC, GAC, forward checking) are already in our code.
