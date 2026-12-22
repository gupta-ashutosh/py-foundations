# from dataclasses import dataclass, asdict, astuple

# @dataclass
# class Employee:
#     ID: int
#     name: str
#     phone: str
#     orgname: str = "Meta"

#     def __init__(self, ID, name, phone):
#         self.ID = ID
#         self.name = name
#         self.phone = phone

# emp = Employee(1, "ashutosh", "1234")
# print(asdict(emp))

# print(emp.__repr__())


class A:
    id = "123"
    def __init__(self, name):
        self.name = name
A.address = "pune"

a1 = A("rahul")
a2 = A("ajay")
a1.address = "mumbai"

# print(a1.__dict__)
# print(a2.__dict__)
# print(A.__dict__)


class B(A):
    location = "charholi"
    

b = B("derived")
# print(b.id)
# print(b.address)
# B.id = "456"
# print(A.__dict__)
# print(B.__dict__)
a3 = A("Piyush")

print(a3.location)