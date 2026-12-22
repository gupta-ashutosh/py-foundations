# Week2 Notes

## Week1 weak areas

Raising exception in multiple levels

```python

def A():
    print("....")

    raise ValueError("A raised an exception")


def B():
    try:
        A()
    except ValueError:
        raise

def main():
    try:
        B()
    except ValueError as ex:
        print(f"{ex}")
        return 1

```

The above code, A() will raise the exception, B will catch in the handler, it has now 2 options either to do something about it or just pass on to its caller, finally the main function will catch the exception and will handler it cleanly

validating a int or float value passed as a string
When given a string you need to check if this is a valid int or float,
use separate try except to handle int and float.
First check for string check, since only string is expected.
Then, check for int inside a try, if not a int just pass it since float check is still pending.
Finally check for float, it not float, now raise exception.
Otherwise keep a final check of nan and imaginary number using math.isfinite

## Week2

### namespace:

variable defined in python is called a name, ex: a=10
a is name, its value is 10.
Python creates an int object in memory and assigns 10 inside it
python then binds this int object with the name which is a in this case

So in simple terms, namespace tells where a name stored and which object it belongs to

```python
x = 100
def calculate():
    y = 200
    print(x)
    print(y)

calculate()

#here int object x, function object calulate are stored in global namespace
# y is stored in local namespace of function object calculate
```

multiple name can point to same object
In a single python program there can be multiple namespaces.
Every namespace have different lifecycle
2 separate namespace can have a same name and can be used without contradictions

```python
x = 100

def first():
    x = 200
    print(x)

def second():
    x = 300
    print(x)

first()
second()
print(x)

# here x exists in global namespace, first namespace and in second namespace as well
# x is being used in different namespaces without any conflict
```

### Types of namespace

- builtin namespace: all builtin methods like len, print etc, they are initialised when
  interpreter starts and live till interpreter is running

- global/module: all the variables and methods defined at global level are global namespace, they are created when module is called, and live till that module lives

- local/function: every function when creates its own namespace, contains all the variables defined and lives till function is not returned, expcept in case of closure where it remains in memory if its objects are referenced somewhere

- enclosed: B() is defined inside A(), A has a variable that B does not have but B used it, first the interpreter checks in B's namespace if not found will look into A's namespace, if found used it otherwise keep looking at all the levels up.

- class: class has namespace for its methods and varibales

### Scope:

scope determines where a namespace is accessible.

```python
x = 100
def calculate():
    y = 200
    print(x)
    print(y)

calculate()

# in this example x has global scope, y is in local scope of calculate
```

- so namespace is mapping between varible name and its object
- scope is where this name variable can be used or printed

### classes: classes are user defined datastructures, way to define data and methods together

- class namespace
  class has separate namespace, interpreter starts reading class code, namespace is created
  In python class object can add a new class member outside of the class
  Instance object can also add new member to class, that will belong to that instance namespace only
  class namespace is shared, but instance namespace is not shared

```python
class A:
    id = "123"
    def __init__(self, name):
        self.name = name
A.address = "pune" # this is valid, adds a new member to class object namespace, but not in the instance namespace

a = A("rahul") ## new instance created, instance namespace is created
print(A.__dict__) ## printing all the namespace of class object A, this will print: {'__module__': '__main__', 'id': '123', '__init__': <function A.__init__ at 0x100b48af0>, '__dict__': <attribute '__dict__' of 'A' objects>, '__weakref__': <attribute '__weakref__' of 'A' objects>, '__doc__': None, 'address': 'pune'}
# is and address are in namespace of class object A not name, as name is created only when instance is created
print(a.__dict__) ## namespace of instance a, this will print {'name': 'rahul'}
# why only name, as ID is class namespace and address was added by class object

print(a.id) # 123, this is possible even if id not in namespace of instance, as when something not found in instance namespace, class namespace is searched for the value
print(A.id) # 123, this is expected
# In this example __init__ is the constructor function called when a insatnce of the class is created
# class A represents class object A bind to the memory of the class A

a2 = A("ajay") # new instance object, separate instane namespace
a2.address = "mumbai" # this change will be effective in a2 namespace only, confirmed below
print(a2.__dict__) # {'name': 'ajay', 'address': 'mumbai'}

```

- instance namespace
- tricky rules to remember
- inheritance

```python
class base:
    name = "Shankar"

class derived(base):
    address = "Pune"

# base is the base class and derived is derived which is inheriting base class
# derived class instance can have access to all members of base class
```

### dataclasses

- why: python classes, more convienient, less boilerplate code, easy to access,maintain, provides a structured data to use inside the application
- defaultfactory: this provides a way to assign a mutable object to every instance of dataclasses
- methods provided with dataclasses: custom methods can be addes in dataclasses, **init**, **repr** etc are provided with the dataclasses
- inheritence in dataclasses: inheritence is allowed with dataclasses, only problem comes in case of default argumemts in base class and in derived class no default arguments are used

logging

- basic use
- log levels
- configure log
- custom logs

### logging

### pytest: fixture

### pytest: parametrize
