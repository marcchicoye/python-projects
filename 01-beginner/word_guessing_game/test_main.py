import unittest

from main import mask_unguessed_char, analyze_word


class TestMaskUnguessedChar(unittest.TestCase):

    def test_given_a_few_character_and_the_word_water(self):
        word_to_guess = "water"
        guessed_characters = "wa"
        result = mask_unguessed_char(word_to_guess, guessed_characters)
        self.assertEqual(result, "w a - - -")

    def test_given_one_repeating_character_and_the_word_geeks(self):
        word_to_guess = "geeks"
        guessed_characters = "e"
        result = mask_unguessed_char(word_to_guess, guessed_characters)
        self.assertEqual(result, "- e e - -")

    def test_given_no_character_and_the_word_geeks(self):
        word_to_guess = "geeks"
        guessed_characters = ""
        result = mask_unguessed_char(word_to_guess, guessed_characters)
        self.assertEqual(result, "- - - - -")

    def test_given_all_the_letter_in_the_word_geeks(self):
        word_to_guess = "geeks"
        guessed_characters = "geks"
        result = mask_unguessed_char(word_to_guess, guessed_characters)
        self.assertEqual(result, "g e e k s")

class TestAnalyzeWord(unittest.TestCase):
    # return wrong_guesses, guessed_characters, is_char_in_word

    def test_given_w_in_word_water(self):
        character = 'w'
        word = "water"
        _, guessed_characters, is_char_in_word = analyze_word(character, word, "", set())

        self.assertTrue(is_char_in_word)
        self.assertEqual(guessed_characters, "w")

    def test_given_y_not_in_word_water(self):
        character = 'y'
        word = "water"
        wrong_guesses, _, is_char_in_word = analyze_word(character, word, "", set())

        self.assertFalse(is_char_in_word)
        self.assertEqual(wrong_guesses, {"y"})

    def test_already_given_w_in_word_water(self):
        character = 'w'
        word = "water"
        _, guessed_characters, is_char_in_word = analyze_word(character, word, "w", set())

        self.assertTrue(is_char_in_word)
        self.assertEqual(guessed_characters, "w")