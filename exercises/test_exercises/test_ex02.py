from ex02_word_count import operator

def test_empty_sentence():
    sentence = ""
    assert operator(sentence) == ['']

def test_string_with_special_characters():
    sentence = "my % name # # # is my%"
    assert len(operator(sentence)) == 3
    assert operator(sentence) == ["my", "name", "is"]

def test_case_insensitive_string():
    sentence = "My name my Name nAme naME"
    assert len(operator(sentence)) == 2
    assert operator(sentence) == ["name", "my"]

def test_only_special_empty_output():
    sentence = "# # $ % % % % % $ $ $ $ $"
    assert len(operator(sentence)) == 1
    assert operator(sentence) == ['']