# Part B — Solver Strategy Summary

> Analysis of the current implementation in `part_b.py`.
> Describes what the code *does*, in the same style as `summary_part_a_strategy.md`.

Part B has two phases:

1. **Phase 1 — feasibility.** Reuse the Part A day-by-day backtracking solver to obtain *any* valid roster.
2. **Phase 2 — soft-cost optimisation.** Improve that roster with a **stochastic hill climber + iterated local search** over **same-day nurse swaps**, which by construction preserves all hard constraints on the day.

---

## 1. Phase 1 — feasibility (copy of Part A)

- The whole Part A solver is embedded in `part_b.py` with **one change**: `solve(...)` now takes an explicit `deadline` and returns the roster as a `list[list[str]]` (or `None`) instead of a JSON-ready dict. This lets Phase 2 mutate the same structure in place.
- Same bitmask domains, same AC-3 + H7-cardinality propagation, same MRV/degree/LCV-ish day-crew builder, same `enough_capacity` / `enough_b_capacity` lower bounds, same restart schedule. See [`summary_part_a_strategy.md`](summary_part_a_strategy.md) for details.
- Deadline handling matches Part A: `deadline = START + T − min(1.0, max(0.2, 0.02*T))`. Whatever time is left after Phase 1 becomes the improvement budget.

---

## 2. Soft cost — algebraic form actually used

The handout's cost is
$$
\mathcal{C} = 9\sum_i \tfrac{1}{3}\big[(C_{i,M}-\mu_i)^2 + (C_{i,A}-\mu_i)^2 + (C_{i,E}-\mu_i)^2\big]
$$

The code uses the equivalent integer form:

```python
cost_of(cm, ca, ce) = 3*(cm*cm + ca*ca + ce*ce) - (cm + ca + ce)**2
```

This is `3 * variance-of-counts` scaled to integers, so no floats are needed in the inner loop.

Counts are maintained per nurse in three arrays `cM[i]`, `cA[i]`, `cE[i]`. A `B` contributes `(1, 1, 0)`; `R` contributes `(0, 0, 0)`.

---

## 3. Neighbourhood — same-day swap

The single move used is:

> Pick a day `j` and two nurses `i1, i2` on that day; **swap** `roster[i1][j]` with `roster[i2][j]`.

Why this specific move:

- The day's per-type demand (how many `M/A/E/B` on day j) is a **multiset that is unchanged by swapping two nurses on that day**.
- Therefore **H4** (exact `m/a/e` daily cover), the "no B on a G day" rule, and **H7** (each S day has a B) are automatically preserved. They are never re-checked.
- Only **per-nurse** constraints can break, and they are checked incrementally on the two touched cells before the swap is accepted:
  - **H1** — a `B` may only sit on a surgical nurse (checked when the shift being moved is `B`).
  - **H2, H3, H6** — checked by `place_ok(prev, v, next)` for both `(i1, j)` and `(i2, j)`. Neighbours don't change; only the value at column `j` does.
  - **H5** — checked by `h5_ok(i, j, v)` only when an `R` is being replaced with a working shift (the only direction that can create a 6-day working stretch). All 6-day windows containing `j` are examined.
  - **H8** — cheap arithmetic check on `sum + unit(new) − unit(old) ≤ K` for each of the two nurses.
  - **H9** — cells on leave are filtered out via `day_nurses[j]` (nurses with `leaves[i*D+j] == 'L'` never enter the pool for day `j`).

Because H4/H7 are structurally preserved and the others are checked before every swap, **every accepted swap yields another valid roster**. Interrupting the hill climb at any time leaves the current best as a valid answer.

### Incremental cost delta

Only `i1` and `i2` change:

```
Δ = (cost_of(new cM[i1], cA[i1], cE[i1]) − cost_of(old cM[i1], cA[i1], cE[i1]))
  + (cost_of(new cM[i2], cA[i2], cE[i2]) − cost_of(old cM[i2], cA[i2], cE[i2]))
```

O(1) work per candidate swap — no need to recompute the whole cost.

---

## 4. Move selection — greedy over one random nurse

At each iteration:

1. Pick a **random day** `j = randrange(D)`.
2. Pick a **random nurse** `i1` from `day_nurses[j]` (which excludes leave cells).
3. Scan **all other nurses** `i2` on that same day; compute the swap delta.
4. Track two candidates:
   - `best_i2` — the swap with the **smallest negative delta** (best improvement).
   - `side_i2` — the first **zero-delta** feasible swap seen (a plateau move).
5. Decide:
   - If a strictly improving swap exists → take it, reset the stall counter.
   - Else if a zero-delta move exists → take it with **probability `P_SIDE = 0.25`** (plateau walk); otherwise increment the stall counter.
   - Else → increment the stall counter.

So it's a **first-improvement + best-of-day hybrid**: random `(j, i1)`, but greedy over the second nurse. Random-restart-of-neighbourhood, greedy-inside.

**No random *worsening* moves are ever taken.** The only source of randomness in accepted moves is (a) the plateau probability, (b) the random `(j, i1)` seed, (c) the perturbation kicks (see §5).

---

## 5. Iterated Local Search — when it "kicks"

Two counters:

- `fails` — steps since the last strictly improving move.
- `KICK_AFTER = max(120, 10 * N)` — stall threshold.

When `fails >= KICK_AFTER`:

1. **Restore** the roster and count arrays to the **best-so-far** (`best_roster`, `best_cM/A/E`) and set `cur = best`.
   → this is the "return to the best" part of Iterated Local Search.
2. **Perturb**: apply `kicks = 3 + randrange(5)` (i.e. 3 to 7) **random legal same-day swaps**, sampled with up to `40` trials to find that many valid ones.
   Each perturbation swap is validated by `eval_swap`, so the roster remains valid; its cost is *not* required to improve.
3. Reset `fails = 0` and resume greedy hill climbing from that perturbed roster.

This is the only mechanism that lets the search **escape local minima**. There are no simulated-annealing-style probabilistic worsening acceptances outside the kick.

---

## 6. Stopping conditions

The optimisation loop terminates as soon as any of:

1. **Optimal reached** — `best == 0`. This is the global minimum of `C` and no further improvement is possible.
2. **Deadline hit** — every 256 iterations the code checks `time.perf_counter() > deadline`; if so, break.
3. **Initial-state shortcut** — before the loop, if `best == 0` already or the deadline is already past, return immediately.

`deadline` here is the *same* deadline Phase 1 used. So Phase 2 keeps running until `T − ~1s` is exhausted, then returns the best roster it has ever seen.

There is **no cap on iterations** and **no "give up after X kicks"** — as long as time remains, the ILS keeps kicking.

Any exception during hill climbing is swallowed at the top level (`try/except Exception`) — the roster from Phase 1 is guaranteed still valid, so the worst case just returns that.

---

## 7. State bookkeeping

Data kept in lockstep with `roster`:

| Structure   | Purpose |
|---|---|
| `roster[i][j]` | the current shift matrix (mutated in place) |
| `cM[i], cA[i], cE[i]` | per-nurse M/A/E counts, updated inside `do_swap` |
| `best_roster`, `best_cM/A/E`, `best` | best-so-far snapshot for the ILS restore |
| `cur` | current cost, updated by adding `Δ` after each swap |
| `day_nurses[j]` | pre-filtered list of non-leave nurses for day j (built once) |
| `leave[i][j]` | precomputed boolean leave matrix |

Constants:

- `MORN = {'M', 'B'}` — shifts counting as morning for H2/H3.
- `REST_OK = {'R', 'E'}` — shifts allowed to follow a `B` (H6).
- `CONTRIB` — `(m, a, e)` contribution of each shift letter.
- `UNIT` — H8 shift-unit cost per letter (`B = 2`, `R = 0`, else `1`).

RNG is `random.Random(seed=0xC0FFEE)` (fixed seed → deterministic runs by default).

---

## 8. Answers to the direct questions

**Q. How are you modifying the states?**
By **swapping two nurses' shifts on a single day**. Nothing else. Because same-day swaps preserve the day's shift-type multiset, all daily-cover constraints (H4, H7) are auto-preserved; per-nurse constraints (H1, H2, H3, H5, H6, H8, H9) are checked incrementally on just the two touched cells before the swap is accepted.

**Q. Are you taking random choices for restart?**
Partially:

- The **move selection itself is not random-worsening** — hill climbing only descends (or optionally sidesteps on plateaus with `P_SIDE = 0.25`).
- The **stall-kick (Iterated Local Search)** is random: after `max(120, 10*N)` non-improving steps, jump back to the best roster and apply **3–7 random legal same-day swaps** as a perturbation, then continue.
- The (day, first-nurse) pair sampled each iteration is uniformly random from valid cells.
- The RNG is seeded (`0xC0FFEE`), so a given input produces a reproducible run.

**Q. When do you stop looking for more?**
The optimisation phase stops when **any of these** is true:

1. `best == 0` — provably optimal, no further improvement possible.
2. `time.perf_counter() > deadline` — the per-instance budget `T` (minus a small I/O reserve) has run out.
3. An unexpected exception occurs — swallowed, and the best roster so far is returned.

There is **no iteration cap** and **no "stagnation for N kicks then quit"** — as long as time remains, kicks keep firing.

---

## 9. One-line summary

**Phase 1**: reuse Part A to get any valid roster.
**Phase 2**: descend the soft cost with a **stochastic hill climber** over **same-day nurse swaps** (which trivially preserve daily-cover constraints), plateau-walk with probability 0.25, and escape stalls via **Iterated Local Search kicks** (3–7 random legal swaps from the best-so-far), until either `cost = 0` or the deadline hits.
