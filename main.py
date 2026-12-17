import os
import sys


def _expand(g, frontier, mark, other, stride):
    """Expand one BFS level. Return the new frontier, or None on contact
    with a cell already reached from the other side."""
    nf = []
    append = nf.append
    for p in frontier:
        q = p - 1
        c = g[q]
        if c == 46:  # '.'
            g[q] = mark
            append(q)
        elif c == other:
            return None
        q = p + 1
        c = g[q]
        if c == 46:
            g[q] = mark
            append(q)
        elif c == other:
            return None
        q = p - stride
        c = g[q]
        if c == 46:
            g[q] = mark
            append(q)
        elif c == other:
            return None
        q = p + stride
        c = g[q]
        if c == 46:
            g[q] = mark
            append(q)
        elif c == other:
            return None
    return nf


def _solve_one(raw):
    """Shortest S->E moves in one maze (bytes, rows joined by LF), or -1."""
    nl = raw.find(10)
    if nl < 0:
        width = len(raw)
        height = 1
    else:
        width = nl
        height = (len(raw) + 1) // (width + 1)
    s = raw.find(83)  # 'S'
    e = raw.find(69)  # 'E'
    stride = width + 1
    sr, sc = divmod(s, stride)
    er, ec = divmod(e, stride)
    if 35 not in raw:  # no walls: Manhattan distance is the answer
        return abs(sr - er) + abs(sc - ec)
    if height == 1 or width == 1:
        lo, hi = (s, e) if s < e else (e, s)
        if 35 in raw[lo:hi]:
            return -1
        return abs(sr - er) + abs(sc - ec)
    # Pad with a wall row above and below; the LF at each row end is itself
    # a wall, so no neighbour index ever leaves the grid or wraps a row.
    pad = b"\n" * stride
    g = bytearray(pad + raw + pad)
    s += stride
    e += stride
    g[s] = 1
    g[e] = 2
    fa = [s]
    fb = [e]
    da = 0
    db = 0
    # Expand the smaller frontier one level at a time. Before an expansion
    # no contact has happened, so the answer is at least da+db+1; contact
    # during the expansion exhibits a path of exactly da+db+1 moves.
    while fa and fb:
        if len(fa) <= len(fb):
            fa = _expand(g, fa, 1, 2, stride)
            if fa is None:
                return da + db + 1
            da += 1
        else:
            fb = _expand(g, fb, 2, 1, stride)
            if fb is None:
                return da + db + 1
            db += 1
    return -1


def solve(data):
    """Answers for every maze in one input file, in order."""
    if data.endswith(b"\n"):
        data = data[:-1]
    if not data:
        return []
    return [_solve_one(raw) for raw in data.split(b"\n\n")]


def main():
    try:
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        out = "".join("%d\n" % a for a in solve(data))
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + name[:-3] + ".out", "w") as f:
            f.write(out)
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.write("".join("%d\n" % a for a in solve(data)))


if __name__ == "__main__":
    main()
