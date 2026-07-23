# -*- coding: utf-8 -*-
"""결과를 화면과 파일로 내보낸다.

부수 효과를 이 파일에 몰아 두었다. 계산하는 grade.py는 깨끗하게 남는다.
"""


def show(rows):
    """결과 목록을 화면에 출력한다."""
    for sid, score, grade in rows:
        print(f"{sid}  {score:3d}  {grade}")


def save(rows, filename):
    """결과 목록을 파일로 저장한다."""
    with open(filename, "w", encoding="utf-8") as f:
        for sid, score, grade in rows:
            f.write(f"{sid},{score},{grade}\n")


def show_errors(errors):
    """오류 목록을 줄 번호와 함께 출력한다."""
    if not errors:
        print("오류 없음")
        return
    for line_no, sid, score in errors:
        print(f"{line_no}번째 줄  {sid}  점수 {score} 는 범위 밖입니다")
