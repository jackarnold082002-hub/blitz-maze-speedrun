#!/usr/bin/env python3
"""Maze shortest path: fast BFS (deque, visited as bytearray)."""
import sys, os, glob
from collections import deque

def _read_input():
    if len(sys.argv) > 1:
        with open(sys.argv[1], 'r') as f:
            return f.read(), None
    ins = sorted(glob.glob('/input/*.in'))
    if len(ins) == 1:
        path = ins[0]
        with open(path, 'r') as f:
            data = f.read()
        stem = os.path.splitext(os.path.basename(path))[0]
        return data, '/output/' + stem + '.out'
    return sys.stdin.read(), None

def _emit(text, out_path):
    if out_path is not None:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, 'w') as f:
            f.write(text)
    else:
        sys.stdout.write(text)

def bfs(grid, h, w, sr, sc, gr, gc):
    if sr == gr and sc == gc:
        return 0
    visited = bytearray(h * w)
    dist = [-1] * (h * w)
    start = sr * w + sc
    visited[start] = 1; dist[start] = 0
    q = deque([start])
    while q:
        cur = q.popleft()
        r, c = divmod(cur, w)
        d = dist[cur] + 1
        # four neighbours
        if r > 0:
            nb = cur - w
            if not visited[nb] and grid[r-1][c] != '#':
                if r-1 == gr and c == gc: return d
                visited[nb] = 1; dist[nb] = d; q.append(nb)
        if r + 1 < h:
            nb = cur + w
            if not visited[nb] and grid[r+1][c] != '#':
                if r+1 == gr and c == gc: return d
                visited[nb] = 1; dist[nb] = d; q.append(nb)
        if c > 0:
            nb = cur - 1
            if not visited[nb] and grid[r][c-1] != '#':
                if r == gr and c-1 == gc: return d
                visited[nb] = 1; dist[nb] = d; q.append(nb)
        if c + 1 < w:
            nb = cur + 1
            if not visited[nb] and grid[r][c+1] != '#':
                if r == gr and c+1 == gc: return d
                visited[nb] = 1; dist[nb] = d; q.append(nb)
    return -1

def solve(data):
    lines = data.splitlines()
    p = 0
    # skip leading blank lines
    while p < len(lines) and not lines[p].strip():
        p += 1
    if p >= len(lines):
        return ''
    t = int(lines[p].strip()); p += 1
    out = []
    for _ in range(t):
        while p < len(lines) and not lines[p].strip():
            p += 1
        h, w = map(int, lines[p].split()); p += 1
        grid = []
        sr = sc = gr = gc = -1
        for r in range(h):
            row = lines[p].rstrip('\n'); p += 1
            grid.append(row)
            for c, ch in enumerate(row):
                if ch == 'S': sr, sc = r, c
                elif ch == 'G': gr, gc = r, c
        out.append(str(bfs(grid, h, w, sr, sc, gr, gc)))
    return '\n'.join(out) + ('\n' if out else '')

def main():
    data, out_path = _read_input()
    _emit(solve(data), out_path)

if __name__ == '__main__':
    main()
