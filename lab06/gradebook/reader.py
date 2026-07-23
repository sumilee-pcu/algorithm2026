# -*- coding: utf-8 -*-
"""파일에서 학번과 점수를 읽는다.

파일 형식을 아는 곳은 이 파일 하나뿐이다. 열 순서가 바뀌어도 여기만 고친다.
"""


def read_scores(filename):
    """파일에서 학번과 점수를 읽어 목록으로 돌려준다."""
    rows = []
    with open(filename, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            sid, score = line.split(",")
            rows.append((sid.strip(), int(score)))
    return rows
