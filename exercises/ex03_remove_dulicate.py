'''
Exercise 3: Remove duplicates from a list, keeping order
'''

def remove_duplicate(numbers: list) -> list:
    print("removing duplicate")
    num_dict = {}
    for num in numbers:
        if num not in num_dict:
            num_dict[num] = 0
        num_dict[num] += 1  
        
    return list(num_dict)


numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
print(remove_duplicate(numbers))





