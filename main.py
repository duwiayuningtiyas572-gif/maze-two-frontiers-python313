import os
import sys
from array import array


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


def _bidirectional(raw, s, e, stride):
    """Bidirectional BFS, always expanding the smaller frontier.

    The grid keeps its row-end newlines as walls and gains a wall row
    above and below, so no neighbour index leaves the grid or wraps a
    row and no bounds checks are needed. Before an expansion the two
    sides have not met, so the answer is at least da+db+1; contact
    during the expansion exhibits a path of exactly that length, which
    proves the first contact optimal even though the smaller frontier
    may expand many levels in a row. A trapped side exhausts its whole
    region quickly, which settles no-path mazes fast.
    """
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


def _astar(raw, s, e, stride, sr, sc, er, ec, budget):
    """A* with a Manhattan heuristic and Dial buckets, or None if the
    search pops more than `budget` cells (the caller then falls back to
    bidirectional BFS, so a misleading heuristic costs bounded work).

    A step toward E keeps f = g+h unchanged and a step away raises it
    by 2, so the whole priority queue is two lists: bucket f and bucket
    f+2. On open or sparsely walled grids this explores only a narrow
    band around a shortest route instead of the whole reachable area.
    """
    pad = b"\n" * stride
    g = bytearray(pad + raw + pad)
    s += stride
    e += stride
    g[e] = 46  # E is an ordinary open cell for the search
    dist = array("i", [1 << 30]) * len(g)
    h0 = abs(sr - er) + abs(sc - ec)
    dist[s] = 0
    cur = [(s, sr, sc)]
    nxt = []
    f = h0
    popped = 0
    while cur or nxt:
        while cur:
            p, r, c = cur.pop()
            d = dist[p]
            if d + abs(r - er) + abs(c - ec) != f:  # stale, superseded
                continue
            if p == e:
                return d
            popped += 1
            if popped > budget:
                return None
            g[p] = 1  # closed
            nd = d + 1
            q = p + 1
            if g[q] == 46 and nd < dist[q]:
                dist[q] = nd
                if c < ec:
                    cur.append((q, r, c + 1))
                else:
                    nxt.append((q, r, c + 1))
            q = p - 1
            if g[q] == 46 and nd < dist[q]:
                dist[q] = nd
                if c > ec:
                    cur.append((q, r, c - 1))
                else:
                    nxt.append((q, r, c - 1))
            q = p + stride
            if g[q] == 46 and nd < dist[q]:
                dist[q] = nd
                if r < er:
                    cur.append((q, r + 1, c))
                else:
                    nxt.append((q, r + 1, c))
            q = p - stride
            if g[q] == 46 and nd < dist[q]:
                dist[q] = nd
                if r > er:
                    cur.append((q, r - 1, c))
                else:
                    nxt.append((q, r - 1, c))
        cur, nxt = nxt, []
        f += 2
        if f > h0 + 4096 and popped > 4096:
            return None  # corridor maze: heuristic is misleading
    return -1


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
    walls = raw.count(35)  # '#'
    if walls == 0:  # Manhattan distance is the answer
        return abs(sr - er) + abs(sc - ec)
    if height == 1 or width == 1:
        lo, hi = (s, e) if s < e else (e, s)
        if 35 in raw[lo:hi]:
            return -1
        return abs(sr - er) + abs(sc - ec)
    cells = height * width
    # Sparse grids: A* first, with a pop budget so corridor mazes where
    # the heuristic misleads fall back to bidirectional BFS after
    # bounded wasted work. Dense grids (perfect/looped mazes are about
    # half walls) go straight to bidirectional BFS, whose frontier
    # stays tiny in corridors; a whole-grid bitboard would instead pay
    # grid-size cost for every step of a many-thousand-move corridor.
    if cells >= 4000 and walls * 25 <= cells * 8:
        budget = (cells - walls) // 8
        if budget < 5000:
            budget = 5000
        ans = _astar(raw, s, e, stride, sr, sc, er, ec, budget)
        if ans is not None:
            return ans
    return _bidirectional(raw, s, e, stride)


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
