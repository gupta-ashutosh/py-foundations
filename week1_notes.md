## Resource: Official Python documentation

### Section3

Introduction to python

strings are immutable
strings in python are char array
list are same as array, can contains multiple types of data
list are mutable
slice operator returns another list
slice operator can be used to update the list
a = ["red", "blue", "green"]
a[1:3] -> return part of list starting from 1st index till 3-1 index => ["blue", "green"]
if you write a[10] will give error, but with slice operator python hanldles it gracefully, will return till the last index available

```python
["red", "blue", "green"]
0.    1.      2
-3    -2      -1

# for slice operations use index like this,
# 1st row is normal index
# 2nd row is negative index
```

a = "ashutosh"
a[:2] -> return 0 and 1 index -> "as"
a[:2] + a[2:] will give ashutosh

### Section4

else paried with for / while loop, if break is not executed then else is executed otherwise else is executed once loop is over

```python
n = 10
for i in range(0,n):
    if (i == 11):
        break
    print("hello")
else:
    print("found our number")

# in the above example code, else at the level of for loop will execute when n is less then 10, if n is greater or equal to 11 break will execute and in that case else wont get executed
```

range(0,10) -> this doesn't return a list, return an iterable object
want to convert to list, use list(range(0,10))

switch case in most of the language are match in python

Every function maintains symbol table, local to that function, if variable defined gloabally as well, wont be affected
In python variable passing is object reference,

def test(n, L=[]):
'''

    '''

here L will be shared between all calls to test where L is not passed or some other of L is passed.
L will initialised only once.
to use new L everytime, use L=None
def test(n, L=None):
if L is None:
L = []
... rest of the function

position keywords are without name arguments,
keyword arguments always have name

position argument will always comes first in order followed by keyword

def test(name, key1="rollnum", key2="mobile"):
name is position argument
key1 and key2 are keyword arguments

/ and * ->
def test(name, email,/, address ,*key1="rollnum", key2="mobile")
here arguments before / are strictly names
arguments after _ are strictly keyword
between / and _ are standard keywords, meaning it can be anything between position and keyword

lambda functions: annonymous function, without name
small one line function to do some smart and quick tasks

list has many functions, which helps in operation: append, extend, insert,
remove, pop etc
use proper exception handling while using these operations

list comprehension, another way alongwith lambda function to perform operations smart way
'*' works to uncover the outer later
We can use nested list compreension as well, just keep in mind the order of expression are from right to left
a = [1,2,3,4]
*a will remove the list boundary and it will become 4 separate things not 1 list

tuples are another datastructures in python, it is immumatble, always keep a bracket around it

Set =>only unique values, created using curly braces {} or Set()

dict => key, value pair, key only immutables no mutable keys like list allowed

## section 7

- open is used to read files
- with open('filename', 'r/w/a') as f -> f is the file object
- f.read(10), it returns string, reads 10 bytes at a time, if line is over returns '', 10 can be ommitted and then it will entire content
- readline() will read one line and return \n if this is the last line
- reading json: import json => with open('filename', 'r') as f: => json.read(f), read will read from file, reads is used to read general strings, returns json
- dump is used to write to file, dumps is equivalent of dump, used to write string

## section 8

- syntax error are different from exceptions
- try and except is used for exception
- always try to use specific exception class instead of generic Exception class
- finally is always the last thing to run, if exception occurs or not
- else can be used after exception, and will be called when exception doesn't happens

### 3 Questions

1. Confusion in slicing of list
2. why functions share mutatble arguments
3. What are concepts of local varibale listing and how it is managed in case of recursive calls

### Flashcards

- try catch in multiple level
- identifying if a string is int or float
