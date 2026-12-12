import re
sample_text = (
    "Python is great! Python is fast, reliable, and Python is easy to learn. "
    "Developers love Python because data science, web development, and "
    "automation are fast and reliable with Python. "
    "Great code makes developers happy, and great tools make code fast."
)

def word_count(sentence: str) -> dict:
    clean_text = re.sub(r"[^a-zA-Z0-9\s]", "", sentence.lower())
    clean_text = " ".join(clean_text.split())
    words = clean_text.lower().split(" ")
    word_count = {}
    for word in words:
        if word not in word_count:
            word_count[word] = 0
        word_count[word] += 1
    return word_count

def sort_and_find_top3(word_count: dict) -> list:
    sorted_dict = sorted(word_count, key=word_count.get, reverse=True)
    print(sorted_dict)
    return sorted_dict[0:3]


def operator(sample_text:str) -> list:
    data = word_count(sample_text)
    return sort_and_find_top3(data)




print(operator("my % name # # # is my%"))