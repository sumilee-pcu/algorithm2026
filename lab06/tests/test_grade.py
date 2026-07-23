# -*- coding: utf-8 -*-
"""등급 계산 단위 테스트 (실습 6 모범답안).

실행:
    python -m unittest discover tests

경계값을 여덟 개 이상 넣는 것이 이 실습의 핵심입니다.
등급이 다섯이면 갈리는 지점이 넷이고, 지점마다 위아래 두 값을 봅니다.
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gradebook.grade import get_grade, grade_all, is_valid


class TestGetGrade(unittest.TestCase):

    def test_normal(self):
        """보통값"""
        self.assertEqual(get_grade(95), "A")
        self.assertEqual(get_grade(72), "C")

    def test_boundary(self):
        """경계값 여덟 개. 등급이 갈리는 네 지점의 위아래"""
        self.assertEqual(get_grade(90), "A")
        self.assertEqual(get_grade(89), "B")
        self.assertEqual(get_grade(80), "B")
        self.assertEqual(get_grade(79), "C")
        self.assertEqual(get_grade(70), "C")
        self.assertEqual(get_grade(69), "D")
        self.assertEqual(get_grade(60), "D")
        self.assertEqual(get_grade(59), "F")

    def test_extreme(self):
        """극단값"""
        self.assertEqual(get_grade(100), "A")
        self.assertEqual(get_grade(0), "F")

    def test_out_of_range(self):
        """범위 밖 값. 2장 요구사항 FR-04에 대응한다"""
        self.assertIsNone(get_grade(-10))
        self.assertIsNone(get_grade(101))

    def test_is_valid(self):
        self.assertTrue(is_valid(0))
        self.assertTrue(is_valid(100))
        self.assertFalse(is_valid(-1))
        self.assertFalse(is_valid(101))


class TestGradeAll(unittest.TestCase):

    def setUp(self):
        self.rows = [("2026001", 95), ("2026002", 55), ("2026003", 120)]

    def test_count(self):
        graded, errors = grade_all(self.rows)
        self.assertEqual(len(graded), 2)
        self.assertEqual(len(errors), 1)

    def test_grades(self):
        graded, _ = grade_all(self.rows)
        self.assertEqual(graded[0][2], "A")
        self.assertEqual(graded[1][2], "F")

    def test_error_line_number(self):
        """오류 목록에 줄 번호가 남는지 확인한다"""
        _, errors = grade_all(self.rows)
        self.assertEqual(errors[0][0], 3)
        self.assertEqual(errors[0][2], 120)


if __name__ == "__main__":
    unittest.main()
