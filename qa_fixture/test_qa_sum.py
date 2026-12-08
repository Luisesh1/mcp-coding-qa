from unittest import TestCase

from qa_sum import add


class AdditionTest(TestCase):
    def test_synthetic_fixtures(self):
        self.assertEqual(add(2, 5), 7)
        self.assertEqual(add(-1, 3), 2)
