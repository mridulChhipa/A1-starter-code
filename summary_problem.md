# COL333 Assignment 1 — Nurse Scheduling (Problem Summary)

> Distilled from `A1-Intro-to-AI-Release.pdf`, `problem_statement.md`, and `Piazza.md`.
> Read this file instead of the PDF. Only re-open the PDF if something below is contradicted by code / tests.

---

## 1. High-level Task

Build a **nurse roster** for a hospital that satisfies staffing needs and per-nurse constraints. It is modeled as a **Constraint Satisfaction Problem (CSP)**.

- **Part A (~80% weight):** Find *any* roster satisfying all hard constraints, as fast as possible.
- **Part B (~20% weight):** Among valid rosters, find one that minimizes a soft cost (evenly distributed shifts per nurse). Runtime is only a tiebreaker in Part B; cost is primary.

The two parts are evaluated independently — `part_b.py` must not assume `part_a.py` ran.

---

## 2. Domain Objects

| Symbol | Meaning |
|---|---|
| `N` | total nurses |
| `D` | number of days in the roster |
| `N_s` | number of surgical nurses (indices `0 .. N_s-1`) |
| `N_g` | number of general nurses (indices `N_s .. N-1`), with `N_s + N_g = N` |
| `m, a, e` | *exact* count of nurses required on each day for Morning / Afternoon / Evening (all `> 0`) |
| `T` | per-instance wall-clock budget in seconds |
| `days` | string of length `D` over `{G, S}` (General / Surgical day) |
| `K` | maximum shifts *any* one nurse can work across all `D` days |
| `leaves` | string of length `N·D`; block `i` of `D` chars is nurse `i`; `L`=leave, `W`=available |

### Shifts

Each cell `(nurse i, day j)` gets **exactly one** of:

- `M` — morning
- `A` — afternoon
- `E` — evening
- `B` — surgical (morning + afternoon combined; only surgical nurses; only on `S` days)
- `R` — rest

Counting rules (from Piazza):
- **For H1** (one-per-day): `B` is one shift *type*.
- **For H8** (K budget): `B` counts as **2 shifts** (it fills both an M slot and an A slot).
- For staffing (H4): a `B` contributes **+1** to the day's M count *and* **+1** to the A count (single nurse, two demand slots satisfied).

### Days
- Nurses and days are **0-indexed**.
- Surgical nurses: indices `0 .. N_s-1`. General nurses: `N_s .. N-1`.

---

## 3. Hard Constraints (Part A)

| ID | Statement |
|---|---|
| **H1** | Every (nurse, day) is assigned one of `{M, A, E, R, B}`. `B` **only** for surgical nurses, and (from Piazza) **only** on `S` days. |
| **H2** | No nurse works two consecutive **morning** shifts. |
| **H3** | No nurse works an `M` shift immediately after an `E` shift (day j-1=E ⇒ day j ≠ M). |
| **H4** | On every day, *exactly* `m` nurses on M, `a` on A, `e` on E. A `B` counts as one M and one A. |
| **H5** | No nurse works more than **5 consecutive days** — every window of 6 consecutive days must contain ≥1 rest. (If `D ≤ 5` the rest is not required.) |
| **H6** | A surgical nurse assigned `B` on day j cannot be `M` or `A` on day j+1 (only `R` or `E`). |
| **H7** | Every `S` day has ≥1 surgical nurse assigned `B`. |
| **H8** | Each nurse works ≤ `K` shifts across the whole roster (with `B` counting as 2). |
| **H9** | If nurse i has leave on day j (`L` in the leaves string), that cell must be `R`. |

A roster is **valid ⇔ all H1–H9 hold**.

---

## 4. Soft Constraint (Part B)

For each nurse `i`, let `C_{i,M}`, `C_{i,A}`, `C_{i,E}` be counts of M / A / E shifts (a `B` adds 1 to both `C_{i,M}` and `C_{i,A}`; `R` doesn't count).

Let `μ_i = (C_{i,M} + C_{i,A} + C_{i,E}) / 3`.

$$
\mathcal{C} \;=\; 9 \sum_{i=0}^{N-1} \frac{1}{3}\Big[(C_{i,M}-\mu_i)^2 + (C_{i,A}-\mu_i)^2 + (C_{i,E}-\mu_i)^2\Big]
$$

- Lower `C` = better. `C = 0` when each nurse has equal M/A/E counts.
- `C` is always an integer.

---

## 5. Input / Output Contract

```
python part_a.py <input_csv_path> <output_json_path>
python part_b.py <input_csv_path> <output_json_path>
```

- Input CSV: one header row + one value row, columns exactly `N,D,N_s,N_g,m,a,e,T,days,K,leaves`.
- Output JSON: **exactly one** object, keys `"Ni_j"` for every nurse i, day j; values in `{"M","A","E","R","B"}`.
- If no valid roster exists (or on any failure): write `{}` (empty JSON object).

Tools shipped in starter code:
- `verifier.py <csv> <json>` — checks H1–H9.
- `visualizer.py <csv> <json> NUM_DAYS_PER_LINE` — prints the roster.

---

## 6. Environment & Restrictions

- Python **3.10** in a Conda env named `ai_a1` (`conda create -n ai_a1 python=3.10`).
- **No extra packages.** Standard library only. `collections.deque` etc. is fine.
- **No** external solvers (e.g. `z3`).
- **No** multithreading, multiprocessing, or subprocesses.
- Single CPU, 64 GB RAM machine.
- Only algorithms taught in class or reasonable extensions (heuristics, randomised restarts, etc.) are allowed.

---

## 7. Evaluation

- **Part A:** Only *time to a valid roster* matters (given validity). Faster = better.
- **Part B:** Roster cost `C` is primary; runtime is a tiebreaker.
- Per-instance limit is `T` (from the CSV). Hard instances (`N ≤ 50`, `D ≤ 30`) get up to **20 minutes** (was 10; updated on Piazza).
- Infeasible test cases are handled separately; the verifier will call `{}` INVALID on them — that's expected.

---

## 8. Submission

`submission.zip` unzips to a folder containing:

- `part_a.py`
- `part_b.py`
- `report.txt` (≤ 2 pages, 11 pt Arial; first line = names + entry numbers)
- `group.txt` (one entry number per line, e.g. `2020CSZ1234`)

Individual **or** pairs (partner from same class). Only one team member uploads on Gradescope.

---

## 9. Key Gotchas (from Piazza + Handout)

- `B` shifts can appear **only on `S` days**. On `G` days, `B` is illegal even for surgical nurses.
- H4 must hold **exactly** (not ≥). And `m, a, e` are always ≥ 1.
- Time budget `T` is **per-instance** and part of the CSV; it may be much smaller than 20 minutes for easy instances.
- Wall-clock starts at process load — CSV read + JSON write are part of the budget.
- For H5, only the "≥ 1 rest in every 6-day window" reading; edge case: `D ≤ 5` doesn't need any rest.
- The H7 verifier bug in the older starter has been fixed; the handout wording of H7 is authoritative.
