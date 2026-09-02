import sys 
import csv
import time

# Wall clock starts when the program is loaded, so reading the input counts
# against the budget T just like the search does.
START = time.perf_counter()

class SearchTimeout(Exception):
    # Raised to unwind the search when the budget T runs out. None already means
    # "this branch failed", so a timeout needs a signal of its own.
    pass

def parse_input(input_csv):
    with open(input_csv, 'r') as f:
        reader = csv.DictReader(f)
        row = next(reader)
        print(row)
    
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

def assignShift(roster, daily_cnts, shift_cnts, b_capable, free_cnt, can_work, domains, Ns, i, j, shift):
    roster[i][j] = shift
    daily_cnts[j][shift] += 1

    if shift != 'R':
        shift_cnts[i] += 1
    if shift == 'B':
        shift_cnts[i] += 1

    # The cell is no longer a candidate to carry day j's mandatory 'B'.
    if i < Ns and 'B' in domains[i][j]:
        b_capable[j] -= 1
    if can_work[i][j]:
        free_cnt[j] -= 1

def unAssignShift(roster, daily_cnts, shift_cnts, b_capable, free_cnt, can_work, domains, Ns, i, j, shift):
    roster[i][j] = None
    daily_cnts[j][shift] -= 1

    if shift != 'R':
        shift_cnts[i] -= 1
    if shift == 'B':
        shift_cnts[i] -= 1

    if i < Ns and 'B' in domains[i][j]:
        b_capable[j] += 1
    if can_work[i][j]:
        free_cnt[j] += 1

def isValid(roster, domains, daily_cnts, shift_cnts, b_capable, free_cnt, can_work, i, j, shift, max_shifts, m, a, e, N, D, days, Ns):
    # H8: Check K-limit (max_shifts per nurse)
    cost = 0
    if shift != 'R':
        cost = 2 if shift == 'B' else 1
    if shift_cnts[i] + cost > max_shifts:
        return False

    # H4: Check daily shift limits (taking into account that 'B' covers both 1 'M' and 1 'A')
    curr_M = daily_cnts[j]['M'] + daily_cnts[j]['B']
    curr_A = daily_cnts[j]['A'] + daily_cnts[j]['B']
    curr_E = daily_cnts[j]['E']

    if shift == 'M' and curr_M + 1 > m:
        return False
    if shift == 'A' and curr_A + 1 > a:
        return False
    if shift == 'E' and curr_E + 1 > e:
        return False
    if shift == 'B' and (curr_M + 1 > m or curr_A + 1 > a):
        return False

    # Check previous day (j - 1) constraints if j > 0
    if j > 0 and roster[i][j - 1] is not None:
        prev = roster[i][j - 1]
        # H2: No morning shift ('M', 'B') followed by another morning shift ('M', 'B')
        if shift in {'M', 'B'} and prev in {'M', 'B'}:
            return False
        # H3: An evening ('E') may not be followed by a morning shift ('M', 'B')
        if shift in {'M', 'B'} and prev == 'E':
            return False
        # H6: A B shift may only be followed by R or E
        if prev == 'B' and shift not in {'R', 'E'}:
            return False

    # Check next day (j + 1) constraints if j + 1 < D and already assigned
    if j + 1 < D and roster[i][j + 1] is not None:
        nxt = roster[i][j + 1]
        if shift in {'M', 'B'} and nxt in {'M', 'B'}:
            return False
        if shift == 'E' and nxt in {'M', 'B'}:
            return False
        if shift == 'B' and nxt not in {'R', 'E'}:
            return False

    # H5: Rolling 6-Day window (Every window of 6 consecutive days must contain at least one rest 'R')
    if shift != 'R':
        # Only the run of working days through day j can grow here, so walk out
        # from j instead of rebuilding every window that covers it. A six day
        # window with no rest fits inside that run exactly when it reaches 6.
        row = roster[i]
        run = 1
        d = j - 1
        while d >= 0 and row[d] is not None and row[d] != 'R':
            run += 1
            if run >= 6:
                return False
            d -= 1
        d = j + 1
        while d < D and row[d] is not None and row[d] != 'R':
            run += 1
            if run >= 6:
                return False
            d += 1

    # Day-j state as it would stand after this assignment.
    new_M = curr_M + (1 if shift in {'M', 'B'} else 0)
    new_A = curr_A + (1 if shift in {'A', 'B'} else 0)
    new_E = curr_E + (1 if shift == 'E' else 0)
    b_left = b_capable[j] - (1 if (i < Ns and 'B' in domains[i][j]) else 0)

    # H7 lookahead: a surgical day must still be able to receive a 'B'.
    # Reject as soon as this assignment makes that impossible, rather than
    # waiting until every cell is filled.
    if days[j] == 'S' and daily_cnts[j]['B'] == 0 and shift != 'B':
        # 'B' consumes one morning and one afternoon slot, so both must remain.
        if new_M >= m or new_A >= a:
            return False
        # Some unassigned surgical nurse must still have 'B' available.
        if b_left == 0:
            return False

    # H4 lookahead: H4 is an exact cover, so the cells still free on day j must
    # be enough to close the outstanding M/A/E deficit. Without this the search
    # fills the whole grid before noticing a day was left understaffed.
    need_M = m - new_M
    need_A = a - new_A
    need_E = e - new_E
    # One 'B' covers a morning and an afternoon at the cost of a single cell,
    # so it is the cheapest way to absorb both deficits when still available.
    if b_left > 0:
        min_cells = max(need_M, need_A) + need_E
    else:
        min_cells = need_M + need_A + need_E
    if free_cnt[j] - (1 if can_work[i][j] else 0) < min_cells:
        return False

    return True

def getValidShifts(roster, domains, daily_cnts, shift_cnts, b_capable, free_cnt, can_work, i, j, max_shifts, m, a, e, N, D, days, Ns):
    return [shift for shift in domains[i][j]
            if isValid(roster, domains, daily_cnts, shift_cnts, b_capable, free_cnt, can_work, i, j, shift, max_shifts, m, a, e, N, D, days, Ns)]

def refreshValidCnts(valid_cnt, roster, domains, daily_cnts, shift_cnts, b_capable, free_cnt, can_work, i, j, shift, max_shifts, m, a, e, N, D, days, Ns):
    # isValid reads only nurse i's row (shift_cnts, adjacency, the H5 window) and
    # day j's column (daily_cnts, b_capable, free_cnt), so assigning (i, j) can
    # only change the counts of that row and that column. Everything else stands.
    if shift == 'R':
        # A rest is inert for the rest of the row: it leaves shift_cnts alone, an
        # 'R' neighbour fails none of H2/H3/H6, and the H5 walk already stopped at
        # the unassigned cell exactly as it stops at a rest. So no other cell in
        # this row can have changed and only day j's column needs rechecking.
        if not can_work[i][j]:
            # A leave cell only ever holds 'R'. It is not counted in free_cnt and
            # never carried a 'B', so this assignment moved nothing at all.
            return
    else:
        for y in range(D):
            if roster[i][y] is None:
                valid_cnt[i][y] = len(getValidShifts(roster, domains, daily_cnts, shift_cnts, b_capable, free_cnt, can_work, i, y, max_shifts, m, a, e, N, D, days, Ns))

    for x in range(N):
        if roster[x][j] is None:
            valid_cnt[x][j] = len(getValidShifts(roster, domains, daily_cnts, shift_cnts, b_capable, free_cnt, can_work, x, j, max_shifts, m, a, e, N, D, days, Ns))

def getUnAssignedVariable(roster, valid_cnt, N, D):
    # MRV: valid_cnt is kept up to date incrementally, so picking the most
    # constrained cell is a cheap scan instead of a full re-check of the grid.
    # Returns (None, None) once every cell is assigned.
    best_i, best_j, best_cnt = None, None, None
    for i in range(N):
        for j in range(D):
            if roster[i][j] is not None:
                continue
            if best_cnt is None or valid_cnt[i][j] < best_cnt:
                best_i, best_j, best_cnt = i, j, valid_cnt[i][j]
                # 0 leaves nothing to try and 1 is forced, so stop looking
                if best_cnt <= 1:
                    return best_i, best_j

    return best_i, best_j

def getOrderedDomain(valid_shifts, daily_cnts, j, m, a, e, days):
    # LCV: H4 is an exact cover, so rank a value by how much of day j's
    # outstanding requirement it closes, and break ties by how much of the
    # K budget it costs. isValid has already dropped anything that overshoots.
    need_M = m - (daily_cnts[j]['M'] + daily_cnts[j]['B'])
    need_A = a - (daily_cnts[j]['A'] + daily_cnts[j]['B'])
    need_E = e - daily_cnts[j]['E']
    need = {'M': need_M, 'A': need_A, 'E': need_E}
    needs_b = days[j] == 'S' and daily_cnts[j]['B'] == 0
    priority = {'B': 0, 'M': 1, 'A': 2, 'E': 3, 'R': 4}

    def rank(shift):
        if shift == 'B':
            # 'B' closes a morning and an afternoon with one cell, so it is the
            # cheapest cover when the day still needs both. It costs two shifts
            # of the K budget though, hence the higher tie-break.
            covers = (1 if need_M > 0 else 0) + (1 if need_A > 0 else 0)
            return (0 if needs_b else -covers, 2, priority[shift])
        if shift == 'R':
            # Rest closes nothing, so it goes last unless the day is already full
            if need_M <= 0 and need_A <= 0 and need_E <= 0:
                return (0, 0, priority[shift])
            return (1, 0, priority[shift])
        return (-1 if need[shift] > 0 else 1, 1, priority[shift])

    return sorted(valid_shifts, key=rank)

def recurseAndBacktrack(roster, domains, daily_cnts, shift_cnts, b_capable, free_cnt, can_work, valid_cnt, max_shifts, m, a, e, N, D, days, Ns, leaves, deadline):
    # A node costs roughly (N + D) * 5 isValid calls, so one clock read per node
    # is well under a percent of the work and needs no counter to amortise it.
    if time.perf_counter() > deadline:
        raise SearchTimeout()

    i, j = getUnAssignedVariable(roster, valid_cnt, N, D)
    if i is None:
        # Base case: all variables assigned. Verify H4 (exact match) and H7.
        for d_idx in range(D):
            curr_M = daily_cnts[d_idx]['M'] + daily_cnts[d_idx]['B']
            curr_A = daily_cnts[d_idx]['A'] + daily_cnts[d_idx]['B']
            curr_E = daily_cnts[d_idx]['E']
            if curr_M != m or curr_A != a or curr_E != e:
                return None
            
            # H7: Every surgical day has at least one nurse assigned shift 'B'.
            # 'B' is only in the domain of surgical nurses on 'S' days, so the
            # day-level count is enough.
            if days[d_idx] == 'S' and daily_cnts[d_idx]['B'] < 1:
                return None
        return roster  # All variables assigned and valid

    # Forward checking: the most constrained cell has nothing left to try
    if valid_cnt[i][j] == 0:
        return None

    # valid_shifts is built against this exact state, and every trial below
    # restores it, so these values stay valid without re-checking them.
    valid_shifts = getValidShifts(roster, domains, daily_cnts, shift_cnts, b_capable, free_cnt, can_work, i, j, max_shifts, m, a, e, N, D, days, Ns)

    for shift in getOrderedDomain(valid_shifts, daily_cnts, j, m, a, e, days):
        assignShift(roster, daily_cnts, shift_cnts, b_capable, free_cnt, can_work, domains, Ns, i, j, shift)
        refreshValidCnts(valid_cnt, roster, domains, daily_cnts, shift_cnts, b_capable, free_cnt, can_work, i, j, shift, max_shifts, m, a, e, N, D, days, Ns)
        result = recurseAndBacktrack(roster, domains, daily_cnts, shift_cnts, b_capable, free_cnt, can_work, valid_cnt, max_shifts, m, a, e, N, D, days, Ns, leaves, deadline)
        if result is not None:
            return result  # Found a valid assignment
        unAssignShift(roster, daily_cnts, shift_cnts, b_capable, free_cnt, can_work, domains, Ns, i, j, shift)  # Backtrack
        # Deeper levels restore what they touched, so undoing this row and
        # column from the recovered state is enough to rewind valid_cnt.
        refreshValidCnts(valid_cnt, roster, domains, daily_cnts, shift_cnts, b_capable, free_cnt, can_work, i, j, shift, max_shifts, m, a, e, N, D, days, Ns)

    return None  # No valid assignment found

def solve(N, D, Ns, Ng, m, a, e, T, days, max_shifts, leaves):
    # The search recurses once per cell, so a 50 x 30 roster needs 1500 frames
    # against Python's default limit of 1000.
    sys.setrecursionlimit(max(1000, N * D + 1000))

    # Keep a little of T back so there is always time to write the JSON out.
    deadline = START + T - min(1.0, max(0.2, 0.02 * T))

    roster = [[None for _ in range(D)] for _ in range(N)]
    domains = [[{'M', 'A', 'E', 'R', 'B'} for _ in range(D)] for _ in range(N)]

    # 1. Initialize Domains per cell (N x D)
    for i in range(N):
        for j in range(D):
            # H9: Leaves (leaves is length N*D; nurse i's day j is at index i*D + j)
            if leaves[i * D + j] == 'L':
                domains[i][j] = {'R'}
                continue

            # H1: General nurses cannot do 'B'
            if i >= Ns:
                domains[i][j].discard('B')

            # Day type: General days ('G') cannot have 'B'
            if days[j] == 'G':
                domains[i][j].discard('B')

    for j in range(D):
        cnt = sum(1 for nurse_idx in range(N) if leaves[nurse_idx * D + j] != 'L')
        cntS = sum(1 for nurse_idx in range(Ns) if leaves[nurse_idx * D + j] != 'L')

        # H7: 'S' days must have at least one surgical nurse available
        if days[j] == 'S' and (cntS == 0 or cnt < max(m, a) + e):
            return {}
            
        # On 'G' days: need at least m + a + e nurses
        if days[j] == 'G' and cnt < m + a + e:
            return {}
            
        
    daily_cnts = [{'M': 0, 'A': 0, 'E': 0, 'B': 0, 'R': 0} for _ in range(D)]
    shift_cnts = [0 for _ in range(N)]

    # b_capable[j]: unassigned surgical cells on day j that can still take 'B'.
    b_capable = [sum(1 for i in range(Ns) if 'B' in domains[i][j]) for j in range(D)]

    # can_work[i][j]: the cell can hold a working shift (leave cells cannot).
    can_work = [[bool(domains[i][j] - {'R'}) for j in range(D)] for i in range(N)]
    # free_cnt[j]: unassigned cells on day j still able to take a working shift.
    free_cnt = [sum(1 for i in range(N) if can_work[i][j]) for j in range(D)]

    # valid_cnt[i][j]: how many shifts currently pass isValid for that cell.
    valid_cnt = [[0 for _ in range(D)] for _ in range(N)]
    for i in range(N):
        for j in range(D):
            valid_cnt[i][j] = len(getValidShifts(roster, domains, daily_cnts, shift_cnts, b_capable, free_cnt, can_work, i, j, max_shifts, m, a, e, N, D, days, Ns))

    # H7 is unsatisfiable up front if a surgical day has no candidate at all.
    for j in range(D):
        if days[j] == 'S' and b_capable[j] == 0:
            return {}

    # Run the backtracking search
    try:
        res_roster = recurseAndBacktrack(roster, domains, daily_cnts, shift_cnts, b_capable, free_cnt, can_work, valid_cnt, max_shifts, m, a, e, N, D, days, Ns, leaves, deadline)
    except SearchTimeout:
        # A partial roster breaks the hard constraints, so it is worth nothing
        # here. An empty result is the only valid answer we can still give.
        return {}

    if res_roster is None:
        return {}
        
    # Format the valid roster into the required dictionary format
    out_dict = {}
    for i in range(N):
        for j in range(D):
            out_dict[f"N{i}_{j}"] = res_roster[i][j]
            
    return out_dict


if __name__ == '__main__': 
    import json
    N, D, Ns, Ng, m, a, e, T, days, max_shifts, leaves = parse_input(sys.argv[1])
    output_file = sys.argv[2]

    # Whatever goes wrong, a well formed JSON file still has to reach the disk:
    # an empty roster scores nothing, but a missing file cannot even be read.
    try:
        res = solve(N, D, Ns, Ng, m, a, e, T, days, max_shifts, leaves)
    except Exception:
        res = {}

    with open(output_file, 'w') as f:
        json.dump(res, f, indent=4)

