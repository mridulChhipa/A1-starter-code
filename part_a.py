import sys
import time

START = time.perf_counter()

M_BIT, A_BIT, E_BIT, B_BIT = 1, 2, 4, 8
BIT = {'M': M_BIT, 'A': A_BIT, 'E': E_BIT, 'B': B_BIT}


class SearchTimeout(Exception):
    # Raised to unwind the search when the budget T runs out.
    pass

class Restart(Exception):
    # Raised when an attempt exceeds its backtrack budget; the greedy re-runs.
    pass

def read_row(input_csv):
    """The instance as a dict of column name to raw string."""
    with open(input_csv, 'r') as f:
        text = f.read()

    # A header line and one data line with no quoting, so a split reads it.
    lines = [line for line in text.splitlines() if line.strip()]
    if len(lines) >= 2:
        header = [name.strip() for name in lines[0].split(',')]
        values = [value.strip() for value in lines[1].split(',')]
        if len(header) == len(values):
            return dict(zip(header, values))

    # Any other shape goes to the real parser rather than a guess.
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


def solve(N, D, Ns, Ng, m, a, e, T, days, max_shifts, leaves):
    # Keep a little of T back so there is always time to write the JSON out.
    deadline = START + T - min(1.0, max(0.2, 0.02 * T))

    leave = [[leaves[i * D + j] == 'L' for j in range(D)] for i in range(N)]

    # A day needs m + a + e units; a B pays two of them with one nurse.
    for j in range(D):
        free_today = sum(1 for i in range(N) if not leave[i][j])
        surgical_today = sum(1 for i in range(Ns) if not leave[i][j])
        if days[j] == 'S':
            # An S day must carry a B, which occupies a morning and an afternoon.
            if surgical_today == 0 or m == 0 or a == 0 or max_shifts < 2:
                return {}
            if free_today < m + a + e - min(m, a):
                return {}
        elif free_today < m + a + e:
            return {}

    # nonleave[i][j]: working days left to nurse i from day j on.
    # surg_left[i][j]: the same over S days, where a surgical nurse spends two.
    nonleave = [[0] * (D + 1) for _ in range(N)]
    surg_left = [[0] * (D + 1) for _ in range(N)]
    for i in range(N):
        for j in range(D - 1, -1, -1):
            free_day = 0 if leave[i][j] else 1
            nonleave[i][j] = nonleave[i][j + 1] + free_day
            surg_left[i][j] = surg_left[i][j + 1] + (
                free_day if (i < Ns and days[j] == 'S') else 0)

    # work_cap[j]: most days a nurse can work from j on. H5 costs one rest per
    # disjoint six day block, so a stretch of L days allows L - L // 6.
    work_cap = [0] * (D + 1)
    for j in range(D + 1):
        span = D - j
        work_cap[j] = span - span // 6

    # units_left[j]: shift units still owed from day j onward.
    units_left = [0] * (D + 1)
    for j in range(D - 1, -1, -1):
        units_left[j] = units_left[j + 1] + m + a + e

    # s_left[j]: surgical days from j on, i.e. B shifts still to be placed.
    s_left = [0] * (D + 1)
    for j in range(D - 1, -1, -1):
        s_left[j] = s_left[j + 1] + (1 if days[j] == 'S' else 0)

    roster = [['R'] * D for _ in range(N)]
    used = [0] * N        # shift units spent, a B counting as two (H8)
    streak = [0] * N      # consecutive working days ending yesterday (H5)

    # How the greedy spends K, flipped between restarts. -1 spreads the work,
    # +1 packs it tight, which is what fits when demand nearly equals capacity.
    fit = [-1]

    # Whether to keep surgical nurses out of ordinary roles, also flipped
    # between restarts. Only they can take a B, and a B costs two of their K.
    reserve = [False]

    def options(j):
        """Legal shifts for each nurse on day j, as a bit mask."""
        opts = [0] * N
        prev_day = j - 1
        for i in range(N):
            if leave[i][j] or streak[i] >= 5:
                continue  # H9, and H5 forces a rest after five worked days
            budget = max_shifts - used[i]
            if budget <= 0:
                continue  # H8
            prev = roster[i][prev_day] if prev_day >= 0 else 'R'
            mask = E_BIT
            if prev != 'B':
                mask |= A_BIT          # H6: after a B only R or E
            if prev not in ('M', 'B', 'E'):
                mask |= M_BIT          # H2 and H3
                if budget >= 2 and i < Ns and days[j] == 'S':
                    mask |= B_BIT      # H1, H4 (no B on a G day), H8
            opts[i] = mask
        return opts

    def build_day(j, opts, nb, rng):
        """Greedily pick a full crew for day j, or None if it cannot be filled."""
        need = {'B': nb, 'M': m - nb, 'A': a - nb, 'E': e}
        if need['M'] < 0 or need['A'] < 0:
            return None

        column = ['R'] * N
        taken = [False] * N
        pending = [s for s in ('B', 'M', 'A', 'E') if need[s] > 0]

        while pending:
            # MRV: the role with the least slack goes first, so a tight role
            # claims its nurses before a roomier one takes them away.
            # Degree tie-break: among equally tight roles, prefer the one whose
            # nurses the other unfilled roles contest most, so a conflict shows
            # up now rather than after the shared nurses are spent.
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
                # Least slack wins; higher degree breaks the tie.
                key = (slack, -degree)
                if target_key is None or key < target_key:
                    target, target_pool, target_key = shift, pool, key

            # LCV: spend the least flexible nurses and keep the versatile ones
            # for the roles still to be filled.
            still_needed = 0
            for shift in pending:
                if shift != target:
                    still_needed |= BIT[shift]

            hold_back = reserve[0] and target != 'B' and s_left[j] > 0

            def rank(i):
                # A surgical nurse in an ordinary role spends budget only they
                # can spend on a B, and an even budget loses a whole pair.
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
        """Up to `branch` distinct crews for day j, best greedy guess first."""
        low = 1 if days[j] == 'S' else 0
        high = min(m, a, sum(1 for i in range(N) if opts[i] & B_BIT)) \
            if days[j] == 'S' else 0
        if high < low:
            return []

        seen = set()
        out = []
        # More B shifts cover the day with fewer nurses, which is what makes a
        # tight day fit.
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
                    break  # deterministic build, retrying yields the same crew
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
        """Can the days from j on still be paid for out of the K budgets?"""
        supply = 0
        for i in range(N):
            # Workable days are bounded by leaves and by H5 through work_cap.
            workable = nonleave[i][j]
            if work_cap[j] < workable:
                workable = work_cap[j]
            # A B is worth a second unit, but only on an S day actually worked.
            extra = surg_left[i][j]
            if workable < extra:
                extra = workable
            supply += min(max_shifts - used[i], workable + extra)
            if supply >= units_left[j]:
                return True
        # A sound relaxation, so falling short here proves there is no roster.
        return supply >= units_left[j]

    def enough_b_capacity(j):
        """Enough spare pairs of K budget left for the remaining B shifts?"""
        # Counting single units walks into a run of S days where everyone has
        # one unit left and nobody can afford the pair a B needs.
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
            # Forward checking: reject a day whose successor is already out of
            # reach, so this day is fixed now rather than a level deeper.
            nxt = None
            viable = enough_capacity(j + 1) and enough_b_capacity(j + 1)
            if viable and j + 1 < D:
                nxt = options(j + 1)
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

    # ---- greedy first, then randomised restarts ----------------------------
    # These bounds never ran before day 0 was committed, so an instance short
    # of capacity outright was rediscovered by every restart until the deadline.
    if not enough_capacity(0) or not enough_b_capacity(0):
        return {}

    attempt = 0
    try:
        while time.perf_counter() < deadline:
            # Attempts 0-3 are the deterministic greedies, one per combination
            # of the two strategy switches; later ones randomise the tie-breaks,
            # widen the branching and double the backtrack budget.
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
                    return {f"N{i}_{j}": roster[i][j]
                            for i in range(N) for j in range(D)}
            except Restart:
                pass
            attempt += 1
    except SearchTimeout:
        # A partial roster breaks the hard constraints, so it is worth nothing.
        return {}

    return {}


SAFE = set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-')


def dump_json(res, output_file):
    """Write the roster as JSON without importing the json module."""
    # Keys look like N3_12 and values are single letters, so nothing needs
    # escaping; anything outside that alphabet goes to the real encoder.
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

    # A well formed JSON file still has to reach the disk whatever goes wrong:
    # an empty roster scores nothing, a missing file cannot even be read.
    try:
        res = solve(N, D, Ns, Ng, m, a, e, T, days, max_shifts, leaves)
    except Exception:
        res = {}

    dump_json(res, output_file)
