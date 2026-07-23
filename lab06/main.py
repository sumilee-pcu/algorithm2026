# -*- coding: utf-8 -*-
"""전체를 이어 실행한다 (실습 6 모범답안).

실행:
    python main.py
"""
from gradebook.grade import grade_all
from gradebook.reader import read_scores
from gradebook.writer import save, show, show_errors


def main():
    rows = read_scores("scores.csv")
    graded, errors = grade_all(rows)
    show(graded)
    print("-" * 28)
    show_errors(errors)
    save(graded, "out.csv")
    print("저장 완료: out.csv")


if __name__ == "__main__":
    main()
