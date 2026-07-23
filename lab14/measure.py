# -*- coding: utf-8 -*-
"""실습 14 — 동적계획법 측정.

실행:
    python measure.py
"""
import sys
import time

from dp import (change_dp, change_greedy, fib_memo, fib_naive, fib_table,
                knapsack, lcs)


def fib_table_demo():
    print("\n### 피보나치 호출 횟수\n")
    print("| n | 그냥 재귀 | 메모이제이션 | 타뷸레이션 |")
    print("|---|---|---|---|")
    for n in (10, 20, 25, 30):
        _, c1 = fib_naive(n)
        _, c2 = fib_memo(n)
        _, s3 = fib_table(n)
        print(f"| {n} | {c1.calls:,}회 | {c2.calls}회 | {s3}회 |")


def fib_time_demo():
    print("\n### 피보나치 실행 시간\n")
    print("| n | 그냥 재귀 | 메모이제이션 | 배수 |")
    print("|---|---|---|---|")
    for n in (25, 30, 32):
        t0 = time.perf_counter(); fib_naive(n)
        t1 = time.perf_counter() - t0
        t0 = time.perf_counter(); fib_memo(n)
        t2 = time.perf_counter() - t0
        print(f"| {n} | {t1:.4f}초 | {t2:.6f}초 | {t1 / t2:,.0f}배 |")


def change_demo():
    print("\n### 거스름돈 — 그리디와 동적계획법\n")
    print("| 금액 | 동전 | 그리디 | 개수 | 동적계획법 | 개수 |")
    print("|---|---|---|---|---|---|")
    cases = [(800, [500, 400, 100]), (1260, [500, 100, 50, 10]),
             (6, [1, 3, 4]), (63, [1, 5, 10, 25, 20])]
    for amount, coins in cases:
        g, left = change_greedy(amount, coins)
        d = change_dp(amount, coins)
        gs = f"{g}" if g else "실패"
        gn = f"{len(g)}개" if g else "-"
        print(f"| {amount}원 | {coins} | {gs} | {gn} | {d} | {len(d)}개 |")


def lcs_demo():
    print("\n### 가장 긴 공통 부분 수열\n")
    pairs = [("ALGORITHM", "ALTRUISTIC"), ("HELLOWORLD", "HOLDWELL"),
             ("파이썬프로그래밍", "프로그래밍설계")]
    print("| 문자열 A | 문자열 B | 길이 | 공통 부분 |")
    print("|---|---|---|---|")
    for a, b in pairs:
        n, s = lcs(a, b)
        print(f"| {a} | {b} | {n} | {s} |")


def knapsack_demo():
    print("\n### 배낭 문제 (용량 10)\n")
    # 값이 큰 것부터 담는 그리디가 실패하도록 고른 자료.
    items = [(6, 60), (5, 50), (5, 50)]
    print("| 물건 | 무게 | 값 |")
    print("|---|---|---|")
    for i, (w, v) in enumerate(items, 1):
        print(f"| {i} | {w} | {v} |")
    print(f"\n담을 수 있는 최대 값: {knapsack(10, items)}")
    greedy_by_value = sorted(items, key=lambda x: -x[1])
    cap, total = 10, 0
    for w, v in greedy_by_value:
        if w <= cap:
            cap -= w
            total += v
    print(f"값이 큰 것부터 담는 그리디: {total}")


if __name__ == "__main__":
    print(f"Python {sys.version.split()[0]}")
    sys.setrecursionlimit(3000)
    fib_table_demo()
    fib_time_demo()
    change_demo()
    lcs_demo()
    knapsack_demo()
