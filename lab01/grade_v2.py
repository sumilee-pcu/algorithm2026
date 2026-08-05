"""실습 1 - 5단계 유지보수 반영본

추가된 요구: 90점 이상 중 97점 이상은 A+로 표시한다.

되돌아간 단계
- 1단계 요구 분석: 등급 종류가 5개에서 6개로 늘었으므로 명세가 바뀝니다.
- 2단계 설계: 함수 표는 그대로입니다. 입력과 출력의 형태가 바뀌지 않았습니다.
- 3단계 구현: get_grade 안에 분기 하나를 추가합니다.
- 4단계 테스트: 97, 96 경계값 두 줄을 표에 추가합니다.

설계를 함수 단위로 나눠 둔 덕분에 변경이 get_grade 하나에 갇혔습니다.
main은 손대지 않았습니다. 5장 모듈화에서 다시 다룰 주제입니다.
"""


def get_grade(score):
    if score >= 97:
        return "A+"
    elif score >= 90:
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
