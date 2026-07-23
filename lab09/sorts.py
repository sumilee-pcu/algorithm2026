# -*- coding: utf-8 -*-
"""기본 정렬 세 가지. 비교 횟수와 교환 횟수를 함께 센다.

세 함수 모두 원래 목록을 바꾸지 않고 새 목록을 돌려준다.
그래야 같은 자료로 셋을 나란히 비교할 수 있다.
"""


def bubble_sort(a):
    """이웃한 둘을 비교해 큰 것을 뒤로 보낸다. (목록, 비교, 교환)을 돌려준다."""
    a = a[:]
    n = len(a)
    comps = swaps = 0
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            comps += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
                swapped = True
        if not swapped:          # 한 바퀴 돌며 한 번도 안 바꿨으면 이미 정렬됨
            break
    return a, comps, swaps


def selection_sort(a):
    """남은 구간에서 가장 작은 값을 골라 앞으로 보낸다."""
    a = a[:]
    n = len(a)
    comps = swaps = 0
    for i in range(n - 1):
        smallest = i
        for j in range(i + 1, n):
            comps += 1
            if a[j] < a[smallest]:
                smallest = j
        if smallest != i:
            a[i], a[smallest] = a[smallest], a[i]
            swaps += 1
    return a, comps, swaps


def insertion_sort(a):
    """앞쪽 정렬 구간에 다음 값을 끼워 넣는다."""
    a = a[:]
    n = len(a)
    comps = moves = 0
    for i in range(1, n):
        key = a[i]
        j = i - 1
        while j >= 0:
            comps += 1
            if a[j] > key:
                a[j + 1] = a[j]
                moves += 1
                j -= 1
            else:
                break
        a[j + 1] = key
    return a, comps, moves


ALL_SORTS = [("버블 정렬", bubble_sort),
             ("선택 정렬", selection_sort),
             ("삽입 정렬", insertion_sort)]
