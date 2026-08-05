# -*- coding: utf-8 -*-
"""동적계획법 세 문제. 호출 횟수를 세어 중복 계산을 눈으로 본다."""

import sys


class Counter:
    def __init__(self):
        self.calls = 0


def fib_naive(n, c=None):
    """그냥 재귀. 같은 값을 몇 번이나 다시 구하는지 센다."""
    if c is None:
        c = Counter()
    c.calls += 1
    if n <= 1:
        return n, c
    a, _ = fib_naive(n - 1, c)
    b, _ = fib_naive(n - 2, c)
    return a + b, c


def fib_memo(n, memo=None, c=None):
    """메모이제이션. 한 번 구한 값을 기억해 둔다."""
    if memo is None:
        memo = {}
    if c is None:
        c = Counter()
    c.calls += 1
    if n <= 1:
        return n, c
    if n in memo:
        return memo[n], c
    a, _ = fib_memo(n - 1, memo, c)
    b, _ = fib_memo(n - 2, memo, c)
    memo[n] = a + b
    return memo[n], c


def fib_table(n):
    """타뷸레이션. 작은 것부터 표를 채운다. 재귀가 없다."""
    if n <= 1:
        return n, n + 1
    table = [0] * (n + 1)
    table[1] = 1
    steps = 2
    for i in range(2, n + 1):
        table[i] = table[i - 1] + table[i - 2]
        steps += 1
    return table[n], steps


def change_greedy(amount, coins):
    used = []
    for c in sorted(coins, reverse=True):
        while amount >= c:
            amount -= c
            used.append(c)
    return (used, 0) if amount == 0 else (None, amount)


def change_dp(amount, coins):
    """동전 개수를 최소로 하는 조합을 표로 구한다."""
    INF = float("inf")
    best = [0] + [INF] * amount
    pick = [None] * (amount + 1)
    for money in range(1, amount + 1):
        for c in coins:
            if c <= money and best[money - c] + 1 < best[money]:
                best[money] = best[money - c] + 1
                pick[money] = c
    if best[amount] == INF:
        return None
    used, m = [], amount
    while m > 0:
        used.append(pick[m])
        m -= pick[m]
    return used


def lcs(a, b):
    """가장 긴 공통 부분 수열의 길이와 내용을 구한다."""
    n, m = len(a), len(b)
    table = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                table[i][j] = table[i - 1][j - 1] + 1
            else:
                table[i][j] = max(table[i - 1][j], table[i][j - 1])
    out, i, j = [], n, m
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            out.append(a[i - 1]); i -= 1; j -= 1
        elif table[i - 1][j] >= table[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return table[n][m], "".join(reversed(out))


def knapsack(capacity, items):
    """배낭 문제. items = [(무게, 값), ...]"""
    n = len(items)
    table = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w, v = items[i - 1]
        for cap in range(capacity + 1):
            table[i][cap] = table[i - 1][cap]
            if w <= cap:
                table[i][cap] = max(table[i][cap], table[i - 1][cap - w] + v)
    return table[n][capacity]
