# -*- coding: utf-8 -*-
"""실습 12 - 그래프 표현과 순회 측정.

인접 행렬과 인접 리스트의 메모리·시간을 재고, 두 순회의 결과를 비교한다.

실행:
    python measure.py
"""
import random
import sys
import time

from graphs import (MAZE, bfs, dfs_recursive, dfs_stack, make_list,
                    make_matrix, solve_maze)


def deep_size(obj):
    """중첩 목록의 대략적인 크기를 잰다."""
    size = sys.getsizeof(obj)
    if isinstance(obj, list):
        size += sum(deep_size(x) for x in obj)
    return size


def memory_table(sizes, density=0.02):
    print("\n### 표현 방식별 메모리 (간선이 드문 그래프)\n")
    print("| 정점 수 | 간선 수 | 인접 행렬 | 인접 리스트 | 배수 |")
    print("|---|---|---|---|---|")
    for n in sizes:
        random.seed(5)
        edge_count = int(n * n * density / 2)
        edges = set()
        while len(edges) < edge_count:
            u, v = random.randrange(n), random.randrange(n)
            if u != v:
                edges.add((min(u, v), max(u, v)))
        edges = list(edges)
        m = make_matrix(n, edges)
        g = make_list(n, edges)
        sm, sg = deep_size(m), deep_size(g)
        print(f"| {n} | {len(edges):,} | {sm:,} 바이트 | {sg:,} 바이트 | "
              f"{sm / sg:.1f}배 |")


def time_table(n=800, density=0.01):
    print(f"\n### 이웃 찾기 시간 (정점 {n}개, 전 정점 1회씩)\n")
    random.seed(5)
    edge_count = int(n * n * density / 2)
    edges = set()
    while len(edges) < edge_count:
        u, v = random.randrange(n), random.randrange(n)
        if u != v:
            edges.add((min(u, v), max(u, v)))
    edges = list(edges)
    m = make_matrix(n, edges)
    g = make_list(n, edges)

    t0 = time.perf_counter()
    for u in range(n):
        [v for v in range(n) if m[u][v]]
    t_m = time.perf_counter() - t0

    t0 = time.perf_counter()
    for u in range(n):
        list(g[u])
    t_g = time.perf_counter() - t0

    print("| 표현 | 시간 | 복잡도 |")
    print("|---|---|---|")
    print(f"| 인접 행렬 | {t_m:.4f}초 | 정점마다 O(n) |")
    print(f"| 인접 리스트 | {t_g:.5f}초 | 정점마다 이웃 수만큼 |")
    print(f"\n인접 리스트가 {t_m / t_g:.0f}배 빠릅니다.")


def traversal_demo():
    print("\n### 같은 그래프를 두 방법으로 순회\n")
    edges = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6), (3, 7), (4, 7)]
    g = make_list(8, edges)
    order_b, dist = bfs(g, 0)
    order_d = dfs_recursive(g, 0)
    order_s = dfs_stack(g, 0)
    print(f"너비 우선 방문 순서: {order_b}")
    print(f"깊이 우선 방문 순서(재귀): {order_d}")
    print(f"깊이 우선 방문 순서(스택): {order_s}")
    print(f"시작점에서의 거리:   {dist}")
    print("\n| 정점 | 0에서의 거리 |")
    print("|---|---|")
    for i, d in enumerate(dist):
        print(f"| {i} | {d} |")


def maze_demo():
    print("\n### 미로 최단 거리\n")
    print("```")
    for row in MAZE:
        print(row)
    print("```")
    steps, visited = solve_maze(MAZE)
    print(f"\n최단 거리: {steps}칸")
    print(f"방문한 칸 수: {visited}칸")
    total = sum(row.count(".") + row.count("S") + row.count("E") for row in MAZE)
    print(f"갈 수 있는 칸 수: {total}칸")


if __name__ == "__main__":
    print(f"Python {sys.version.split()[0]}")
    memory_table([100, 200, 400, 800])
    time_table()
    traversal_demo()
    maze_demo()
