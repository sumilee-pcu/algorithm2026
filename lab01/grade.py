"""실습 1 — 요구에서 배포까지 관찰 (3단계 구현 산출물)

1장 실습에서 학생이 직접 작성하는 코드의 정답본입니다.
설계 단계(2단계)에서 정한 함수 표는 다음과 같습니다.

| 함수 | 입력 | 출력 |
|---|---|---|
| get_grade | 점수(정수) | 등급(문자) |
| main | 없음 | 없음(화면 출력) |
"""


def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def main():
    score = int(input("점수를 입력하세요: "))
    grade = get_grade(score)
    print(f"등급은 {grade}입니다.")


if __name__ == "__main__":
    main()
