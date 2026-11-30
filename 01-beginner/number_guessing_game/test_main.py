from main import analyse_number
import unittest

class TestGuess(unittest.TestCase):

    def test_analyse_number_too_high(self):
        result = analyse_number(50, 15)
        self.assertEqual(result, "Too High")

    def test_analyse_number_too_low(self):
        result = analyse_number(50, 90)
        self.assertEqual(result, "Too Low")

    def test_analyse_number_correct_number(self):
        result = analyse_number(50, 50)
        self.assertEqual(result, "Wow, good guess!")
