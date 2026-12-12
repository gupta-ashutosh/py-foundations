'''
Exercise6: Find the IDs present in one list but not another, using sets.
'''

id1 = [1,2,3,4]
id2 = [1,4,5]
# 2 and 3 id1 - id2
def find_diff_using_set(id1: list, id2: list) -> set:
    s1 = set(id1)
    s2 = set(id2)
    return list(s1-s2)


print(find_diff_using_set(id1, id2))