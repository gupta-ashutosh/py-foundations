
from ex01_reverse_words import word_reverse

def test_empty_string():
    sentence = ""
    assert word_reverse(sentence) == ""

def test_correct_string():
    sentence = "hello world"
    assert word_reverse(sentence) == "world hello"

def test_incorrect_json_input():
    sentence = {}
    assert word_reverse(sentence) == "Incorrect sentence type"