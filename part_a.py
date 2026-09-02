import sys
import time

# csv, random and collections are deliberately not imported at module scope.
# Each run of this program solves one instance, so interpreter start up
# dominates the wall clock over a whole test suite: importing csv costs more
# than the search does on a typical instance, because it pulls in re, enum
# and functools behind it. random is imported only if the search gets as far
# as a randomised restart, and csv only if the input is not the flat two line
# file this assignment specifies.

# Wall clock starts when the program is loaded, so reading the input counts
# against the budget T just like the search does.
START = time.perf_counter()

# Shift bits, so a nurse's legal shifts for a day fit in one integer.
M_BIT, A_BIT, E_BIT, B_BIT, R_BIT = 1, 2, 4, 8, 16
BIT = {'M': M_BIT, 'A': A_BIT, 'E': E_BIT, 'B': B_BIT, 'R': R_BIT}
ALL_BITS = M_BIT | A_BIT | E_BIT | B_BIT | R_BIT
# Roles in the order the day's demand tuple uses: B, M, A, E.
ROLE_BIT = (B_BIT, M_BIT, A_BIT, E_BIT)

# H2, H3 and H6 are binary constraints between a nurse's consecutive days, so
# each nurse's row is a chain of variables and arc consistency applies to it
# directly. FWD[v] is the set of values allowed on the next day when today
# holds v; BWD[v] is the set allowed on the previous day. Read off the rules:
#   H2  a morning (M or B) may not follow a morning
#   H3  a morning may not follow an evening
#   H6  a B may only be followed by R or E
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

# How many days ahead the search re-runs AC-3 after committing a day. The
# static pass before the search always covers the whole horizon; this bounds
# only the per-node cost. 0 disables the in-search propagation.
AC3_HORIZON = 8


class SearchTimeout(Exception):
    # Raised to unwind the search when the budget T runs out.
    pass


class Restart(Exception):
    # Raised when an attempt has backtracked more than its budget allows. The
    # greedy is re-run from day 0 with fresh randomisation instead.
    pass


def read_row(input_csv):
    """The instance as a dict of column name to raw string.

    The file is a header line and one data line with no quoting, so a split
    on commas reads it exactly. Anything that does not match that shape is
    handed to the csv module instead - correct first, fast on the shape every
    instance in this assignment actually has.
    """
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


def solve(N, D, Ns, Ng, m, a, e, T, days, max_shifts, leaves):
    """Greedy day-by-day construction, with backtracking over whole days.

    A day is the unit of choice. For day j the greedy picks a full crew in one
    step - it fills the scarcest role first and, within a role, spends the
    least flexible nurses before the most flexible ones. Backtracking then
    works over days rather than over individual cells, so the tree is D deep
    instead of N*D deep. Restarts with randomised tie-breaking supply the
    diversity that a single greedy pass cannot.
    """
    # Keep a little of T back so there is always time to write the JSON out.
    deadline = START + T - min(1.0, max(0.2, 0.02 * T))

    leave = [[leaves[i * D + j] == 'L' for j in range(D)] for i in range(N)]

    # ---- static feasibility -------------------------------------------------
    # A day needs m + a + e shift units. A 'B' pays two of them (one morning,
    # one afternoon) with a single nurse, so it is the only way a day can be
    # covered by fewer than m + a + e nurses.
    for j in range(D):
        free_today = sum(1 for i in range(N) if not leave[i][j])
        surgical_today = sum(1 for i in range(Ns) if not leave[i][j])
        if days[j] == 'S':
            # H7 in the strict reading of the statement: an 'S' day must carry
            # a B, and a B occupies one morning and one afternoon slot.
            if surgical_today == 0 or m == 0 or a == 0 or max_shifts < 2:
                return {}
            if free_today < m + a + e - min(m, a):
                return {}
        elif free_today < m + a + e:
            return {}

    # nonleave[i][j]: working days still available to nurse i from day j on.
    # surg_left[i][j]: the same restricted to 'S' days, where a surgical nurse
    # can spend two shift units in one day.
    nonleave = [[0] * (D + 1) for _ in range(N)]
    surg_left = [[0] * (D + 1) for _ in range(N)]
    for i in range(N):
        for j in range(D - 1, -1, -1):
            free_day = 0 if leave[i][j] else 1
            nonleave[i][j] = nonleave[i][j + 1] + free_day
            surg_left[i][j] = surg_left[i][j + 1] + (
                free_day if (i < Ns and days[j] == 'S') else 0)

    # work_cap[j]: the most days any nurse can work from day j on. H5 puts at
    # least one rest in every six consecutive days, so a stretch of L days
    # splits into L // 6 disjoint six day blocks that each cost a rest. Without
    # this the capacity bound below believes a nurse is available every day.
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

    # ---- arc consistency ----------------------------------------------------
    # Domains are per cell (nurse, day) and hold bit masks over M/A/E/B/R.
    # Note that R supports every neighbour in both directions, so a domain
    # still holding R propagates nothing: AC-3 only bites once something has
    # forced R out. H7 is what does that - on a surgical day with a single
    # possible carrier for the B, that cell collapses to {B}, and the chain
    # then squeezes the days on either side of it.

    def revise(dom, i, j, d, table):
        """Drop values at (i, j) with no support in the neighbour at j + d.

        Returns 1 if the domain shrank, -1 if it was wiped out, 0 otherwise.
        """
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
        """Enforce arc consistency on the chains over days [start, stop).

        With seeds given, only the arcs pointing at those cells are queued:
        the domains are assumed arc consistent apart from the seeded changes,
        which is what makes the in-search re-runs affordable.
        """
        # A plain list walked with a head index rather than a deque: the order
        # is still first in first out, and AC-3 terminates because a domain
        # can only shrink as many times as it has values.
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
                return False  # empty domain, nothing here can be extended
            if outcome:
                # This domain lost a value, so re-enforce the arcs coming in.
                if j - 1 >= start:
                    queue.append((i, j - 1, 1))
                if j + 1 < stop:
                    queue.append((i, j + 1, -1))
        return True

    def propagate(dom, start, stop, seeds=None):
        """AC-3 to a fixpoint, interleaved with the H7 cardinality rule."""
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
                    return False  # H7 has no carrier left for this day
                if count == 1 and dom[carrier][j] != B_BIT:
                    # Only one nurse can still take this day's B, so they must.
                    dom[carrier][j] = B_BIT
                    forced.append((carrier, j))
            if not forced:
                return True
            # A forced B removes R, which is exactly what lets the chain move.
            if not ac3(dom, start, stop, forced):
                return False

    # Static domains from the unary constraints: H9 leaves, H1 (only surgical
    # nurses take B) and H4 (no B on a general day).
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
        return {}

    roster = [['R'] * D for _ in range(N)]
    used = [0] * N        # shift units spent, a B counting as two (H8)
    streak = [0] * N      # consecutive working days ending yesterday (H5)

    # How the greedy spends the K budget, flipped between restarts. -1 picks
    # the nurse with the most budget left, spreading the work; +1 picks the
    # one with the least left that still fits. Spreading suits a roomy
    # instance, but when total demand nearly equals total capacity every nurse
    # has to be filled to the brim and the tight fit is the one that works.
    fit = [-1]

    # Whether to keep surgical nurses out of ordinary roles, also flipped
    # between restarts. Only a surgical nurse can take a B, and a B costs two
    # units of their K, so on an instance with many surgical days the B shifts
    # can consume nearly all the surgical budget. Spending any of it on an M,
    # A or E that a general nurse could have covered then makes a later
    # surgical day impossible to staff.
    reserve = [False]

    def options(j, dom=None):
        """Legal shifts for each nurse on day j, as a bit mask.

        dom supplies the arc consistent domains to intersect with; it defaults
        to the static ones computed before the search.
        """
        if dom is None:
            dom = static_dom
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
            opts[i] = mask & dom[i][j]
        return opts

    def lookahead(start):
        """Re-propagate days start onward from the state after day start - 1.

        Returns the refined domains, or None when a domain is wiped out and
        the day just committed therefore cannot lead anywhere.
        """
        stop = min(D, start + AC3_HORIZON)
        if stop <= start:
            return static_dom

        dom = [row[:] for row in static_dom]
        seeds = []
        for i in range(N):
            row = dom[i]
            budget = max_shifts - used[i]
            if budget <= 0:
                # H8 is spent, so every day left for this nurse is a rest.
                for y in range(start, stop):
                    if row[y] != R_BIT:
                        row[y] = R_BIT
                        seeds.append((i, y))
            elif budget == 1:
                # A B costs two units at once, so it no longer fits anywhere.
                for y in range(start, stop):
                    if row[y] & B_BIT:
                        row[y] &= ~B_BIT
                        if not row[y]:
                            return None
                        seeds.append((i, y))
            if streak[i] >= 5 and row[start] != R_BIT:
                row[start] = R_BIT     # H5 forces a rest after five worked days
                seeds.append((i, start))
            # The committed day constrains the first open one through H2/H3/H6.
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
        """Greedily pick a full crew for day j, or None if it cannot be filled.

        nb is how many B shifts to use. Roles are filled scarcest first (MRV),
        with ties going to the role that contends with the other unfilled roles
        over the most nurses (degree heuristic).
        """
        need = {'B': nb, 'M': m - nb, 'A': a - nb, 'E': e}
        if need['M'] < 0 or need['A'] < 0:
            return None

        column = ['R'] * N
        taken = [False] * N
        pending = [s for s in ('B', 'M', 'A', 'E') if need[s] > 0]

        while pending:
            # MRV: the role with the least slack between supply and demand goes
            # first, so a role that barely has enough eligible nurses claims
            # them before a roomier role takes them away.
            #
            # Degree heuristic as the tie-break: among roles that are equally
            # tight, prefer the one whose eligible nurses are most contested by
            # the roles still unfilled. Its degree is the number of (nurse,
            # other pending role) pairs it competes over - exactly the count of
            # constraints it imposes on the remaining unassigned roles. Filling
            # it first shrinks their pools the most, so a conflict surfaces now
            # rather than after the roomier roles have spent the shared nurses.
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

            # Spend the least flexible nurses first and keep the versatile ones
            # for the roles still to be filled; among equals, prefer whoever has
            # the most of the K budget left and the shortest run of work days.
            still_needed = 0
            for shift in pending:
                if shift != target:
                    still_needed |= BIT[shift]

            hold_back = reserve[0] and target != 'B' and s_left[j] > 0

            def rank(i):
                # A surgical nurse put into an ordinary role spends budget that
                # only they can spend on a B. Worse, a B needs two units at
                # once: taking a single unit from a nurse holding an even
                # budget destroys a whole pair, while taking one from an odd
                # budget costs nothing that a B could have used.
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
        # More B shifts cover the same day with fewer nurses, so when the day is
        # tight the extra B is what makes it fit.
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
        """Can the days from j on still be paid for out of the K budgets?

        Each nurse can spend at most one unit per day they actually work, or
        two on an 'S' day where a surgical nurse may take a B. The days they
        can work are bounded by their leaves and by H5 through work_cap. Both
        sides are counted in shift units, so the comparison is a sound
        relaxation: falling short here proves there is no roster.
        """
        supply = 0
        for i in range(N):
            workable = nonleave[i][j]
            if work_cap[j] < workable:
                workable = work_cap[j]
            # A B is worth a second unit, but only on an 'S' day actually worked.
            extra = surg_left[i][j]
            if workable < extra:
                extra = workable
            supply += min(max_shifts - used[i], workable + extra)
            if supply >= units_left[j]:
                return True
        return supply >= units_left[j]

    def enough_b_capacity(j):
        """Are there still enough spare pairs of K budget to cover the B shifts?

        Every remaining surgical day needs its own B, and a B costs two units
        from a single surgical nurse. Counting single units, as
        enough_capacity does, happily walks into a run of surgical days where
        every nurse has one unit left and nobody can afford the pair.
        """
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
            # reach, so the search fixes this day instead of discovering the
            # dead end a day later with nothing left to change. A domain wiped
            # out by AC-3 anywhere in the horizon condemns it just as surely.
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

    # ---- greedy first, then randomised restarts ----------------------------
    # Attempt 0 is the plain greedy: one crew per day, no branching, so it
    # either walks straight to a roster or fails almost immediately. Later
    # attempts randomise the tie-breaks and widen the branching, and each is
    # allowed twice the backtracks of the one before.
    # The bounds above never ran before the first day was committed, so an
    # instance that is short of capacity outright used to be rediscovered by
    # every restart in turn until the deadline. Check it once, up front.
    if not enough_capacity(0) or not enough_b_capacity(0):
        return {}

    attempt = 0
    try:
        while time.perf_counter() < deadline:
            # The first four attempts are the deterministic greedies, one per
            # combination of the two strategy switches; everything after that
            # randomises the tie-breaks on top of the same rotation.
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
        # A partial roster breaks the hard constraints, so it is worth nothing
        # here. An empty result is the only valid answer we can still give.
        return {}

    return {}


SAFE = set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-')


def dump_json(res, output_file):
    """Write the roster as JSON without importing the json module.

    Keys look like N3_12 and values are single shift letters, so nothing here
    needs escaping and the text can be assembled directly. Importing json to
    write it costs more than solving a typical instance does, because json
    pulls in re, enum and functools. Anything outside that alphabet falls back
    to the real encoder rather than risk emitting a malformed file.
    """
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

    # Whatever goes wrong, a well formed JSON file still has to reach the disk:
    # an empty roster scores nothing, but a missing file cannot even be read.
    try:
        res = solve(N, D, Ns, Ng, m, a, e, T, days, max_shifts, leaves)
    except Exception:
        res = {}

    dump_json(res, output_file)
