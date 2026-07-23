# -*- coding: utf-8 -*-
"""그래프 표현 두 가지와 순회 두 가지."""

from collections import deque


def make_matrix(n, edges):
    """인접 행렬. n×n 표를 만들고 이어진 곳에 1을 넣는다."""
    m = [[0] * n for _ in range(n)]
    for u, v in edges:
        m[u][v] = 1
        m[v][u] = 1
    return m


def make_list(n, edges):
    """인접 리스트. 정점마다 이웃 목록만 갖는다."""
    g = [[] for _ in range(n)]
    for u, v in edges:
        g[u].append(v)
        g[v].append(u)
    return g


def bfs(graph, start):
    """너비 우선 탐색. 가까운 곳부터 훑는다. (방문 순서, 거리)"""
    visited = [False] * len(graph)
    dist = [-1] * len(graph)
    order = []
    q = deque([start])
    visited[start] = True
    dist[start] = 0
    while q:
        cur = q.popleft()
        order.append(cur)
        for nxt in graph[cur]:
            if not visited[nxt]:
                visited[nxt] = True
                dist[nxt] = dist[cur] + 1
                q.append(nxt)
    return order, dist


def dfs_recursive(graph, start, visited=None, order=None):
    """깊이 우선 탐색. 재귀로 끝까지 파고든다."""
    if visited is None:
        visited = [False] * len(graph)
        order = []
    visited[start] = True
    order.append(start)
    for nxt in graph[start]:
        if not visited[nxt]:
            dfs_recursive(graph, nxt, visited, order)
    return order


def dfs_stack(graph, start):
    """깊이 우선 탐색. 스택을 직접 만들어 반복문으로 한다."""
    visited = [False] * len(graph)
    order = []
    stack = [start]
    while stack:
        cur = stack.pop()
        if visited[cur]:
            continue
        visited[cur] = True
        order.append(cur)
        for nxt in reversed(graph[cur]):
            if not visited[nxt]:
                stack.append(nxt)
    return order


# 10×10 뱀 모양 미로. S에서 E까지 길이 하나뿐이라 최단 거리가 분명하다.
MAZE = [
    "S........#",
    "########.#",
    "#........#",
    "#.########",
    "#........#",
    "########.#",
    "#........#",
    "#.########",
    "#........#",
    "########.E",
]


def solve_maze(maze):
    """미로에서 S부터 E까지 최단 거리를 너비 우선 탐색으로 찾는다."""
    rows, cols = len(maze), len(maze[0])
    start = end = None
    for r in range(rows):
        for c in range(cols):
            if maze[r][c] == "S":
                start = (r, c)
            elif maze[r][c] == "E":
                end = (r, c)
    dist = {start: 0}
    q = deque([start])
    visited_count = 0
    while q:
        r, c = q.popleft()
        visited_count += 1
        if (r, c) == end:
            return dist[(r, c)], visited_count
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if maze[nr][nc] != "#" and (nr, nc) not in dist:
                    dist[(nr, nc)] = dist[(r, c)] + 1
                    q.append((nr, nc))
    return None, visited_count
