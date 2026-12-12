'''
Exercise7: Write add_tag(tag, tags=[]), show the bug, then fix it
'''

def add_tag(tag: str, tags:list=[]) -> list:
    tags.append(tag)
    return tags

def add_tag_fixed(tag: str, tags:list=None) -> list:
    if tags is None:
        tags = []
    tags.append(tag)
    return tags

# print(add_tag("hello"))
# print(add_tag("world"))

# print(add_tag_fixed("hello"))
# print(add_tag_fixed("world"))


# l1 = []
# l1 = add_tag("hello")
# l1 = add_tag("world")
# print(l1)