import sys
import time

# csv, random and json are deliberately not imported at module scope, for the
# same reason as in part_a: interpreter start up dominates the wall clock over
# a whole test suite, and importing csv/json pulls in re, enum and functools.
# They are imported only when actually needed.

# Wall clock starts when the program is loaded, so reading the input counts
# against the budget T just like the search and the optimisation do.
START = time.perf_counter()

# ---------------------------------------------------------------------------
# Part A: find one valid roster as fast as possible.
#
# This block is copied from part_a.py (day-by-day backtracking with randomised
# restarts). The only changes are that solve() takes the deadline as an
# argument and returns the roster as a matrix (or None on failure) rather than
# a JSON-ready dict, so Part B can keep optimising the same structure in place.
# ---------------------------------------------------------------------------

# Shift bits, so a nurse's legal shifts for a day fit in one integer.
M_BIT, A_BIT, E_BIT, B_BIT, R_BIT = 1, 2, 4, 8, 16
BIT = {'M': M_BIT, 'A': A_BIT, 'E': E_BIT, 'B': B_BIT, 'R': R_BIT}
ALL_BITS = M_BIT | A_BIT | E_BIT | B_BIT | R_BIT
# Roles in the order the day's demand tuple uses: B, M, A, E.
ROLE_BIT = (B_BIT, M_BIT, A_BIT, E_BIT)

# H2, H3 and H6 are binary constraints between a nurse's consecutive days, so
# each nurse's row is a chain of variables and arc consistency applies to it
# directly. FWD[v] is the set of values allowed on the next day when today
# holds v; BWD[v] is the set allowed on the previous day.
FWD = {
    M_BIT: A_BIT | E_BIT | R_BIT,
    A_BIT: ALL_BITS,
    E_BIT: A_BIT | E_BIT | R_BIT,
    B_BIT: E_BIT | R_BIT,
    R_BIT: ALL_BITS,
}
BWD = {
    M_BIT: A_BIT | R_BIT,
    A_BIT: M_BIT | A_BIT | E_BIT | R_BIT,
    E_BIT: ALL_BITS,
    B_BIT: A_BIT | R_BIT,
    R_BIT: ALL_BITS,
}

# How many days ahead the search re-runs AC-3 after committing a day.
AC3_HORIZON = 8


class SearchTimeout(Exception):
    # Raised to unwind the search when the budget T runs out.
    pass


class Restart(Exception):
    # Raised when an attempt has backtracked more than its budget allows.
    pass


def read_row(input_csv):
    """The instance as a dict of column name to raw string."""
    with open(input_csv, 'r') as f:
        text = f.read()

    lines = [line for line in text.splitlines() if line.strip()]
    if len(lines) >= 2:
        header = [name.strip() for name in lines[0].split(',')]
        values = [value.strip() for value in lines[1].split(',')]
        if len(header) == len(values):
            return dict(zip(header, values))

    import csv
    with open(input_csv, 'r') as f:
        return next(csv.DictReader(f))


def parse_input(input_csv):
    row = read_row(input_csv)
    N = int(row['N'])
    D = int(row['D'])
    N_s = int(row['N_s'])
    N_g = int(row['N_g'])
    m = int(row['m'])
    a = int(row['a'])
    e = int(row['e'])
    T = float(row['T'])
    days = row['days']
    max_shifts = int(row['K'])
    leaves = row['leaves']
    return N, D, N_s, N_g, m, a, e, T, days, max_shifts, leaves


def solve(N, D, Ns, Ng, m, a, e, T, days, max_shifts, leaves, deadline):
    """Greedy day-by-day construction with backtracking over whole days.

    Returns the roster as a list of N rows of D shift characters, or None if no
    valid roster is found within the deadline.
    """
    leave = [[leaves[i * D + j] == 'L' for j in range(D)] for i in range(N)]

    # ---- static feasibility -------------------------------------------------
    for j in range(D):
        free_today = sum(1 for i in range(N) if not leave[i][j])
        surgical_today = sum(1 for i in range(Ns) if not leave[i][j])
        if days[j] == 'S':
            if surgical_today == 0 or m == 0 or a == 0 or max_shifts < 2:
                return None
            if free_today < m + a + e - min(m, a):
                return None
        elif free_today < m + a + e:
            return None

    nonleave = [[0] * (D + 1) for _ in range(N)]
    surg_left = [[0] * (D + 1) for _ in range(N)]
    for i in range(N):
        for j in range(D - 1, -1, -1):
            free_day = 0 if leave[i][j] else 1
            nonleave[i][j] = nonleave[i][j + 1] + free_day
            surg_left[i][j] = surg_left[i][j + 1] + (
                free_day if (i < Ns and days[j] == 'S') else 0)

    work_cap = [0] * (D + 1)
    for j in range(D + 1):
        span = D - j
        work_cap[j] = span - span // 6

    units_left = [0] * (D + 1)
    for j in range(D - 1, -1, -1):
        units_left[j] = units_left[j + 1] + m + a + e

    s_left = [0] * (D + 1)
    for j in range(D - 1, -1, -1):
        s_left[j] = s_left[j + 1] + (1 if days[j] == 'S' else 0)

    # ---- arc consistency ----------------------------------------------------
    def revise(dom, i, j, d, table):
        cur = dom[i][j]
        neighbour = dom[i][j + d]
        kept = 0
        rest = cur
        while rest:
            v = rest & -rest
            rest ^= v
            if table[v] & neighbour:
                kept |= v
        if kept == cur:
            return 0
        dom[i][j] = kept
        return 1 if kept else -1

    def ac3(dom, start, stop, seeds=None):
        queue = []
        if seeds is None:
            for i in range(N):
                for j in range(start, stop - 1):
                    queue.append((i, j, 1))
                    queue.append((i, j + 1, -1))
        else:
            for i, j in seeds:
                if j - 1 >= start:
                    queue.append((i, j - 1, 1))
                if j + 1 < stop:
                    queue.append((i, j + 1, -1))

        head = 0
        while head < len(queue):
            i, j, d = queue[head]
            head += 1
            k = j + d
            if k < start or k >= stop:
                continue
            outcome = revise(dom, i, j, d, FWD if d == 1 else BWD)
            if outcome < 0:
                return False
            if outcome:
                if j - 1 >= start:
                    queue.append((i, j - 1, 1))
                if j + 1 < stop:
                    queue.append((i, j + 1, -1))
        return True

    def propagate(dom, start, stop, seeds=None):
        if not ac3(dom, start, stop, seeds):
            return False
        while True:
            forced = []
            for j in range(start, stop):
                if days[j] != 'S':
                    continue
                carrier, count = -1, 0
                for i in range(Ns):
                    if dom[i][j] & B_BIT:
                        count += 1
                        if count > 1:
                            break
                        carrier = i
                if count == 0:
                    return False
                if count == 1 and dom[carrier][j] != B_BIT:
                    dom[carrier][j] = B_BIT
                    forced.append((carrier, j))
            if not forced:
                return True
            if not ac3(dom, start, stop, forced):
                return False

    static_dom = []
    for i in range(N):
        row = []
        for j in range(D):
            if leave[i][j]:
                row.append(R_BIT)
            elif i < Ns and days[j] == 'S':
                row.append(ALL_BITS)
            else:
                row.append(ALL_BITS & ~B_BIT)
        static_dom.append(row)

    if not propagate(static_dom, 0, D):
        return None

    roster = [['R'] * D for _ in range(N)]
    used = [0] * N
    streak = [0] * N

    fit = [-1]
    reserve = [False]

    def options(j, dom=None):
        if dom is None:
            dom = static_dom
        opts = [0] * N
        prev_day = j - 1
        for i in range(N):
            if leave[i][j] or streak[i] >= 5:
                continue
            budget = max_shifts - used[i]
            if budget <= 0:
                continue
            prev = roster[i][prev_day] if prev_day >= 0 else 'R'
            mask = E_BIT
            if prev != 'B':
                mask |= A_BIT
            if prev not in ('M', 'B', 'E'):
                mask |= M_BIT
                if budget >= 2 and i < Ns and days[j] == 'S':
                    mask |= B_BIT
            opts[i] = mask & dom[i][j]
        return opts

    def lookahead(start):
        stop = min(D, start + AC3_HORIZON)
        if stop <= start:
            return static_dom

        dom = [row[:] for row in static_dom]
        seeds = []
        for i in range(N):
            row = dom[i]
            budget = max_shifts - used[i]
            if budget <= 0:
                for y in range(start, stop):
                    if row[y] != R_BIT:
                        row[y] = R_BIT
                        seeds.append((i, y))
            elif budget == 1:
                for y in range(start, stop):
                    if row[y] & B_BIT:
                        row[y] &= ~B_BIT
                        if not row[y]:
                            return None
                        seeds.append((i, y))
            if streak[i] >= 5 and row[start] != R_BIT:
                row[start] = R_BIT
                seeds.append((i, start))
            pinned = row[start] & FWD[BIT[roster[i][start - 1]]]
            if pinned != row[start]:
                if not pinned:
                    return None
                row[start] = pinned
                seeds.append((i, start))

        if not propagate(dom, start, stop, seeds):
            return None
        return dom

    def build_day(j, opts, nb, rng):
        need = {'B': nb, 'M': m - nb, 'A': a - nb, 'E': e}
        if need['M'] < 0 or need['A'] < 0:
            return None

        column = ['R'] * N
        taken = [False] * N
        pending = [s for s in ('B', 'M', 'A', 'E') if need[s] > 0]

        while pending:
            pending_bits = 0
            for shift in pending:
                pending_bits |= BIT[shift]

            target, target_pool, target_key = None, None, None
            for shift in pending:
                bit = BIT[shift]
                others = pending_bits & ~bit
                pool = []
                degree = 0
                for i in range(N):
                    if not taken[i] and opts[i] & bit:
                        pool.append(i)
                        degree += bin(opts[i] & others).count('1')
                slack = len(pool) - need[shift]
                if slack < 0:
                    return None
                key = (slack, -degree)
                if target_key is None or key < target_key:
                    target, target_pool, target_key = shift, pool, key

            still_needed = 0
            for shift in pending:
                if shift != target:
                    still_needed |= BIT[shift]

            hold_back = reserve[0] and target != 'B' and s_left[j] > 0

            def rank(i):
                spends_b_budget = 0
                if hold_back and i < Ns:
                    spends_b_budget = 1 + (1 - (max_shifts - used[i]) % 2)
                alternatives = bin(opts[i] & still_needed).count('1')
                jitter = rng.random() if rng is not None else 0.0
                return (spends_b_budget, alternatives,
                        fit[0] * (max_shifts - used[i]), streak[i], jitter)

            target_pool.sort(key=rank)
            for i in target_pool[:need[target]]:
                column[i] = target
                taken[i] = True
            pending.remove(target)

        return column

    def candidates(j, branch, rng, opts):
        low = 1 if days[j] == 'S' else 0
        high = min(m, a, sum(1 for i in range(N) if opts[i] & B_BIT)) \
            if days[j] == 'S' else 0
        if high < low:
            return []

        seen = set()
        out = []
        for nb in range(low, high + 1):
            for _ in range(branch):
                column = build_day(j, opts, nb, rng)
                if column is None:
                    break
                key = tuple(column)
                if key not in seen:
                    seen.add(key)
                    out.append(column)
                if len(out) >= branch:
                    return out
                if rng is None:
                    break
        return out

    def apply_day(j, column):
        for i in range(N):
            shift = column[i]
            roster[i][j] = shift
            if shift == 'R':
                streak[i] = 0
            else:
                streak[i] += 1
                used[i] += 2 if shift == 'B' else 1

    def enough_capacity(j):
        supply = 0
        for i in range(N):
            workable = nonleave[i][j]
            if work_cap[j] < workable:
                workable = work_cap[j]
            extra = surg_left[i][j]
            if workable < extra:
                extra = workable
            supply += min(max_shifts - used[i], workable + extra)
            if supply >= units_left[j]:
                return True
        return supply >= units_left[j]

    def enough_b_capacity(j):
        needed = s_left[j]
        if needed == 0:
            return True
        supply = 0
        for i in range(Ns):
            supply += (max_shifts - used[i]) // 2
            if supply >= needed:
                return True
        return False

    def search(j, branch, rng, budget, opts):
        if time.perf_counter() > deadline:
            raise SearchTimeout()
        if j == D:
            return True

        for column in candidates(j, branch, rng, opts):
            saved_used = used[:]
            saved_streak = streak[:]
            apply_day(j, column)
            nxt = None
            viable = enough_capacity(j + 1) and enough_b_capacity(j + 1)
            if viable and j + 1 < D:
                dom = lookahead(j + 1)
                if dom is None:
                    viable = False
                else:
                    nxt = options(j + 1, dom)
            if viable and search(j + 1, branch, rng, budget, nxt):
                return True
            used[:] = saved_used
            streak[:] = saved_streak
            for i in range(N):
                roster[i][j] = 'R'
            budget[0] -= 1
            if budget[0] <= 0:
                raise Restart()

        return False

    if not enough_capacity(0) or not enough_b_capacity(0):
        return None

    attempt = 0
    try:
        while time.perf_counter() < deadline:
            if attempt < 4:
                rng = None
            else:
                import random
                rng = random.Random(0x5EED * attempt + 17)
            fit[0] = -1 if attempt % 2 == 0 else 1
            reserve[0] = bool((attempt // 2) % 2)
            branch = 1 if attempt < 4 else min(attempt // 4 + 2, 6)
            budget = [200 * (2 ** min(attempt // 4, 12))]
            for i in range(N):
                roster[i][:] = ['R'] * D
            used = [0] * N
            streak = [0] * N
            try:
                if search(0, branch, rng, budget, options(0)):
                    return [row[:] for row in roster]
            except Restart:
                pass
            attempt += 1
    except SearchTimeout:
        return None

    return None


# ---------------------------------------------------------------------------
# Part B: minimise the soft cost by stochastic hill climbing.
#
# The soft cost only depends on each nurse's per-type counts:
#   cost = sum_i 3*(cM_i^2 + cA_i^2 + cE_i^2) - (cM_i + cA_i + cE_i)^2
# where a B counts once towards mornings (cM) and once towards afternoons (cA).
#
# The neighbourhood is a *same-day swap*: exchange the shifts of two nurses on
# one day. This keeps every day's per-type counts identical, so the exact daily
# demand (H4), the general-day no-B rule and the surgical-day B rule (H7) are
# preserved for free. Only the per-nurse constraints (H1, H2, H3, H5, H6, H8,
# H9) can be affected, and those are checked incrementally on the two touched
# cells before a swap is accepted.
# ---------------------------------------------------------------------------

MORN = {'M', 'B'}          # shifts that count as a morning for H2 / H3
REST_OK = {'R', 'E'}       # shifts allowed to follow a B (H6)
# Per-shift contribution to (mornings, afternoons, evenings).
CONTRIB = {'M': (1, 0, 0), 'A': (0, 1, 0), 'E': (0, 0, 1),
           'B': (1, 1, 0), 'R': (0, 0, 0)}
# Shift units towards the K budget (H8): a B is worth two.
UNIT = {'M': 1, 'A': 1, 'E': 1, 'B': 2, 'R': 0}


def cost_of(cm, ca, ce):
    """Per-nurse soft cost given morning/afternoon/evening counts."""
    return 3 * (cm * cm + ca * ca + ce * ce) - (cm + ca + ce) ** 2


def place_ok(prev, v, nxt):
    """Do H2/H3/H6 hold for a cell valued v with neighbours prev and nxt?

    Out-of-range neighbours are passed as 'R', which constrains nothing.
    """
    if v in MORN:
        # H2: a morning may not touch another morning on either side.
        if prev in MORN or nxt in MORN:
            return False
        # H3: a morning may not follow an evening.
        if prev == 'E':
            return False
    elif v == 'E':
        # H3: an evening may not be followed by a morning.
        if nxt in MORN:
            return False
    # H6: a B may only be followed by R or E, and only R or E may follow a B.
    if v == 'B' and nxt not in REST_OK:
        return False
    if prev == 'B' and v not in REST_OK:
        return False
    return True


def lower_bound(N, D, m, a, e, K):
    """An admissible lower bound on the soft cost of any valid roster.

    The soft cost equals sum_i (cM-cA)^2 + (cA-cE)^2 + (cM-cE)^2, and the column
    totals are pinned by H4 no matter how the roster is built: there are always
    TM = m*D mornings, TA = a*D afternoons and TE = e*D evenings in total (a B
    is one of each). For integers with a fixed sum the sum of squares is least
    when they are spread as evenly as possible, which bounds each of the three
    pairwise terms from below. When K < 3 there is a second bound: no nurse can
    reach a balanced (k,k,k) with k>0, so every working nurse costs at least 2
    and at least ceil(U/K) nurses must work. The tighter (larger) bound wins.

    Because it is a true lower bound, a roster whose cost equals it is provably
    optimal, so the search can stop the moment it gets there.
    """
    if N <= 0:
        return 0
    TM, TA, TE = m * D, a * D, e * D

    def even_sq(diff):
        s = diff if diff >= 0 else -diff
        b, r = divmod(s, N)
        return (N - r) * b * b + r * (b + 1) * (b + 1)

    lb = even_sq(TM - TA) + even_sq(TA - TE) + even_sq(TM - TE)

    if 0 < K < 3:
        units = TM + TA + TE
        workers = -(-units // K)          # ceil(units / K)
        kb = 2 * workers
        if kb > lb:
            lb = kb
    return lb


def hill_climb(roster, N, D, Ns, K, leaves, deadline, lb=0, seed=0xC0FFEE):
    """Improve a valid roster in place; return the best roster found.

    Stochastic hill climbing over same-day swaps. Each step picks a nurse with a
    tournament biased towards the most imbalanced one (that is where a swap can
    remove the most cost), then greedily takes the best cost-reducing swap for
    that nurse on one of its days. Plateaus are crossed with occasional
    equal-cost moves, and when the search stalls it kicks back to the best
    roster and perturbs it a little (an iterated-local-search restart).

    It stops early the instant the cost reaches the admissible lower bound lb
    (provably optimal), or after a long, well-diversified spell with no
    improvement; otherwise it runs to the deadline. Runtime is only the Part B
    tie-break, so stopping short of the deadline is only ever done when staying
    would almost certainly not lower the (primary) cost.
    """
    if N == 0 or D == 0:
        return roster
    import random
    rng = random.Random(seed)
    randrange = rng.randrange
    random_ = rng.random

    Dm1 = D - 1
    leave = [[leaves[i * D + j] == 'L' for j in range(D)] for i in range(N)]

    # Per-nurse type counts, kept in sync with the roster.
    cM = [0] * N
    cA = [0] * N
    cE = [0] * N
    for i in range(N):
        row = roster[i]
        for j in range(D):
            s = row[j]
            if s == 'M':
                cM[i] += 1
            elif s == 'A':
                cA[i] += 1
            elif s == 'E':
                cE[i] += 1
            elif s == 'B':
                cM[i] += 1
                cA[i] += 1

    # Nurses that may be swapped on a given day, and the days each nurse is free
    # to be swapped on (leave cells are pinned to R and never touched).
    day_nurses = [[i for i in range(N) if not leave[i][j]] for j in range(D)]
    nurse_days = [[j for j in range(D) if not leave[i][j]] for i in range(N)]

    def h5_ok(i, j, v):
        """H5 for nurse i if day j is set to the working shift v.

        Only every 6-day window that contains j can change, and only when a
        rest is being removed, so callers invoke this only for R -> working.
        """
        lo = j - 5
        if lo < 0:
            lo = 0
        hi = j
        top = D - 6
        if hi > top:
            hi = top
        row = roster[i]
        for s in range(lo, hi + 1):
            rested = False
            for d in range(s, s + 6):
                if (v if d == j else row[d]) == 'R':
                    rested = True
                    break
            if not rested:
                return False
        return True

    def eval_swap(i1, i2, j):
        """Cost change of swapping (i1, j) with (i2, j), or None if illegal."""
        v1 = roster[i1][j]
        v2 = roster[i2][j]
        if v1 == v2:
            return None
        if leave[i1][j] or leave[i2][j]:
            return None
        # H1: only a surgical nurse may hold a B.
        if v2 == 'B' and i1 >= Ns:
            return None
        if v1 == 'B' and i2 >= Ns:
            return None
        # H2 / H3 / H6 on both touched cells (neighbours are unchanged).
        prev1 = roster[i1][j - 1] if j > 0 else 'R'
        next1 = roster[i1][j + 1] if j < Dm1 else 'R'
        if not place_ok(prev1, v2, next1):
            return None
        prev2 = roster[i2][j - 1] if j > 0 else 'R'
        next2 = roster[i2][j + 1] if j < Dm1 else 'R'
        if not place_ok(prev2, v1, next2):
            return None
        # H8: neither nurse may exceed the K shift budget.
        u1 = UNIT[v1]
        u2 = UNIT[v2]
        if cM[i1] + cA[i1] + cE[i1] - u1 + u2 > K:
            return None
        if cM[i2] + cA[i2] + cE[i2] - u2 + u1 > K:
            return None
        # H5: only the nurse gaining work where it used to rest can break it.
        if v1 == 'R':
            if not h5_ok(i1, j, v2):
                return None
        elif v2 == 'R':
            if not h5_ok(i2, j, v1):
                return None
        # Cost delta: only i1 and i2 change.
        c1m, c1a, c1e = CONTRIB[v1]
        c2m, c2a, c2e = CONTRIB[v2]
        d1 = (cost_of(cM[i1] - c1m + c2m, cA[i1] - c1a + c2a, cE[i1] - c1e + c2e)
              - cost_of(cM[i1], cA[i1], cE[i1]))
        d2 = (cost_of(cM[i2] - c2m + c1m, cA[i2] - c2a + c1a, cE[i2] - c2e + c1e)
              - cost_of(cM[i2], cA[i2], cE[i2]))
        return d1 + d2

    def do_swap(i1, i2, j):
        v1 = roster[i1][j]
        v2 = roster[i2][j]
        roster[i1][j] = v2
        roster[i2][j] = v1
        c1m, c1a, c1e = CONTRIB[v1]
        c2m, c2a, c2e = CONTRIB[v2]
        cM[i1] += c2m - c1m
        cA[i1] += c2a - c1a
        cE[i1] += c2e - c1e
        cM[i2] += c1m - c2m
        cA[i2] += c1a - c2a
        cE[i2] += c1e - c2e

    cur = sum(cost_of(cM[i], cA[i], cE[i]) for i in range(N))
    best = cur
    best_roster = [row[:] for row in roster]
    best_cM = cM[:]
    best_cA = cA[:]
    best_cE = cE[:]

    # The cost can never drop below an admissible lower bound, so reaching it
    # proves optimality and there is nothing left to gain by searching. A bound
    # above the current cost would be a bug, so in that case ignore it.
    if lb > best:
        lb = 0

    now = time.perf_counter()
    if best <= lb or now >= deadline:
        return best_roster

    # Only nurses with at least one non-leave day can take part in a swap.
    active = [i for i in range(N) if nurse_days[i]]
    if len(active) < 2:
        return best_roster
    na = len(active)

    P_SIDE = 0.25                       # chance of taking an equal-cost move
    KICK_AFTER = max(120, 10 * N)       # stalled steps before a perturbation
    TOURN = 3                           # how hard to bias i1 towards imbalance
    KICK_STOP = 40                      # idle kicks required before giving up
    # Only abandon the deadline after a long, well-diversified dry spell: cost
    # is primary and runtime is a mere tie-break, so this stays conservative.
    # Lower the 0.4 to reclaim more runtime, raise it to protect cost harder.
    stall_limit = max(2.0, 0.4 * (deadline - START))
    last_improve = now
    kicks_idle = 0
    fails = 0
    counter = 0

    while True:
        counter += 1
        if counter % 128 == 0:
            now = time.perf_counter()
            if now > deadline:
                break
            if now - last_improve > stall_limit and kicks_idle >= KICK_STOP:
                break

        # Pick the nurse to rebalance with a tournament biased towards the most
        # imbalanced nurse, since that is where a swap can shed the most cost.
        i1 = active[randrange(na)]
        f1 = cost_of(cM[i1], cA[i1], cE[i1])
        for _ in range(TOURN - 1):
            c = active[randrange(na)]
            fc = cost_of(cM[c], cA[c], cE[c])
            if fc > f1:
                i1, f1 = c, fc

        djs = nurse_days[i1]
        j = djs[randrange(len(djs))]
        pool = day_nurses[j]
        if len(pool) < 2:
            fails += 1
            continue

        # Greedy: the most cost-reducing feasible swap for i1 on this day.
        best_d = 0
        best_i2 = -1
        side_i2 = -1
        for i2 in pool:
            if i2 == i1:
                continue
            d = eval_swap(i1, i2, j)
            if d is None:
                continue
            if d < best_d:
                best_d = d
                best_i2 = i2
            elif d == 0 and side_i2 < 0:
                side_i2 = i2

        if best_i2 >= 0:
            do_swap(i1, best_i2, j)
            cur += best_d
            fails = 0
            if cur < best:
                best = cur
                for i in range(N):
                    best_roster[i][:] = roster[i]
                best_cM[:] = cM
                best_cA[:] = cA
                best_cE[:] = cE
                last_improve = time.perf_counter()
                kicks_idle = 0
                if best <= lb:
                    break
        elif side_i2 >= 0 and random_() < P_SIDE:
            do_swap(i1, side_i2, j)
            fails += 1
        else:
            fails += 1

        if fails >= KICK_AFTER:
            # Iterated local search: return to the best roster and perturb it
            # with a few random legal swaps before descending again.
            for i in range(N):
                roster[i][:] = best_roster[i]
            cM[:] = best_cM
            cA[:] = best_cA
            cE[:] = best_cE
            cur = best
            kicks = 3 + randrange(5)
            done = 0
            tries = 0
            while done < kicks and tries < 40:
                tries += 1
                jj = randrange(D)
                pl = day_nurses[jj]
                if len(pl) < 2:
                    continue
                a1 = pl[randrange(len(pl))]
                a2 = pl[randrange(len(pl))]
                if a1 == a2:
                    continue
                d = eval_swap(a1, a2, jj)
                if d is None:
                    continue
                do_swap(a1, a2, jj)
                cur += d
                done += 1
            fails = 0
            kicks_idle += 1

    return best_roster


SAFE = set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-')


def dump_json(res, output_file):
    """Write the roster as JSON without importing the json module."""
    plain = all(
        isinstance(k, str) and isinstance(v, str)
        and not (set(k) - SAFE) and not (set(v) - SAFE)
        for k, v in res.items())

    with open(output_file, 'w') as f:
        if not plain:
            import json
            json.dump(res, f, indent=4)
            return
        if not res:
            f.write('{}')
            return
        f.write('{\n')
        f.write(',\n'.join('    "%s": "%s"' % pair for pair in res.items()))
        f.write('\n}')


if __name__ == '__main__':
    N, D, Ns, Ng, m, a, e, T, days, max_shifts, leaves = parse_input(sys.argv[1])
    output_file = sys.argv[2]

    # Hold back a slice of T so the JSON is always written before the budget
    # runs out. The reserve is generous: even the largest roster (N*D <= 1500
    # short keys) is written in a few milliseconds, and the deadline is checked
    # often inside the search, so overrunning it is not a risk.
    deadline = START + T - min(1.0, max(0.3, 0.02 * T))

    try:
        roster = solve(N, D, Ns, Ng, m, a, e, T, days, max_shifts, leaves,
                       deadline)
    except Exception:
        roster = None

    if roster:
        # Keep the untouched, already-valid Part A roster as a guaranteed
        # fallback. Optimisation only ever swaps within a day and re-checks the
        # per-nurse constraints, so it can only return an equally-valid roster
        # of no-higher cost; but if anything unexpected goes wrong we still ship
        # this correct (if unoptimised) roster rather than fail.
        backup = [row[:] for row in roster]
        lb = lower_bound(N, D, m, a, e, max_shifts)
        try:
            roster = hill_climb(roster, N, D, Ns, max_shifts, leaves, deadline,
                                lb=lb)
        except Exception:
            roster = backup
        if not roster:
            roster = backup
        res = {"N%d_%d" % (i, j): roster[i][j]
               for i in range(N) for j in range(D)}
    else:
        res = {}

    dump_json(res, output_file)
