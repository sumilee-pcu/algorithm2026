# -*- coding: utf-8 -*-
"""실습 10 — 탐색 방법 비교 실험.

선형 탐색·이진 탐색·해시(집합) 탐색을 같은 자료로 비교한다.
비교 횟수는 기계와 무관하므로 먼저 세고, 시간은 그다음에 잰다.

실행:
    python measure.py
"""
import random
import sys
import time


def linear_search(a, target):
    """앞에서부터 훑는다. (찾은 위치 또는 None, 비교 횟수)"""
    for i, x in enumerate(a):
        if x == target:
            return i, i + 1
    return None, len(a)


def binary_search(a, target):
    """정렬된 목록에서 반씩 줄인다. (찾은 위치 또는 None, 비교 횟수)"""
    low, high, count = 0, len(a) - 1, 0
    while low <= high:
        count += 1
        mid = (low + high) // 2
        if a[mid] == target:
            return mid, count
        if a[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return None, count


def count_table(sizes):
    print("\n### 비교 횟수 (찾는 값이 맨 끝 = 최악)\n")
    print("| 자료 개수 | 선형 탐색 | 이진 탐색 |")
    print("|---|---|---|")
    for n in sizes:
        a = list(range(n))
        _, lin = linear_search(a, n - 1)
        _, bin_ = binary_search(a, n - 1)
        print(f"| {n:,} | {lin:,}회 | {bin_}회 |")


def average_table(sizes, trials=200):
    print(f"\n### 평균 비교 횟수 (무작위 위치 {trials}회)\n")
    print("| 자료 개수 | 선형 평균 | 이진 평균 |")
    print("|---|---|---|")
    random.seed(11)
    for n in sizes:
        a = list(range(n))
        lin_total = bin_total = 0
        for _ in range(trials):
            t = random.randrange(n)
            _, c1 = linear_search(a, t)
            _, c2 = binary_search(a, t)
            lin_total += c1
            bin_total += c2
        print(f"| {n:,} | {lin_total / trials:,.1f}회 | {bin_total / trials:.1f}회 |")


def time_table(n, trials=2000):
    print(f"\n### 실행 시간 (자료 {n:,}개, {trials:,}번 찾기)\n")
    random.seed(13)
    a = list(range(n))
    s = set(a)
    d = {x: x for x in a}
    targets = [random.randrange(n) for _ in range(trials)]

    t0 = time.perf_counter()
    for t in targets:
        linear_search(a, t)
    t_lin = time.perf_counter() - t0

    t0 = time.perf_counter()
    for t in targets:
        binary_search(a, t)
    t_bin = time.perf_counter() - t0

    t0 = time.perf_counter()
    for t in targets:
        t in s
    t_set = time.perf_counter() - t0

    t0 = time.perf_counter()
    for t in targets:
        d.get(t)
    t_dict = time.perf_counter() - t0

    print("| 방법 | 시간 | 선형 대비 |")
    print("|---|---|---|")
    for name, t in [("선형 탐색", t_lin), ("이진 탐색", t_bin),
                    ("집합 확인", t_set), ("딕셔너리 조회", t_dict)]:
        print(f"| {name} | {t:.4f}초 | {t_lin / t:,.0f}배 빠름 |"
              if t > 0 else f"| {name} | {t:.4f}초 | — |")


def build_cost(n):
    print(f"\n### 준비 비용 (자료 {n:,}개)\n")
    a = list(range(n))
    random.seed(17)
    random.shuffle(a)

    t0 = time.perf_counter()
    sorted(a)
    t_sort = time.perf_counter() - t0

    t0 = time.perf_counter()
    set(a)
    t_set = time.perf_counter() - t0

    print("| 준비 | 시간 |")
    print("|---|---|")
    print(f"| 정렬하기 (이진 탐색용) | {t_sort:.4f}초 |")
    print(f"| 집합 만들기 (해시용) | {t_set:.4f}초 |")


SIZES = [100, 1000, 10_000, 100_000, 1_000_000]

if __name__ == "__main__":
    print(f"Python {sys.version.split()[0]}")
    count_table(SIZES)
    average_table([1000, 10_000, 100_000])
    time_table(100_000)
    build_cost(1_000_000)
