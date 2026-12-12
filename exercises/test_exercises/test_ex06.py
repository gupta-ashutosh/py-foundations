from ex06_find_id_diff_2_lists import find_diff_using_set

l1 = [1,2,3,3,3,5,8]
l2 = [1,2,5,8]
def test_correct_inputs():
    assert find_diff_using_set(l1, l2) == [3]

def test_same_list_as_inputs():
    assert find_diff_using_set(l1, l1) == []

def test_one_list_empty():
    assert find_diff_using_set(l1, []) == [1,2,3,5,8]