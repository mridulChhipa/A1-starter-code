import sys
import csv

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

def assignShift(roster, daily_cnts, shift_cnts, i, j, shift):
    roster[i][j] = shift
    daily_cnts[j][shift] += 1

    if shift != 'R':
        shift_cnts[i] += 1
    if shift == 'B':
        shift_cnts[i] += 1

def unAssignShift(roster, daily_cnts, shift_cnts, i, j, shift):
    roster[i][j] = None
    daily_cnts[j][shift] -= 1

    if shift != 'R':
        shift_cnts[i] -= 1
    if shift == 'B':
        shift_cnts[i] -= 1

def isValid(roster, daily_cnts, shift_cnts, i, j, shift, max_shifts, m, a, e, N, D):
    # H8: Check K-limit (max_shifts per nurse)
    cost = 0
    if shift != 'R':
        cost = 2 if shift == 'B' else 1
    if shift_cnts[i] + cost > max_shifts:
        return False

    # H4: Check daily shift limits (taking into account that 'B' covers both 1 'M' and 1 'A')
    current_M = daily_cnts[j]['M'] + daily_cnts[j]['B']
    current_A = daily_cnts[j]['A'] + daily_cnts[j]['B']
    current_E = daily_cnts[j]['E']

    if shift == 'M' and current_M + 1 > m:
        return False
    if shift == 'A' and current_A + 1 > a:
        return False
    if shift == 'E' and current_E + 1 > e:
        return False
    if shift == 'B' and (current_M + 1 > m or current_A + 1 > a):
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
        for start_day in range(max(0, j - 5), min(D - 5, j + 1)):
            window = [shift if d == j else roster[i][d] for d in range(start_day, start_day + 6)]
            # If all 6 days in this window are assigned and none of them are 'R', it's invalid
            if all(d_val is not None and d_val != 'R' for d_val in window):
                return False

    return True

def getUnAssignedVariables(roster, domains):
    unassigned = []
    for i in range(len(roster)):
        for j in range(len(roster[0])):
            if roster[i][j] is None:
                unassigned.append((i, j, len(domains[i][j])))

    # Sort by the size of the domain (smallest first)
    unassigned.sort(key=lambda x: x[2])
    return [(i, j) for i, j, _ in unassigned]

def getOrderedDomain(i, j, domains):
    priority = {'B': 0, 'M': 1, 'A': 2, 'E': 3, 'R': 4}
    return sorted(list(domains[i][j]), key=lambda val: priority.get(val, 5))

def recurseAndBacktrack(roster, domains, daily_cnts, shift_cnts, max_shifts, m, a, e, N, D, days, Ns, leaves):
    unassigned_vars = getUnAssignedVariables(roster, domains)
    if not unassigned_vars:
        # Base case: all variables assigned. Verify H4 (exact match) and H7.
        for d_idx in range(D):
            current_M = daily_cnts[d_idx]['M'] + daily_cnts[d_idx]['B']
            current_A = daily_cnts[d_idx]['A'] + daily_cnts[d_idx]['B']
            current_E = daily_cnts[d_idx]['E']
            if current_M != m or current_A != a or current_E != e:
                return None

            # H7: Every surgery-day crew includes at least one surgical nurse not on rest
            if days[d_idx] == 'S':
                if not any(roster[n][d_idx] != 'R' for n in range(Ns)):
                    return None
        return roster  # All variables assigned and valid

    i, j = unassigned_vars[0]  # Get the first unassigned variable
    ordered_domain = getOrderedDomain(i, j, domains)

    for shift in ordered_domain:
        if isValid(roster, daily_cnts, shift_cnts, i, j, shift, max_shifts, m, a, e, N, D):
            assignShift(roster, daily_cnts, shift_cnts, i, j, shift)
            result = recurseAndBacktrack(roster, domains, daily_cnts, shift_cnts, max_shifts, m, a, e, N, D, days, Ns, leaves)
            if result is not None:
                return result  # Found a valid assignment
            unAssignShift(roster, daily_cnts, shift_cnts, i, j, shift)  # Backtrack

    return None  # No valid assignment found

def solve(N, D, Ns, Ng, m, a, e, T, days, max_shifts, leaves):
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

    # Run the backtracking search
    res_roster = recurseAndBacktrack(roster, domains, daily_cnts, shift_cnts, max_shifts, m, a, e, N, D, days, Ns, leaves)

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

    res = solve(N, D, Ns, Ng, m, a, e, T, days, max_shifts, leaves)

    with open(output_file, 'w') as f:
        json.dump(res, f, indent=4)
