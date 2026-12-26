#!/usr/bin/env python3
"""Maze shortest path: layer-by-layer BFS on a flattened, wall-padded grid.

Speed design (H, W <= 128, T <= 256):
- the whole input is split once as bytes; each maze is copied into one
  flat bytearray of width W + 2 ringed by '#' walls, so neighbour checks
  need no bounds tests and no row/column arithmetic (no divmod);
- S and G are located with bytes.find (C speed) while copying;
- BFS proceeds one distance layer at a time, so the answer is the layer
  count and no per-cell distance array exists; visited cells are marked
  by overwriting them with '#' in the grid itself (no visited array).
"""
import sys, os, glob

WALL = 35  # '#'


def _read_input():
    if len(sys.argv) > 1:
        with open(sys.argv[1], 'rb') as f:
            return f.read(), None
    ins = sorted(glob.glob('/input/*.in'))
    if len(ins) == 1:
        path = ins[0]
        with open(path, 'rb') as f:
            data = f.read()
        stem = os.path.splitext(os.path.basename(path))[0]
        return data, '/output/' + stem + '.out'
    return sys.stdin.buffer.read(), None


def _emit(text, out_path):
    if out_path is not None:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, 'w') as f:
            f.write(text)
    else:
        sys.stdout.write(text)


def solve(data):
    lines = data.split(b'\n')
    if not lines or not lines[0]:
        return ''
    t = int(lines[0])
    p = 1
    wall = WALL
    out = []
    out_append = out.append
    for _ in range(t):
        hw = lines[p].split(); p += 1
        h = int(hw[0]); w = int(hw[1])
        wp = w + 2
        grid = bytearray(b'#' * (wp * (h + 2)))
        start = -1
        goal = -1
        for r in range(h):
            row = lines[p]; p += 1
            base = (r + 1) * wp + 1
            grid[base:base + w] = row[:w]
            if start < 0:
                c = row.find(b'S')
                if c >= 0:
                    start = base + c
            if goal < 0:
                c = row.find(b'G')
                if c >= 0:
                    goal = base + c
        # layer-by-layer BFS; grid cells are walled off as they are visited
        grid[start] = wall
        frontier = [start]
        dist = 0
        ans = -1
        g = grid
        while frontier:
            dist += 1
            nxt = []
            nxt_append = nxt.append
            for cur in frontier:
                nb = cur - wp
                if g[nb] != wall:
                    if nb == goal:
                        ans = dist; frontier = None; break
                    g[nb] = wall; nxt_append(nb)
                nb = cur + wp
                if g[nb] != wall:
                    if nb == goal:
                        ans = dist; frontier = None; break
                    g[nb] = wall; nxt_append(nb)
                nb = cur - 1
                if g[nb] != wall:
                    if nb == goal:
                        ans = dist; frontier = None; break
                    g[nb] = wall; nxt_append(nb)
                nb = cur + 1
                if g[nb] != wall:
                    if nb == goal:
                        ans = dist; frontier = None; break
                    g[nb] = wall; nxt_append(nb)
            else:
                frontier = nxt
                continue
            break
        out_append(str(ans))
    return '\n'.join(out) + ('\n' if out else '')


def main():
    data, out_path = _read_input()
    _emit(solve(data), out_path)


if __name__ == '__main__':
    main()
