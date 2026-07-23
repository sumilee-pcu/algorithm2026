# -*- coding: utf-8 -*-
"""실습 5 진단 대상 코드. 일부러 나쁘게 만든 코드입니다.

이 파일을 고치지 말고, 진단표를 먼저 채운 뒤 새 파일에 다시 설계하십시오.

실행:
    python bad_code.py
"""

result = []


def process_all(filename, mode):
    global result
    f = open(filename, encoding="utf-8")
    for line in f:
        sid, score = line.strip().split(",")
        score = int(score)
        if score >= 90:
            g = "A"
        elif score >= 80:
            g = "B"
        elif score >= 70:
            g = "C"
        elif score >= 60:
            g = "D"
        else:
            g = "F"
        result.append((sid, score, g))
    f.close()
    if mode == 1:
        for r in result:
            print(r)
    elif mode == 2:
        out = open("out.csv", "w", encoding="utf-8")
        for r in result:
            out.write(",".join(map(str, r)) + "\n")
        out.close()


if __name__ == "__main__":
    process_all("scores.csv", 1)
