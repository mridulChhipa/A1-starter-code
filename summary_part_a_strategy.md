# Part A — Solver Strategy Summary

> Analysis of the current implementation in `part_a.py`.
> This is a description of what the code *does*, not a spec of what it *should* do.

The solver in [`part_a.py`](part_a.py) treats the roster as a **CSP over bitmask domains** and solves it with **day-level backtracking** wrapped in **randomised restarts**. It is *not* the textbook "one variable = one cell" backtracker; it's a hybrid: greedy inside a day, backtracking across days.

---

## 1. Variables, domains, encoding

- **Variable = one (nurse, day) cell.** `N × D` variables in total.
- **Domain = 5-bit mask** over `{M, A, E, B, R}`
  (`M_BIT=1, A_BIT=2, E_BIT=4, B_BIT=8, R_BIT=16`).
  Bitwise ops replace set ops — much faster and avoids importing anything.
- **Static domain** (`static_dom`) is precomputed from **unary constraints**:
  - H9 (leaves) → cell forced to `{R}`.
  - H1 + H4-B-only-on-S (from Piazza) → `B` removed unless *(surgical nurse AND `S` day)*.

---

## 2. Constraint handling by type

| Constraint | How it's enforced |
|---|---|
| **H1** (domain)                                    | Unary filter on `static_dom`. |
| **H2, H3, H6** (binary, day j ↔ day j+1)           | Encoded as `FWD` / `BWD` transition tables between adjacent days' domains, then propagated by **AC-3**. |
| **H4** (exact `m/a/e` per day, global on that day) | Enforced constructively by `build_day` — it *picks* a full valid crew for the day rather than filtering. |
| **H5** (≤5 consecutive)                            | Tracked with a `streak[i]` counter; also folded into a **capacity upper bound** via `work_cap[j] = span − span // 6`. |
| **H6 residue** (after committing yesterday)        | `options()` masks today by `FWD[yesterday's shift]`. |
| **H7** (each `S` day has a `B`)                    | (a) enforced greedily inside `candidates`, which iterates `nb = 1 .. min(m, a, #B-capable)` for `S` days. (b) enforced as a **hidden cardinality constraint** inside `propagate`: if only one nurse still has `B` in her domain on an `S` day, she is forced to `B`. |
| **H8** (K budget)                                  | `used[i]` counter; a `B` costs 2. Feeds into `options()` and two **global lower-bound checks** (`enough_capacity`, `enough_b_capacity`). |
| **H9**                                             | Baked into `static_dom`. |

---

## 3. Filtering / propagation

Three layers, from cheapest to strongest:

1. **Unary preprocessing** on `static_dom` (H1, H9, B-on-S).
2. **AC-3 with an H7-cardinality rule** in `propagate()`:
   - Standard AC-3 over the per-nurse chain of days using `FWD`/`BWD` (H2/H3/H6).
   - After every AC-3 pass, scan each `S` day: if only one surgical nurse still supports `B`, pin her to `B` (H7 as a "hidden constraint"), seed those cells, and re-run AC-3 to a fixpoint.
   - Uses a **queue with head index** (not `deque`) purely to avoid the `collections` import cost.
3. **Forward checking / bounded look-ahead** in `lookahead()`:
   - After committing day j, propagate only over a **horizon of `AC3_HORIZON = 8` days** (`start .. start+8`), seeded with:
     - Cells whose nurse has `used[i] ≥ K` → forced to `R`.
     - Cells whose nurse has `budget = 1` left → `B` removed.
     - Cells where `streak[i] ≥ 5` → forced to `R`.
     - The transition from day j into day j+1 (H2/H3/H6).
   - If AC-3 wipes any domain, that day-commit is rejected before descending.

Plus two **admissible global lower bounds** used as forward-checks:

- `enough_capacity(j)` — total remaining shift-units owed vs. `Σ min(K − used[i], workable + surgical_extra)`. Uses `work_cap` (H5 relaxation) and `surg_left` (bonus unit only on future S days for surgical nurses).
- `enough_b_capacity(j)` — remaining `S` days vs. `Σ (K − used[i]) // 2` over surgical nurses, i.e. number of *pairs* of budget still available for `B`.

These prune whole subtrees at each node, and are also run once before the search to reject clearly infeasible instances.

---

## 4. Search structure

- **Variable ordering: static, chronological over days (j = 0 → D−1).** Not per-cell MRV.
- **Value construction inside a day: `build_day`.** This is where the classical CSP heuristics live:
  - **MRV over roles.** For the pending set of roles in `('B','M','A','E')`, pick the role with the least *slack* `= |eligible pool| − needed`.
  - **Degree heuristic tiebreaker.** Among equally tight roles, pick the one whose eligible nurses are most contested by the *other* still-unfilled roles
    (`popcount(opts[i] & other_pending_bits)`).
  - **LCV-ish nurse pick within a role.** Sort candidate nurses by a rank tuple:
    1. **`spends_b_budget`** — penalise assigning a surgical nurse (esp. even-budget) to a non-B role when future S-days remain.
    2. **Alternatives count** — prefer nurses with fewer other roles they could still fill (spend the least flexible first, keep the versatile ones for later roles).
    3. **`fit[0] * (max_shifts − used[i])`** — flippable: either spread K evenly across nurses (`fit = −1`, prefer roomy nurses) or pack tightly (`fit = +1`, prefer nearly-full nurses).
    4. **`streak[i]`** — prefer nurses less deep into a working streak (defers H5 pressure).
    5. **`jitter`** — random tiebreaker after the deterministic passes.
- **Branching over full-day columns: `candidates`.** For each day it enumerates crews indexed by `nb` = number of `B` shifts (`0` on G, `1 .. min(m, a, #B-capable)` on S), retries `branch` times per `nb` with different jitter, and dedups by the crew tuple.

---

## 5. Backtracking + restarts

- Recursive `search(j, ...)`:
  - For each candidate crew, `apply_day(j, ...)`, run the global capacity checks + `lookahead(j+1)`, recurse.
  - On failure at a leaf, restore `used`, `streak`, `roster` and try the next candidate.
  - Each recursion pop decrements a shared `budget[0]`; hitting 0 raises **`Restart`**.
  - Deadline hit → raise **`SearchTimeout`** and return `{}`.
- **Attempt loop** (`while time.perf_counter() < deadline`):

| attempt | rng                                    | `fit` | `reserve` | `branch`                     | backtrack budget                     |
|---------|----------------------------------------|-------|-----------|------------------------------|--------------------------------------|
| 0       | None (deterministic)                   | −1    | False     | 1                            | 200                                  |
| 1       | None                                   | +1    | False     | 1                            | 200                                  |
| 2       | None                                   | −1    | True      | 1                            | 200                                  |
| 3       | None                                   | +1    | True      | 1                            | 200                                  |
| ≥4      | seeded `random.Random(0x5EED*attempt+17)` | rotates | rotates | `min(attempt // 4 + 2, 6)` | `200 · 2^min(attempt // 4, 12)`     |

So: 4 pure greedy passes with different strategy switches, then progressively wider branching + randomised tie-breaks with an exponentially growing backtrack budget — a **restarting randomised backtrack search**.

---

## 6. Micro-optimisations (worth noting because they change reasoning about the code)

- Deferred imports: `csv`, `random`, `json` are imported only if needed (start-up latency matters against `T`).
- `dump_json` writes JSON by hand for the common "safe alphabet" case to avoid importing `json`.
- Bitmask domains + `bin(x).count('1')` for popcount rather than set arithmetic.
- Wall clock counted from module load into `START`; deadline is `START + T − ~0.2–1.0s` reserve for I/O.

---

## 7. What is *missing* / not yet done

- `part_b.py` is untouched — it just parses the CSV and prints it; no solver, no soft-cost handling.
- No use of the soft cost `C` inside Part A's search (fine, since Part A is scored purely on validity + time).
- Part A does *not* do per-cell MRV over `(nurse, day)` variables; it commits an entire day at a time. This is a deliberate tradeoff (shallower tree, coarser branching).

---

## 8. One-line summary

**Chronological day-by-day backtracking**, where each day is filled by a **greedy MRV-over-roles / LCV-over-nurses crew builder**, guarded by **AC-3 with an H7-cardinality rule**, a **bounded look-ahead (8 days)**, and two **global K-capacity lower bounds**, and driven by a **restart schedule** that widens branching, flips two strategy switches, and randomises tie-breaks over time.
