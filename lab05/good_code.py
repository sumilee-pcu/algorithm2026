# -*- coding: utf-8 -*-
"""실습 5 재설계 모범답안 (교사용).

bad_code.py의 문제 다섯 가지를 고쳤습니다.

| 문제 | 어긴 원칙 | 조치 |
|---|---|---|
| 전역 변수 result | 공통 결합 | 반환값으로 바꿈 |
| mode로 동작 지시 | 제어 결합 | 함수를 둘로 나눔 |
| 읽기·계산·출력이 한 함수 | 절차적 응집 | 넷으로 나눔 |
| 등급 기준이 함수 안에 박힘 | 변경 이유가 둘 | 기준표를 매개변수로 |
| 파일 형식을 여러 곳이 앎 | 외부 결합 | 읽는 함수 하나만 앎 |

각 함수를 접속사 없이 한 문장으로 설명할 수 있습니다.

실행:
    python good_code.py
"""

DEFAULT_TABLE = [(90, "A"), (80, "B"), (70, "C"), (60, "D"), (0, "F")]


def get_grade(score, table=DEFAULT_TABLE):
    """점수를 받아 등급을 돌려준다."""
    for cut, grade in table:
        if score >= cut:
            return grade
    return "F"


def read_scores(filename):
    """파일에서 학번과 점수를 읽어 목록으로 돌려준다."""
    rows = []
    with open(filename, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            sid, score = line.split(",")
            rows.append((sid, int(score)))
    return rows


def grade_all(rows, table=DEFAULT_TABLE):
    """학번과 점수 목록을 받아 등급을 붙인 목록을 돌려준다."""
    return [(sid, score, get_grade(score, table)) for sid, score in rows]


def show(rows):
    """결과 목록을 화면에 출력한다."""
    for sid, score, grade in rows:
        print(f"{sid}  {score:3d}  {grade}")


def save(rows, filename):
    """결과 목록을 파일로 저장한다."""
    with open(filename, "w", encoding="utf-8") as f:
        for sid, score, grade in rows:
            f.write(f"{sid},{score},{grade}\n")


if __name__ == "__main__":
    data = read_scores("scores.csv")
    graded = grade_all(data)
    show(graded)
    save(graded, "out.csv")
    print("저장 완료: out.csv")
