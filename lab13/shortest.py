# -*- coding: utf-8 -*-
"""가중 그래프의 최단 경로와 위상 정렬."""

import heapq
from collections import deque

INF = float("inf")

# 캠퍼스 건물 사이 거리(분). (출발, 도착, 시간)
CAMPUS = [
    ("정문", "도서관", 5), ("정문", "학생회관", 3), ("정문", "공학관", 9),
    ("도서관", "강의동", 4), ("학생회관", "도서관", 1),
    ("학생회관", "체육관", 7), ("강의동", "공학관", 2),
    ("체육관", "공학관", 3), ("강의동", "기숙사", 6), ("공학관", "기숙사", 4),
]

# 선수 과목. (먼저, 나중)
COURSES = [
    ("파이썬프로그래밍", "알고리즘과코딩설계"),
    ("파이썬프로그래밍", "C프로그래밍"),
    ("컴퓨터개론", "파이썬프로그래밍"),
    ("컴퓨터개론", "시스템소프트웨어기초"),
    ("알고리즘과코딩설계", "캡스톤설계"),
    ("C프로그래밍", "캡스톤설계"),
    ("시스템소프트웨어기초", "운영체제"),
    ("운영체제", "캡스톤설계"),
]


def build_weighted(edges):
    g = {}
    for u, v, w in edges:
        g.setdefault(u, []).append((v, w))
        g.setdefault(v, []).append((u, w))
    return g


def dijkstra(graph, start):
    """우선순위 큐로 최단 거리를 구한다. (거리표, 꺼낸 횟수)"""
    dist = {v: INF for v in graph}
    dist[start] = 0
    prev = {}
    pq = [(0, start)]
    pops = 0
    while pq:
        d, cur = heapq.heappop(pq)
        pops += 1
        if d > dist[cur]:
            continue
        for nxt, w in graph[cur]:
            nd = d + w
            if nd < dist[nxt]:
                dist[nxt] = nd
                prev[nxt] = cur
                heapq.heappush(pq, (nd, nxt))
    return dist, prev, pops


def bfs_hops(graph, start):
    """간선 개수로만 센 거리. 가중치를 무시하면 무엇이 달라지는지 보기 위한 것."""
    dist = {start: 0}
    q = deque([start])
    while q:
        cur = q.popleft()
        for nxt, _ in graph[cur]:
            if nxt not in dist:
                dist[nxt] = dist[cur] + 1
                q.append(nxt)
    return dist


def path_of(prev, start, end):
    path = [end]
    while path[-1] != start:
        path.append(prev[path[-1]])
    return list(reversed(path))


def topo_sort(pairs):
    """위상 정렬. 진입 차수가 0인 것부터 꺼낸다. (순서, 사이클 여부)"""
    graph, indeg = {}, {}
    for a, b in pairs:
        graph.setdefault(a, []).append(b)
        graph.setdefault(b, [])
        indeg[b] = indeg.get(b, 0) + 1
        indeg.setdefault(a, indeg.get(a, 0))
    q = deque(sorted(v for v in graph if indeg[v] == 0))
    order = []
    while q:
        cur = q.popleft()
        order.append(cur)
        for nxt in graph[cur]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                q.append(nxt)
    return order, len(order) != len(graph)


def greedy_change(amount, coins):
    """큰 동전부터 쓰는 그리디 거스름돈."""
    used = []
    for c in sorted(coins, reverse=True):
        while amount >= c:
            amount -= c
            used.append(c)
    return used, amount
