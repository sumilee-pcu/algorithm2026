# -*- coding: utf-8 -*-
"""실습 11 - 분할정복 정렬 측정.

9장의 O(n의 제곱) 정렬과 나란히 놓고 잰다.

실행:
    python measure.py
"""
import os
import random
import sys
import time

from divide import Counter, merge_sort, power, power_simple, quick_sort

# lab09의 삽입 정렬을 가져다 비교한다. 저장소 안에서 상대경로로 찾는다.
sys.path.insert(0, os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lab09"))
from sorts import insertion_sort


def verify():
    random.seed(3)
    cases = [[], [1], [2, 1], [5, 5, 5], [3, 1, 2],
             [random.randint(0, 50) for _ in range(60)]]
    for name, func in [("병합 정렬", merge_sort), ("퀵 정렬", quick_sort)]:
        for case in cases:
            assert func(case) == sorted(case), f"{name} 실패: {case}"
    print("정확성 확인: 병합·퀵 정렬 모두 통과 (빈 목록·중복 포함)")


def time_table(sizes):
    print("\n### 무작위 자료 실행 시간\n")
    print("| 자료 개수 | 삽입 정렬 | 병합 정렬 | 퀵 정렬 | 내장 정렬 |")
    print("|---|---|---|---|---|")
    for n in sizes:
        random.seed(7)
        data = [random.randint(0, 1_000_000) for _ in range(n)]
        row = []
        t0 = time.perf_counter(); insertion_sort(data)
        row.append(time.perf_counter() - t0)
        t0 = time.perf_counter(); merge_sort(data)
        row.append(time.perf_counter() - t0)
        t0 = time.perf_counter(); quick_sort(data)
        row.append(time.perf_counter() - t0)
        t0 = time.perf_counter(); sorted(data)
        row.append(time.perf_counter() - t0)
        print(f"| {n:,} | " + " | ".join(f"{t:.4f}초" for t in row) + " |")


def big_table(sizes):
    print("\n### 큰 자료에서 병합·퀵·내장만\n")
    print("| 자료 개수 | 병합 정렬 | 퀵 정렬 | 내장 정렬 | 앞줄 대비(병합) |")
    print("|---|---|---|---|---|")
    prev = None
    for n in sizes:
        random.seed(7)
        data = [random.randint(0, 1_000_000) for _ in range(n)]
        t0 = time.perf_counter(); merge_sort(data)
        t_m = time.perf_counter() - t0
        t0 = time.perf_counter(); quick_sort(data)
        t_q = time.perf_counter() - t0
        t0 = time.perf_counter(); sorted(data)
        t_s = time.perf_counter() - t0
        ratio = "-" if prev is None else f"{t_m / prev:.1f}배"
        print(f"| {n:,} | {t_m:.4f}초 | {t_q:.4f}초 | {t_s:.5f}초 | {ratio} |")
        prev = t_m


def depth_table(sizes):
    print("\n### 비교 횟수와 재귀 깊이 (병합 정렬)\n")
    print("| 자료 개수 | 비교 | 최대 깊이 | n log n |")
    print("|---|---|---|---|")
    import math
    for n in sizes:
        random.seed(7)
        data = [random.randint(0, 1_000_000) for _ in range(n)]
        c = Counter()
        merge_sort(data, c)
        print(f"| {n:,} | {c.comps:,} | {c.max_depth} | "
              f"{int(n * math.log2(n)):,} |")


def power_table():
    print("\n### 거듭제곱의 곱셈 횟수\n")
    print("| 지수 n | 하나씩 곱하기 | 분할정복 |")
    print("|---|---|---|")
    for n in (10, 100, 1000, 10_000):
        _, m1 = power_simple(2, n)
        _, m2 = power(2, n)
        print(f"| {n:,} | {m1:,}회 | {m2}회 |")


def recursion_limit():
    print("\n### 재귀 깊이 제한\n")
    print(f"파이썬 기본 재귀 한도: {sys.getrecursionlimit()}")
    try:
        def deep(n):
            return 0 if n == 0 else deep(n - 1) + 1
        deep(5000)
        print("깊이 5000 성공")
    except RecursionError:
        print("깊이 5000에서 RecursionError 발생")


if __name__ == "__main__":
    print(f"Python {sys.version.split()[0]}")
    verify()
    time_table([1000, 2000, 4000])
    big_table([10_000, 50_000, 100_000, 200_000])
    depth_table([1000, 10_000, 100_000])
    power_table()
    recursion_limit()
