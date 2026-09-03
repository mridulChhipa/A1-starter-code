# Part B — Solver Strategy Summary

> Analysis of the current implementation in `part_b.py`.
> Describes what the code *does*, in the same style as `summary_part_a_strategy.md`.

Part B has two phases:

1. **Phase 1 — feasibility.** Reuse the Part A day-by-day backtracking solver to obtain *any* valid roster.
2. **Phase 2 — soft-cost optimisation.** Improve that roster with a **stochastic hill climber + iterated local search (ILS)** over **same-day nurse swaps**, which by construction preserves all daily-cover hard constraints. It stops the instant it can *prove* optimality (cost = an admissible lower bound), otherwise after a long dry spell, otherwise at the deadline.

---

## 1. Phase 1 — feasibility (copy of Part A)

- The whole Part A solver is embedded in `part_b.py` with **one change**: `solve(...)` takes an explicit `deadline` and returns the roster as a `list[list[str]]` (or `None`) instead of a JSON dict, so Phase 2 can mutate it in place.
- Same bitmask domains, AC-3 + H7-cardinality propagation, MRV/degree/LCV-ish crew builder, `enough_capacity`/`enough_b_capacity` bounds, restart schedule. See [`summary_part_a_strategy.md`](summary_part_a_strategy.md).
- **Deadline / I/O reserve:** `deadline = START + T − min(1.0, max(0.3, 0.02*T))`. The reserve (0.3 s … 1.0 s) guarantees time to write the JSON. Because `solve()` returns on the *first* valid roster, whatever time is left becomes the Phase 2 budget automatically.

---

## 2. Soft cost — the algebraic form used

The handout cost `C = 9 Σ_i (1/3)[(C_{i,M}−μ_i)² + (C_{i,A}−μ_i)² + (C_{i,E}−μ_i)²]` is computed in the equivalent integer form

```python
cost_of(cm, ca, ce) = 3*(cm*cm + ca*ca + ce*ce) - (cm + ca + ce)**2
```

which, by the identity `3(x²+y²+z²) − (x+y+z)² = (x−y)² + (y−z)² + (x−z)²`, equals the **sum of squared pairwise imbalances** of a nurse's M/A/E counts:

```
cost_of(cM,cA,cE) = (cM−cA)² + (cA−cE)² + (cM−cE)²
```

Counts are held per nurse in `cM[i], cA[i], cE[i]`; a `B` contributes `(1,1,0)`, `R` contributes `(0,0,0)`.

---

## 3. Admissible lower bound (used to prove optimality)

`lower_bound(N, D, m, a, e, K)` returns a value `lb ≤ C*` (the true optimum), so **`best == lb` proves optimality**.

Two ingredients:

1. **Column totals are fixed by H4.** Every valid roster has exactly `TM = m·D` mornings, `TA = a·D` afternoons, `TE = e·D` evenings in total (a `B` is one of each). For integers `d_i` with a fixed sum `S`, `Σ d_i²` is minimised by spreading as evenly as possible:
   `even_sq(S) = (N−r)·b² + r·(b+1)²` where `b, r = divmod(|S|, N)`.
   Summing the three pairwise terms:
   `lb_pair = even_sq(TM−TA) + even_sq(TA−TE) + even_sq(TM−TE)`.
2. **`K < 3` bound.** If no nurse can reach a balanced `(k,k,k)` with `k>0`, every working nurse costs ≥ 2 and at least `⌈U/K⌉` nurses must work (`U = (m+a+e)·D`), giving `lb_K = 2·⌈U/K⌉`.

`lb = max(lb_pair, lb_K)`. Worked examples: `test1 → 36` (= optimum), `test2 → 24` (= optimum), `test3 → 18` (= optimum, via `lb_K`), `ctest1 → 60` (optimum is 96, so *not* provable → keep searching).

---

## 4. Neighbourhood — same-day swap

The single move is:

> Pick a day `j` and two nurses `i1, i2` free on that day; **swap** `roster[i1][j]` with `roster[i2][j]`.

- The day's per-type demand is a **multiset unchanged by swapping two nurses on that day**, so **H4** (exact `m/a/e`), the "no B on a G day" rule, and **H7** (each S day has a B) are auto-preserved and never re-checked.
- Only **per-nurse** constraints can break; they are checked incrementally on the two touched cells in `eval_swap`:
  - **H1** — a `B` may only move onto a surgical nurse.
  - **H2, H3, H6** — `place_ok(prev, v, nxt)` for `(i1,j)` and `(i2,j)`; neighbours are unchanged.
  - **H5** — `h5_ok(i, j, v)` only when an `R` becomes a working shift (the only direction that can create a 6-day stretch).
  - **H8** — `sum + unit(new) − unit(old) ≤ K` for each nurse.
  - **H9** — leave cells are excluded up front (`day_nurses[j]` / `nurse_days[i]`), so they are never touched.

**Every accepted swap yields a valid roster.** Interrupting Phase 2 at any moment leaves a valid answer.

### Incremental cost delta
Only `i1, i2` change, so `Δ = Δcost(i1) + Δcost(i2)` in O(1) per candidate.

---

## 5. Move selection — imbalance-biased nurse, greedy partner

`active = [i for i in range(N) if nurse_days[i]]` (nurses with ≥1 non-leave day). Each iteration:

1. **Choose the nurse `i1` by tournament selection biased toward imbalance.** Sample `TOURN = 3` nurses uniformly from `active` and keep the one with the largest own cost `cost_of(cM,cA,cE)` (= its pairwise imbalance). Imbalanced nurses are where a rebalancing swap removes the most cost; the tournament keeps randomness so structurally-stuck nurses (e.g. surgical B-carriers) don't monopolise the search. Larger `TOURN` ⇒ greedier.
2. **Pick a random non-leave day** `j` for `i1` (`nurse_days[i1]`).
3. **Greedy over the partner:** scan all `i2 ∈ day_nurses[j]`, compute the swap delta, and track
   - `best_i2` — the strictly-best improving swap, and
   - `side_i2` — the first zero-delta (plateau) swap.
4. **Accept:** if an improving swap exists, take it; else take a plateau swap with probability `P_SIDE = 0.25`; else count a "fail".

So it is **best-improvement over the second nurse**, with the *first* nurse chosen by imbalance. No random *worsening* move is ever accepted outside a kick.

---

## 6. Iterated Local Search — kicks

Counters: `fails` (steps since last improvement), `kicks_idle` (kicks since last improvement).
`KICK_AFTER = max(120, 10·N)`.

When `fails ≥ KICK_AFTER`:
1. **Restore** roster + counts to the best-so-far and set `cur = best`.
2. **Perturb** with `3 + randrange(5)` (3–7) random *legal* same-day swaps (each validated by `eval_swap`, up to 40 trials).
3. `fails = 0`, `kicks_idle += 1`, resume greedy descent.

This is the only escape from local minima; there is no SA-style probabilistic worsening.

---

## 7. Stopping conditions

The loop ends as soon as **any** holds:

1. **Provably optimal** — `best ≤ lb`. Checked before the loop and right after each new best. This is the big early-out (e.g. test1/2/3 finish in ~0.15 s).
2. **Deadline** — checked every 128 iterations: `time.perf_counter() > deadline`.
3. **Conservative stagnation stop** — also every 128 iterations: `now − last_improve > stall_limit` **and** `kicks_idle ≥ KICK_STOP`, with
   `stall_limit = max(2.0, 0.4·(deadline − START)) ≈ 0.4·T` and `KICK_STOP = 40`.
   I.e. give up early only after ~40 % of the budget with **zero** improvement *and* ≥ 40 diversifying kicks.

A guard `if lb > best: lb = 0` disables the bound if it is ever (buggily) above the current cost, so we can never stop too early by mistake. Any exception is swallowed at top level; the Phase-1 roster is still valid.

**Why stop before the deadline?** In Part B *cost is primary and runtime is only a tie-break*. So we stop early only when (a) cost is provably optimal, or (b) the search has clearly converged. The `0.4` fraction is the knob: lower ⇒ reclaim more runtime (better tie-break), higher ⇒ protect cost harder.

**Optimality risk of the stagnation stop (rough).** Between kicks the code does full best-improvement descent, so at stall time we are at a *true local optimum of the 1-swap neighbourhood* (any single improving swap would already have been taken — the whole neighbourhood is re-scanned `≈ 0.8·κ·T/(D·N²) ≫ 1` times, κ a machine constant). Suboptimality therefore requires a strictly better basin reachable only by a ≥2-swap move, missed by the `m` idle kicks. The number of idle kicks scales as
`m ≈ (0.4·T · iters_per_sec) / (10·N) ∝ T / N²` (on this machine `m ≈ 10⁵·T/N²`),
and the miss probability is `≈ (1−p)^m ≈ exp(−p·m)` for per-kick escape probability `p`. So the risk **rises with N** (fewer kicks) and **falls with T** — a larger `T` makes the early stop *safer*, not riskier, because we run proportionally more kicks before quitting.

---

## 8. State bookkeeping

| Structure | Purpose |
|---|---|
| `roster[i][j]` | current shift matrix (mutated in place) |
| `cM[i], cA[i], cE[i]` | per-nurse M/A/E counts, updated in `do_swap` |
| `best_roster`, `best_cM/A/E`, `best` | best-so-far snapshot for ILS restore |
| `cur` | current cost, updated by `+Δ` per swap |
| `day_nurses[j]` | non-leave nurses available on day j |
| `nurse_days[i]` | non-leave days available to nurse i |
| `active` | nurses with ≥1 non-leave day (tournament pool) |
| `last_improve`, `kicks_idle` | drive the stagnation stop |
| `lb` | admissible lower bound for the optimality early-out |

Constants: `MORN={'M','B'}`, `REST_OK={'R','E'}`, `CONTRIB` (per-letter `(m,a,e)`), `UNIT` (H8 units, `B=2`, `R=0`, else 1), `P_SIDE=0.25`, `TOURN=3`, `KICK_AFTER=max(120,10N)`, `KICK_STOP=40`. RNG `random.Random(0xC0FFEE)` (deterministic).

---

## 9. Answers to the direct questions

**How are states modified?** By swapping two nurses' shifts on one day — nothing else. Same-day swaps preserve the day's shift multiset, so H4/H7 are free; H1/H2/H3/H5/H6/H8/H9 are checked incrementally on the two cells.

**How are nurses chosen?** `i1` by a size-3 tournament biased toward the most *imbalanced* nurse (largest own `(cM−cA)²+(cA−cE)²+(cM−cE)²`); `i2` greedily as the best-improving partner on a random day of `i1`.

**When do you stop?** (1) `best ≤ lb` — provably optimal; (2) deadline; (3) stagnation: ≈0.4·T with no improvement **and** ≥40 idle kicks. Cost is primary, so early stops happen only when optimal or clearly converged.

---

## 10. One-line summary

**Phase 1**: reuse Part A for any valid roster. **Phase 2**: descend the soft cost with a **stochastic hill climber** over **same-day swaps** (which preserve daily cover for free), choosing the nurse to fix by **imbalance-biased tournament** and its partner by **best improvement**, plateau-walking with prob 0.25 and escaping stalls with **ILS kicks**, and stopping the moment cost meets an **admissible lower bound** (provably optimal) — otherwise after a long, well-diversified dry spell, otherwise at the deadline.
