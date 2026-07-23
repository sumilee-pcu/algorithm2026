# -*- coding: utf-8 -*-
"""점수를 등급으로 바꾼다.

이 파일은 파일도 화면도 모른다. 그래서 파일 없이 시험할 수 있다.
"""

# 매직 넘버 상수화: 숫자에 이름을 붙였다.
A_CUT, B_CUT, C_CUT, D_CUT = 90, 80, 70, 60
MIN_SCORE, MAX_SCORE = 0, 100

DEFAULT_TABLE = [(A_CUT, "A"), (B_CUT, "B"), (C_CUT, "C"), (D_CUT, "D")]


def is_valid(score):
    """점수가 유효 범위 안에 있는지 판정한다."""
    return MIN_SCORE <= score <= MAX_SCORE


def get_grade(score, table=DEFAULT_TABLE):
    """점수를 받아 등급을 돌려준다. 범위 밖이면 None을 돌려준다."""
    if not is_valid(score):
        return None
    for cut, name in table:
        if score >= cut:
            return name
    return "F"


def grade_all(rows, table=DEFAULT_TABLE):
    """학번과 점수 목록을 받아 등급을 붙인 목록과 오류 목록을 돌려준다."""
    graded, errors = [], []
    for line_no, (sid, score) in enumerate(rows, 1):
        grade = get_grade(score, table)
        if grade is None:
            errors.append((line_no, sid, score))
        else:
            graded.append((sid, score, grade))
    return graded, errors
