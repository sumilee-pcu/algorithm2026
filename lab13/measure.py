# -*- coding: utf-8 -*-
"""실습 13 - 최단 경로·위상 정렬·그리디 실행.

실행:
    python measure.py
"""
import sys

from shortest import (CAMPUS, COURSES, bfs_hops, build_weighted, dijkstra,
                      greedy_change, path_of, topo_sort)


def shortest_demo():
    g = build_weighted(CAMPUS)
    dist, prev, pops = dijkstra(g, "정문")
    hops = bfs_hops(g, "정문")

    print("\n### 정문에서 각 건물까지 최단 시간\n")
    print("| 건물 | 최단 시간 | 거친 간선 수 | 경로 |")
    print("|---|---|---|---|")
    for place in sorted(dist, key=lambda p: dist[p]):
        route = " -> ".join(path_of(prev, "정문", place)) if place != "정문" else "정문"
        print(f"| {place} | {dist[place]}분 | {hops[place]} | {route} |")
    print(f"\n우선순위 큐에서 꺼낸 횟수: {pops}")


def compare_demo():
    g = build_weighted(CAMPUS)
    dist, prev, _ = dijkstra(g, "정문")
    hops = bfs_hops(g, "정문")
    print("\n### 간선 수만 세면 틀리는 예 - 도서관 가는 길\n")
    print("| 경로 | 간선 수 | 걸리는 시간 |")
    print("|---|---|---|")
    print("| 정문 -> 도서관 | 1개 | 5분 |")
    print("| 정문 -> 학생회관 -> 도서관 | 2개 | 4분 |")
    print(f"\n다익스트라가 고른 길: {' -> '.join(path_of(prev, '정문', '도서관'))}"
          f" ({dist['도서관']}분)")
    print(f"너비 우선 탐색이 세는 값: {hops['도서관']}개 간선")
    print("\n간선 수로는 직접 가는 길이 짧지만 시간으로는 돌아가는 길이 짧습니다.")


def topo_demo():
    order, has_cycle = topo_sort(COURSES)
    print("\n### 선수 과목을 지키는 수강 순서\n")
    print(f"사이클 있음: {has_cycle}")
    for i, name in enumerate(order, 1):
        print(f"{i}. {name}")

    print("\n### 사이클이 있으면\n")
    bad = COURSES + [("캡스톤설계", "컴퓨터개론")]
    order2, has_cycle2 = topo_sort(bad)
    print(f"사이클 있음: {has_cycle2}")
    print(f"정렬된 과목 수: {len(order2)} (전체 과목 수보다 적으면 사이클)")


def greedy_demo():
    print("\n### 그리디 거스름돈\n")
    print("| 금액 | 동전 종류 | 사용 | 개수 | 최적인가 |")
    print("|---|---|---|---|---|")
    cases = [
        (1260, [500, 100, 50, 10], "예"),
        (800, [500, 400, 100], "아니오"),
    ]
    for amount, coins, best in cases:
        used, left = greedy_change(amount, coins)
        print(f"| {amount}원 | {coins} | {used} | {len(used)}개 | {best} |")
    print("\n800원을 400원 둘로 내면 2개인데 그리디는 500+100+100+100으로 4개를 씁니다.")


if __name__ == "__main__":
    print(f"Python {sys.version.split()[0]}")
    shortest_demo()
    compare_demo()
    topo_demo()
    greedy_demo()
