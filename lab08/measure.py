# -*- coding: utf-8 -*-
"""실습 8 - 실행 시간과 증가율 측정.

원고에 실을 표와 그림을 이 스크립트가 함께 만든다.
예상값을 적지 않고 실행 결과만 옮긴다.

실행:
    python measure.py            (표만)
    python measure.py --fig      (표 + 그림, 3.11.9 필요)
"""
import random
import sys
import time


def bubble_sort(a):
    """버블 정렬. 비교 횟수가 n의 제곱에 비례한다."""
    a = a[:]
    n = len(a)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a


def linear_search(a, target):
    """선형 탐색. 찾을 때까지 앞에서부터 본다. 본 횟수를 돌려준다."""
    count = 0
    for x in a:
        count += 1
        if x == target:
            return count
    return count


def binary_search(a, target):
    """이진 탐색. 정렬된 목록에서 반씩 줄인다. 본 횟수를 돌려준다."""
    low, high, count = 0, len(a) - 1, 0
    while low <= high:
        count += 1
        mid = (low + high) // 2
        if a[mid] == target:
            return count
        if a[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return count


def measure_sort(sizes):
    """자료 개수별 정렬 실행 시간을 잰다."""
    random.seed(7)
    rows = []
    for n in sizes:
        data = [random.randint(0, 1_000_000) for _ in range(n)]
        t0 = time.perf_counter()
        bubble_sort(data)
        t_bubble = time.perf_counter() - t0
        t0 = time.perf_counter()
        sorted(data)
        t_builtin = time.perf_counter() - t0
        rows.append((n, t_bubble, t_builtin))
    return rows


def measure_search(sizes):
    """자료 개수별 탐색 비교 횟수를 센다. 최악의 경우로 맞춘다."""
    rows = []
    for n in sizes:
        data = list(range(n))
        target = n - 1                 # 맨 끝 값 = 선형 탐색의 최악
        rows.append((n, linear_search(data, target),
                     binary_search(data, target)))
    return rows


def print_sort_table(rows):
    print("\n### 정렬 실행 시간\n")
    print("| 자료 개수 | 버블 정렬 | 내장 정렬 | 배율 | 앞줄 대비 |")
    print("|---|---|---|---|---|")
    prev = None
    for n, tb, ts in rows:
        ratio = "-" if prev is None else f"{tb / prev:.1f}배"
        print(f"| {n:,} | {tb:.4f}초 | {ts:.5f}초 | {tb / ts:.0f}배 | {ratio} |")
        prev = tb


def print_search_table(rows):
    print("\n### 탐색 비교 횟수 (최악)\n")
    print("| 자료 개수 | 선형 탐색 | 이진 탐색 |")
    print("|---|---|---|")
    for n, lin, bin_ in rows:
        print(f"| {n:,} | {lin:,}회 | {bin_}회 |")


def print_space_table(sizes):
    print("\n### 자료 개수와 메모리\n")
    print("| 자료 개수 | 리스트 크기 |")
    print("|---|---|")
    for n in sizes:
        data = list(range(n))
        print(f"| {n:,} | {sys.getsizeof(data):,} 바이트 |")


SORT_SIZES = [250, 500, 1000, 2000, 4000]
SEARCH_SIZES = [100, 1000, 10_000, 100_000, 1_000_000]
SPACE_SIZES = [1000, 10_000, 100_000]

if __name__ == "__main__":
    print(f"Python {sys.version.split()[0]}")
    sort_rows = measure_sort(SORT_SIZES)
    print_sort_table(sort_rows)
    print_search_table(measure_search(SEARCH_SIZES))
    print_space_table(SPACE_SIZES)
