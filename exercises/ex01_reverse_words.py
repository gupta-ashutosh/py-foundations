import pytest

'''
exercise1: Reverse the word order in a sentence.
'''

def word_reverse(sentence: str) -> str:
    try:
        data_type = type(sentence).__name__
        if data_type != "str":
            return "Incorrect sentence type"
        if sentence == "":
            return ""
        
        word_list = sentence.split(" ")
        word_list.reverse()
        new_str = " ".join(word_list)
        return new_str
    except Exception as ex:
        print(ex)
        return None


sentence = ["name", "ashutosh"] #"revering the word order in a sentence"

new_str = word_reverse(sentence)
print(f"before reverse sentence was '{sentence}' and after reversal it has become '{new_str}'")


