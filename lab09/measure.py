# -*- coding: utf-8 -*-
"""실습 9 — 정렬 세 가지 비교 실험.

자료의 상태(무작위·정렬됨·역순)를 바꿔 가며 세 정렬을 잰다.
같은 O(n의 제곱)인데도 결과가 갈리는 이유를 보기 위한 실험이다.

실행:
    python measure.py
"""
import random
import sys
import time

from sorts import ALL_SORTS, bubble_sort, insertion_sort, selection_sort


def make_data(n, kind):
    if kind == "무작위":
        random.seed(7)
        return [random.randint(0, 100_000) for _ in range(n)]
    if kind == "정렬됨":
        return list(range(n))
    if kind == "역순":
        return list(range(n, 0, -1))
    raise ValueError(kind)


def verify():
    """세 정렬이 모두 옳은 답을 내는지 먼저 확인한다."""
    random.seed(1)
    cases = [[], [1], [2, 1], [3, 1, 2], [5, 5, 5],
             [random.randint(0, 100) for _ in range(50)]]
    for name, func in ALL_SORTS:
        for case in cases:
            got, _, _ = func(case)
            assert got == sorted(case), f"{name} 실패: {case}"
    print("정확성 확인: 세 정렬 모두 통과 (빈 목록·한 개·중복 포함)")


def run_counts(n):
    print(f"\n### 비교·교환 횟수 (자료 {n}개)\n")
    print("| 자료 상태 | 정렬 | 비교 | 교환·이동 |")
    print("|---|---|---|---|")
    for kind in ("무작위", "정렬됨", "역순"):
        data = make_data(n, kind)
        for name, func in ALL_SORTS:
            _, comps, moves = func(data)
            print(f"| {kind} | {name} | {comps:,} | {moves:,} |")


def run_times(sizes):
    print("\n### 무작위 자료 실행 시간\n")
    print("| 자료 개수 | 버블 정렬 | 선택 정렬 | 삽입 정렬 |")
    print("|---|---|---|---|")
    for n in sizes:
        data = make_data(n, "무작위")
        row = []
        for _, func in ALL_SORTS:
            t0 = time.perf_counter()
            func(data)
            row.append(time.perf_counter() - t0)
        print(f"| {n:,} | " + " | ".join(f"{t:.4f}초" for t in row) + " |")


def run_sorted_case(n):
    print(f"\n### 이미 정렬된 자료 {n}개\n")
    print("| 정렬 | 비교 | 시간 |")
    print("|---|---|---|")
    data = make_data(n, "정렬됨")
    for name, func in ALL_SORTS:
        t0 = time.perf_counter()
        _, comps, _ = func(data)
        elapsed = time.perf_counter() - t0
        print(f"| {name} | {comps:,} | {elapsed:.5f}초 |")


if __name__ == "__main__":
    print(f"Python {sys.version.split()[0]}")
    verify()
    run_counts(1000)
    run_times([500, 1000, 2000, 4000])
    run_sorted_case(2000)
