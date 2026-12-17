def main():
    # print(test.__defaults__)
    # print(test(1))
    # print(test(3))
    # print(test(10,[]))
    # print(test(4))
    # print(test.__defaults__)
    # L = [1]
    # print(test2(L))
    # print(test3(L))
    # print(test2(L))

    # cheeseshop("Limburger", "It's very runny, sir.",
    #        "It's really very, VERY runny, sir.",
    #        shopkeeper="Michael Palin",
    #        client="John Cleese",
    #        sketch="Cheese Shop Sketch")
    # list_comprehension(3)
    print(check_pan("abcde1234f"))

def check_pan(pan):
    if len(pan) != 10:
        return False
    any_lower = any(ch.islower() for ch in pan[0:6])
    any_lower = any_lower and pan[-1].islower()
    return not any_lower and pan[0:6].isalpha() and pan[6:10].isdigit() and pan[-1].isalpha()

def list_comprehension(x):
    a = list(map(lambda x: x**2, range(5)))
    print(a)

def test2(L):
    L.append(2)
    return L

def test3(L):
    L = [100]
    return L

def cheeseshop(kind, *a, **b):
    print("-- Do you have any", kind, "?")
    print("-"*20)
    for arg in a:
        print(arg)
    print("-"*20)
    for key,val in b.items():
        print(key ,  " ---- ", val)
    
    
# def test(n, L=[]):
#     # print(L)
#     if L is None:
#         L = []
#     L.append(n)
#     return L

# def test1(n, L):
#     L = [n]






if __name__ == "__main__":
    main()