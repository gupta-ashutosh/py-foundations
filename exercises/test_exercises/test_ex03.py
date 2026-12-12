from ex03_remove_dulicate import remove_duplicate


def test_empty_list():
    nums = []
    assert remove_duplicate(nums) == []

def test_all_num_same_list():
    nums = [1,1,1,1,1,1]
    assert remove_duplicate(nums) == [1]

def test_no_duplicate_list():
    nums = [1,2,3]
    assert remove_duplicate(nums) == nums

def test_duplicate_list():
    nums = [1,2,4,2,4,4,1,5,8,1]
    assert remove_duplicate(nums) == [1,2,4,5,8]