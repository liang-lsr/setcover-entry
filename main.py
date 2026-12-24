import os
import sys
sys.setrecursionlimit(10000)

def solve_one(U, masks):
    full = (1 << U) - 1
    # dedupe, drop empty
    masks = list({m for m in masks if m})
    union = 0
    for m in masks:
        union |= m
    if union != full:
        return -1
    if full == 0:
        return 0
    # drop dominated sets (subset of another)
    masks.sort(key=lambda m: -m.bit_count())
    kept = []
    for m in masks:
        dominated = False
        for k in kept:
            if m & ~k == 0:
                dominated = True
                break
        if not dominated:
            kept.append(m)
    masks = kept
    M = len(masks)

    # element -> sets covering it; element -> elements co-coverable with it
    elem_sets = [[] for _ in range(U)]
    compat = [0] * U
    for i, m in enumerate(masks):
        mm = m
        while mm:
            lsb = mm & -mm
            e = lsb.bit_length() - 1
            elem_sets[e].append(i)
            compat[e] |= m
            mm ^= lsb

    # greedy upper bound, several deterministic variants
    def greedy(first=-1, power=1):
        uncovered = full
        cnt = 0
        if first >= 0:
            uncovered &= ~masks[first]
            cnt = 1
        while uncovered:
            best_i = -1
            best_g = 0
            for i, m in enumerate(masks):
                g = (m & uncovered).bit_count()
                if g > best_g:
                    best_g = g
                    best_i = i
            uncovered &= ~masks[best_i]
            cnt += 1
        return cnt

    best = greedy()
    # try each set as forced first pick if that could plausibly help
    if best > 2:
        for i in range(M):
            c = greedy(i)
            if c < best:
                best = c
                if best == 1:
                    return 1

    def packing_lb(uncovered):
        # elements no two of which one set can cover -> each needs its own set
        cnt = 0
        u = uncovered
        while u:
            # pick element whose compat covers fewest uncovered (stronger packing)
            mm = u
            pick_compat = None
            pick_size = 1 << 30
            while mm:
                lsb = mm & -mm
                e = lsb.bit_length() - 1
                c = compat[e] & u
                s = c.bit_count()
                if s < pick_size:
                    pick_size = s
                    pick_compat = c
                    if s == 1:
                        break
                mm ^= lsb
            cnt += 1
            u &= ~pick_compat
        return cnt

    root_lb = packing_lb(full)
    max_size = max(m.bit_count() for m in masks)
    root_lb = max(root_lb, -(-U // max_size))
    if best <= root_lb:
        return best

    seen = {}

    def dfs(uncovered, chosen):
        nonlocal best
        if uncovered == 0:
            if chosen < best:
                best = chosen
            return
        if chosen + 1 >= best:
            return
        prev = seen.get(uncovered)
        if prev is not None and prev <= chosen:
            return
        seen[uncovered] = chosen
        # lower bounds
        pc = uncovered.bit_count()
        max_gain = 0
        for m in masks:
            g = (m & uncovered).bit_count()
            if g > max_gain:
                max_gain = g
        if chosen + (-(-pc // max_gain)) >= best:
            return
        if chosen + packing_lb(uncovered) >= best:
            return
        # branch on uncovered element with fewest covering sets
        mm = uncovered
        branch_sets = None
        while mm:
            lsb = mm & -mm
            e = lsb.bit_length() - 1
            s = elem_sets[e]
            if branch_sets is None or len(s) < len(branch_sets):
                branch_sets = s
                if len(s) == 1:
                    break
            mm ^= lsb
        # try sets by descending gain
        ordered = sorted(branch_sets, key=lambda i: -(masks[i] & uncovered).bit_count())
        for i in ordered:
            dfs(uncovered & ~masks[i], chosen + 1)
            if chosen + 1 >= best:
                return

    dfs(full, 0)
    return best

def main():
    # Graders mount one case as /input/<id>.in and read /output/<id>.out
    # (MAKEFUN_INPUT_DIR/MAKEFUN_OUTPUT_DIR under grade-local --driver
    # process); fall back to stdin/stdout for local runs.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    try:
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        with open(os.path.join(in_dir, names[0]), "rb") as f:
            raw = f.read()
    else:
        raw = sys.stdin.buffer.read()
    data = list(map(int, raw.split()))
    if not data:
        return
    it = iter(data)
    t = next(it)
    out = []
    for _ in range(t):
        try:
            U = next(it); M = next(it)
        except StopIteration:
            break
        masks = []
        for _ in range(M):
            k = next(it, 0)
            m = 0
            for _ in range(k):
                e = next(it, 0)
                if 0 <= e < U:
                    m |= 1 << e
            masks.append(m)
        out.append(str(solve_one(U, masks)))
    text = "\n".join(out) + "\n"
    if names:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, names[0][:-3] + ".out"), "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)

if __name__ == "__main__":
    main()
