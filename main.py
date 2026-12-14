import os

BUF = [0] * 4096
IDX = [0] * 40
DEG = [0] * 40
BITS = [1 << i for i in range(40)]


def solve_comp(adj, comp, sz):
    # Exact minimum vertex cover of one connected component, computed as
    # sz - (maximum independent set).  The independent set is a maximum
    # clique of the complement graph, found by bitmask branch and bound:
    # candidates are greedily coloured in the complement (a colour class
    # is a clique of the original graph), so a vertex coloured c can add
    # at most c vertices to the clique built so far.
    verts = []
    m = comp
    deg = DEG
    while m:
        b = m & -m
        m ^= b
        v = b.bit_length() - 1
        verts.append(v)
        deg[v] = adj[v].bit_count()
    verts.sort(key=deg.__getitem__)

    # Greedy independent set, lowest degree first: a lower bound.
    blocked = 0
    best = 0
    for v in verts:
        b = BITS[v]
        if not blocked & b:
            best += 1
            blocked |= adj[v] | b
    # On (near-)regular graphs the static order is weak; a dynamic
    # minimum-degree greedy earns its cost there.
    if deg[verts[-1]] - deg[verts[0]] <= 1 and 3 <= deg[verts[0]] <= 14:
        mask = comp
        cnt = 0
        while mask:
            bv = -1
            bd = 99
            mm = mask
            while mm:
                b = mm & -mm
                mm ^= b
                v = b.bit_length() - 1
                d = (adj[v] & mask).bit_count()
                if d < bd:
                    bd = d
                    bv = v
                if d == 0:
                    break
            cnt += 1
            mask &= ~BITS[bv]
            mask &= ~adj[bv]
        if cnt > best:
            best = cnt
    if best == sz:
        return 0

    idx = IDX
    for i, v in enumerate(verts):
        idx[v] = i
    full = (1 << sz) - 1
    # padj: neighbours in the original graph (permuted indices).
    # cadj: neighbours in the complement graph.
    # Colouring a class keeps avail &= padj[v] (class stays a clique);
    # branching on v keeps P & cadj[v] (clique stays independent).
    padj = [0] * sz
    cadj = [0] * sz
    for i, v in enumerate(verts):
        a = adj[v] & comp
        mm = 0
        while a:
            b = a & -a
            a ^= b
            mm |= BITS[idx[b.bit_length() - 1]]
        padj[i] = mm
        cadj[i] = full & ~mm & ~BITS[i]

    buf = BUF

    def expand(depth, P):
        nonlocal best
        # Only vertices coloured above best-depth can beat the bound;
        # the rest are coloured (to bound the others) but not stored.
        thresh = best - depth
        base = depth << 6
        cnt = 0
        uncolored = P
        color = 0
        pa = padj
        while uncolored:
            color += 1
            avail = uncolored
            if color > thresh:
                cb = (color + depth) << 6
                while avail:
                    b = avail & -avail
                    v = b.bit_length() - 1
                    buf[base + cnt] = cb | v
                    cnt += 1
                    uncolored ^= b
                    avail &= pa[v]
            else:
                while avail:
                    b = avail & -avail
                    v = b.bit_length() - 1
                    uncolored ^= b
                    avail &= pa[v]
        ca = cadj
        bits = BITS
        while cnt:
            cnt -= 1
            e = buf[base + cnt]
            if (e >> 6) <= best:
                return
            v = e & 63
            newP = P & ca[v]
            if newP:
                expand(depth + 1, newP)
            elif depth + 1 > best:
                best = depth + 1
            P &= ~bits[v]

    expand(0, full)
    return sz - best


def solve_graph(n, adj):
    noniso = 0
    for i in range(n):
        if adj[i]:
            noniso |= BITS[i]
    total = 0
    seen = 0
    while seen != noniso:
        rem = noniso & ~seen
        seed = rem & -rem
        comp = seed
        frontier = seed
        while frontier:
            nxt = 0
            f = frontier
            while f:
                b = f & -f
                f ^= b
                nxt |= adj[b.bit_length() - 1]
            frontier = nxt & noniso & ~comp
            comp |= frontier
        seen |= comp
        sz = comp.bit_count()
        if sz == 2:
            total += 1
        else:
            total += solve_comp(adj, comp, sz)
    return total


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(inp)[0]
    with open(inp + "/" + name, "rb") as fh:
        nums = list(map(int, fh.read().split()))
    answers = []
    i = 1
    bits = BITS
    for _ in range(nums[0]):
        n = nums[i]
        m = nums[i + 1]
        i += 2
        adj = [0] * n
        for _ in range(m):
            u = nums[i]
            v = nums[i + 1]
            i += 2
            adj[u] |= bits[v]
            adj[v] |= bits[u]
        answers.append(str(solve_graph(n, adj)))
    stem = name[:-3] if name.endswith(".in") else name
    with open(out + "/" + stem + ".out", "w") as fh:
        fh.write("\n".join(answers) + "\n")


main()
