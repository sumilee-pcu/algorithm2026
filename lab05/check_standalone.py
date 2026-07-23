# -*- coding: utf-8 -*-
"""실습 5의 4단계 확인 항목 세 번째를 실제로 해 보는 코드.

등급 계산 함수를 파일 없이 시험할 수 있는가.

bad_code.py에서는 이것이 불가능합니다. 등급을 매기는 코드가 파일을 읽는
함수 안에 박혀 있어서 파일 없이는 부를 수 없습니다.
good_code.py에서는 get_grade만 따로 불러 값을 넣어 볼 수 있습니다.
결합도를 낮추면 시험하기 쉬워진다는 말이 이 차이입니다.

실행:
    python check_standalone.py
"""
from good_code import get_grade

CASES = [(100, "A"), (97, "A"), (90, "A"), (89, "B"), (80, "B"),
         (79, "C"), (70, "C"), (69, "D"), (60, "D"), (59, "F"), (0, "F")]

if __name__ == "__main__":
    fail = 0
    for score, expected in CASES:
        got = get_grade(score)
        mark = "통과" if got == expected else "실패"
        if got != expected:
            fail += 1
        print(f"{score:3d} -> {got:2s}  기대 {expected:2s}  {mark}")
    print(f"\n{len(CASES)}건 중 실패 {fail}건")
    print("파일을 열지 않고 등급 계산만 시험했습니다.")
