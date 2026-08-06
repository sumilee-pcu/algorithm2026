# -*- coding: utf-8 -*-
"""분할정복 정렬 둘. 재귀 깊이와 비교 횟수를 함께 센다."""

import sys


class Counter:
    """비교 횟수와 최대 재귀 깊이를 담는 그릇."""

    def __init__(self):
        self.comps = 0
        self.depth = 0
        self.max_depth = 0

    def enter(self):
        self.depth += 1
        self.max_depth = max(self.max_depth, self.depth)

    def leave(self):
        self.depth -= 1


def merge_sort(a, c=None):
    """반으로 나눠 각각 정렬한 뒤 합친다."""
    if c is None:
        c = Counter()
    c.enter()
    try:
        if len(a) <= 1:
            return a[:]
        mid = len(a) // 2
        left = merge_sort(a[:mid], c)
        right = merge_sort(a[mid:], c)
        return _merge(left, right, c)
    finally:
        c.leave()


def _merge(left, right, c):
    """정렬된 두 목록을 하나로 합친다."""
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        c.comps += 1
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out


def quick_sort(a, c=None):
    """기준값보다 작은 무리와 큰 무리로 갈라 각각 정렬한다."""
    if c is None:
        c = Counter()
    c.enter()
    try:
        if len(a) <= 1:
            return a[:]
        pivot = a[len(a) // 2]
        small, same, big = [], [], []
        for x in a:
            c.comps += 1            # x < pivot 비교
            if x < pivot:
                small.append(x)
                continue
            c.comps += 1            # x > pivot 비교
            if x > pivot:
                big.append(x)
            else:
                same.append(x)
        return quick_sort(small, c) + same + quick_sort(big, c)
    finally:
        c.leave()


def power(base, n):
    """분할정복으로 거듭제곱을 구한다. 곱셈 횟수를 함께 돌려준다."""
    if n == 0:
        return 1, 0
    if n % 2 == 0:
        half, mults = power(base, n // 2)
        return half * half, mults + 1
    half, mults = power(base, n // 2)
    return half * half * base, mults + 2


def power_simple(base, n):
    """하나씩 곱한다. 비교용."""
    result = 1
    for _ in range(n):
        result *= base
    return result, n
