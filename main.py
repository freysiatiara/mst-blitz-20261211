import os
import sys


def main():
    in_dir = "/input"
    out_dir = "/output"
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    if names:
        in_path = os.path.join(in_dir, names[0])
        with open(in_path, "rb") as f:
            data = f.read()
        stem = names[0]
        if stem.endswith(".in"):
            stem = stem[:-3]
        out_path = os.path.join(out_dir, stem + ".out")
    else:
        data = sys.stdin.buffer.read()
        out_path = None

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        # A single vertex is always connected; every edge is a loop.
        ans = "0"
        if out_path is not None:
            try:
                os.makedirs(out_dir, exist_ok=True)
            except OSError:
                pass
            with open(out_path, "w") as f:
                f.write(ans + "\n")
            os.chmod(out_path, 0o644)
        else:
            sys.stdout.write(ans + "\n")
        return
    edges = []
    ap = edges.append
    # Triples (u, v, w) start at index 2; drop loops (u == v) while parsing.
    for i in range(2, 2 + 3 * m, 3):
        u = nums[i]
        v = nums[i + 1]
        if u != v:
            ap((nums[i + 2], u, v))
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    par = parent
    sz = size
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        while par[u] != u:
            par[u] = par[par[u]]
            u = par[u]
        ru = u
        while par[v] != v:
            par[v] = par[par[v]]
            v = par[v]
        rv = v
        if ru != rv:
            if sz[ru] < sz[rv]:
                ru, rv = rv, ru
            par[rv] = ru
            sz[ru] += sz[rv]
            total += w
            taken += 1
            if taken == need:
                break

    ans = str(total) if taken == need else "-1"
    if out_path is not None:
        try:
            os.makedirs(out_dir, exist_ok=True)
        except OSError:
            pass
        with open(out_path, "w") as f:
            f.write(ans + "\n")
        os.chmod(out_path, 0o644)
    else:
        sys.stdout.write(ans + "\n")


if __name__ == "__main__":
    main()
