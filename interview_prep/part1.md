# Part 1:

1. Mutable vs Immutable
2. list, tuple, set, dict
3. Shallow vs deep copy
4. is vs ==
5. \*args and \*\*kwargs
6. Decorators
7. Generators vs iterators
8. List/Dict comprehensions
9. Lambda, map, filter, zip, enumerate
10. Exception handling
11. Context managers(with)
12. GIL Basics
13. if **name** == "**main**"
14. Virtual environment, pip
15. Mutable defaults and late binding

---

## 1. Mutable vs immutable

One of the most frequently tested python fundamentals
**Mutable :** An object whose contents can be changed after creation
**Immutabe :** An object whose contents cannot be changed after creation

Mutable: List, Set, Dictionary
Immutable: Tuple, Float, String, Integer, Boolean

```
# Mutable
numbers = [10, 20, 30]
numbers[0] = 100

print(numbers)    # [100, 20, 30]


# Immutable
name = "Omkar"
name = name + " Patkar"

print(name)    # Omkar Patkar
```

Strings are immutable, Python creates new string rather than modifying the original string

#### Important tuple cavet:

A tuple cannot have its elements reassigned, but it can contain mutable objects

```
data = ([1, 2], 3)
data[0].append(4)

print(data)    # ([1, 2, 4], 3)
```

The tuple hasn't changed its references, but the list inside has changed

"A mutable object can be modified after creation, whereas an immutable object cannot. Lists, dictionaries and sets are mutable, while strings, integers and tuples are immutable. This distinction is important when passing objects to functions because modifying a mutable object inside a function can affect the original object."

## 2. List, tuple, set and dict

#### These are four fundamental Python data structures

### 1. List - Ordered and mutabke

_invoices = [101, 102, 103]_
_invoices.append(104)_
_print(invoces[0]) # 101_
Use when you need an ordered collection that can change

### 2. Tuple - Ordered and Immutable

_invoice = (101, "ABC ltd", 5000)_
_ptint(invoice[2]) # 5000_
Useful for fixed records or values that should not be reassigned

### 3. Set - Unique elements

_invoice_ids = {101, 102, 102, 103}_
_print(invoice_ids) # 101, 102, 103_
Useful for removing duplicates and membership checks

### 4. Dictionary - Key-value pairs

```
invoice = {
    "id": 101,
    "vendor": "ABC Ltd",
    "amount": 5000
}

print(invoice["amount"])    # 5000
```

Feature |List Tuple Set Dict
Ordered |Yes, Yes, No guaranteed order, Yes (insertion order)
Mutable |Yes, No, Yes, Yes
Duplicates |Yes, Yes, No, Keys: No
Access |Index, Index, Membership, Key

"Lists are used for ordered, changeable collections. Tuples are for fixed collections. Sets store unique values and are useful for removing duplicates. Dictionaries store data as key-value pairs. For example, I could represent an invoice using a dictionary containing invoice ID, vendor name, amount and payment status."

## 3. Shallow copy vs Deep Copy

Suppose we have an invoice containing a list of items

```
import copy

invoice1 = {
    "id": 101,
    "items": ["Laptop", "Mouse"]
}

invoice2 = copy.copy(invoice1)
invoice3 = copy.deepcopy(invoice1)
```

**Shallow copy:** Creates a new outer object, but nested objects are still shared, shares the nested list from where it is copied
**Deep Copy:** Creates a new outer object and recursively copies nested objects. Has its own independent list

```
invoice2["items"].append("Keyboard")

print(invoice1["items"])
# ['Laptop', 'Mouse', 'Keyboard']

print(invoice3["items"])
# ['Laptop', 'Mouse']
```

**Why?**

- _invoice2_ shares the nested list with _invoice1_
- _invoice3_ has its own independent nested list

"A shallow copy creates a new outer object but retains references to nested objects. A deep copy recursively copies nested objects too. I would use a deep copy when I need an independent copy of a nested data structure, so changes don't affect the original."

## 4. _is_ vs _==_

- _==_ checks whether two objects have equal values
- _is_ checks whether two variables refer to the exact same object

```
a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)    # True
print(a is b)    # False

# Both lists have the same contents, but they are seperate objects
------------------------------
# Now:
a = [1, 2, 3]
b = a

print(a == b)    # True
print(a is b)    # True

# Both variables refer to the same list
#Important: Use *is* None, not == *None*, when checking for *None*

if invoice_status is None:
    print("Status not available")
```

"== compares values, while is compares object identity. Two different lists can have identical values and return True with ==, but False with is. I generally use is for checking singleton objects like None."

## 5. \*args vs \*\*kwargs

These allow functions to accept a variable number of arguments
\*args - Multiple positional arguments

```
def calculate_total(*args):
    return sum(args)

print(calculate_total(100, 200, 300))
# 600
```

Inside the function, _args_ becomes a tuple

\*\*kwargs - Multiple keyboard arguments

```
def create_invoice(**kwargs):
    print(kwargs)

create_invoice(
    invoice_id=101,
    vendor="ABC Ltd",
    amount=5000
)

#o/p:
{
    'invoice_id': 101,
    'vendor': 'ABC Ltd'
    'amount': 5000
}
Inside the function, *kwargs* becomes a dictionary

We can also combine them:
```

def process_invoice(invoice_id, \*args, \*\*kwargs):
print(invoice_id)
print(args)
print(kwargs)

process_invoice(
101,
"ABC Ltd",
"Pending",
amount=5000
)

```

"*args allows a function to accept any number of positional arguments, which are collected into a tuple. **kwargs accepts variable keyword arguments, which are collected into a dictionary. They are useful when building flexible and reusable functions."
```

## 6. List and dictionary comprehensions

Comprehensions provide a concise way to create collections

**Normal approach:**

```
amounts = [1000, 2000, 3000]
large_amounts = []

for amount in amounts:
    if amount > 1500:
        large_amounts.append(amount)

print(large_amounts)
```

Using list comprehension:

```
amounts = [1000, 2000, 3000]

large_amounts = [
    amount for amount in amounts
    if amount > 1500
]

print(large_amounts)
# [2000, 3000]
```

**Dictionary Comprehension:**
Imagine converting invoice IDs into payment statuses
invoice_ids = [101, 102, 103]

status = {
invoice_id: "Pending"
for invoice_id in invoice_ids
}

print(status)

#o/p
{
101: 'Pending',
102: 'Pending',
103: 'Pending'
}

"Comprehensions allow us to create lists, dictionaries or sets in a concise way using an expression and optionally a condition. They often make code cleaner and more readable than traditional loops, especially for filtering and transforming data."

## 7. Lambda, map, filter, zip and enumerate

These are common Python functional programming utilities

**Lambda - Small anonymous function**
_square = lambda x: x _ x\*
_print(square[5]) # 25_

**Map - Apply a function to every element**
_amounts = [1000, 2000, 3000]_
_updated = list(map(lambda x: x _ 1.18, amounts))\*
_print(updated)_
Here we're adding 18% GST

**Filter - Select elements based on a condition**
_amounts = [1000, 2000, 3000, 500]_
_large = list(filter(lambda x: x > 1000, amounts))_
_print(large)_
_# [2000, 3000]_

**Zip - Combine multiple iterables**
_invoic_ids = [101, 102, 103]_
_amounts = [5000, 7000, 3000]_
_result = list(zip(invoice_ids, amounts))_
_print(result)_
_# [(101, 5000), (102, 7000), (103, 3000)]_

**Enumerate - Get index and value together**
_invoices = ["INV101", "INV102", "INV103"]_
_for index, invoice in enumerate(invoices):_
----_print(index, invoice)_

"Lambda creates small anonymous functions. Map applies a function to every item, filter selects items based on a condition, zip combines multiple iterables element-wise, and enumerate provides both an index and value while iterating. These are useful for concise data processing."

## 8. Decorators

A decorator is a function that adds extra functionality to another function without modifying its original code

Imagine you have an invoice-processing function. Before processing an invoice, you want to log that the function was called

```
def my_decorator(func):

    def wrapper():
        print("Processing started")

        func()

        print("Processing completed")

    return wrapper


@my_decorator
def process_invoice():
    print("Invoice processed")

process_invoice()
```

# Output

Processing started
Invoice processed
Processing completed

The _@my_decorator_ syntax is equivalent to:
_process_invoice = my_decorator(process_invoice)_

Common built-in decorators:

- @staticmethod
- @classmethod
- @property

"A decorator is a function that wraps another function to add functionality without changing its original implementation. It is commonly used for logging, authentication, timing and access control. Python uses the @ syntax to apply decorators."

## 9. Iterators vs generators

First, understand iteration.

An iterator is an object that allows you to access elements one at a time using next().

```
invoices = [101, 102, 103]

iterator = iter(invoices)

print(next(iterator))  # 101
print(next(iterator))  # 102
print(next(iterator))  # 103
```

Once elements are exhausted, calling _next()_ raises _StopIteration_

**What is a generator?**
A generator is a convenient way to create an iterator using the _yield_ keyword

```
def invoice_generator():
    yield 101
    yield 102
    yield 103

for invoice in invoice_generator():
    print(invoice)

#o/p
101
102
103
```

Why use generators?

Imagine processing 1 million invoice records.

Instead of loading all records into memory at once, a generator can produce one record at a time.
Iterator | Generator
Uses iterator protocol | Implements iterator protocol
Uses **iter**() and **next**() | Commonly created using yield
Can be implemented manually | Easier to write
May be custom-built | Produces values lazily

"An iterator is an object that allows sequential access to elements using next(). A generator is a simpler way to create an iterator using yield. Generators are memory-efficient because they generate values on demand rather than storing the entire result in memory."

## 10. Exception Handling

In business automation, errors are inevitable

For ex:

- An invoice CSV file is missing
- An API is unavailable
- A payment amount contains invalid data
- A database connection fails

Python provides _try, except, else, and finally_

```
try:
    amount = int(input("Enter invoice amount: "))

    result = 10000 / amount

except ValueError:
    print("Please enter a vaild number")

except ZeroDivisionError:
    print("Amount cannot be zero")

else:
    print("Calculation: ", result)

finally:
    print("Process completed")
```

Understand each block:
Block | Purpose
_try_ | Code that might cause an exception
_except_ | Handles an exception
_else_ | Executes if no exception occurred
_finally_ | Executes whether an exception occurred or not

"Exception handling allows us to handle runtime errors without abruptly terminating the program. I use try and except to catch expected errors, else for successful execution, and finally for cleanup operations. I also prefer catching specific exceptions instead of using a generic except block."

## 11. Context managers - _with_

A context manager handles resource setup and cleanup automatically

For ex, when opening a file:

```
with open("invoices.txt", "r") as file:
    data = file.read()

print(data)
```

Why use _with_?
without it:

```
file = open("invoice.txt", "r")

try:
    data = file.read()
finally:
    file.close()
```

The _with()_ statement automatically closes the file when the block exits, even if an exception occurs

Other examples:

- Database connections and transactions.
- File handling.
- Locks in multithreading.

"A context manager manages resources and ensures that cleanup happens automatically. The with statement is commonly used for files and database-related operations. It prevents resource leaks, such as forgetting to close an opened file."

## 12. if **name** == "**main**"

This is used to control whether a block of code executes when a Python file is run directly or improted.

Ex:

```
def process_invoices():
    print("Processing invoices")

if __name__ == "__main__"
    process_invoices()
```

Consider two files:
**invoice.py**

```
def process_invoice():
    print("Invoice processed")


if __name__ == "__main__":
    process_invoice()
```

**main.py**
_import invoice_

When main.py imports invoice, the function is defined but the main block does not execute.

Why is this useful?
It allows us to reuse functions from one Python file in another without accidentally running the original script.

"**name** is a special Python variable. When a file runs directly, its value is **main**. When imported as a module, its value is the module name. This condition ensures that certain code executes only when the file is run directly."

## 14 Virtual environments, pip and requirements.txt

Imagine you have two Python projects:

- Project A requires Django 4.
- Project B requires Django 5.
  Installing both globally can cause dependency conflicts.

A virtual environment gives each project an isolated Python environment.

For your Mac, these are the commands worth remembering:

```
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Install packages
pip install pandas fastapi django

# Save dependencies
pip freeze > requirements.txt

# Install dependencies on another machine
pip install -r requirements.txt

# Deactivate
deactivate
```

What is pip?

pip is Python's package installer. It installs and manages external Python packages.

What is requirements.txt?

It contains the dependencies required by a project, often with their versions.

Example:
pandas==2.2.3
fastapi==0.115.0
django==5.1.0

"A virtual environment isolates project dependencies, preventing conflicts between different projects. Pip is used to install packages, and requirements.txt records dependencies so another developer can recreate the environment. I use Python's venv module for environment management."

## Questions:

Questions 1–6: Fundamentals
Q1. What are the main built-in data structures in Python?

Answer: Lists, tuples, sets and dictionaries. Lists and tuples are ordered collections, sets store unique values, and dictionaries store key-value pairs.

Q2. What is the difference between a list and a tuple?

Answer: Lists are mutable, whereas tuples are immutable. Lists are suitable for collections that change, while tuples are useful for fixed collections.

Q3. What is the difference between is and ==?

Answer: == compares values; is compares object identity.

Q4. What is the difference between shallow and deep copy?

Answer: Shallow copy copies the outer object but shares nested references. Deep copy recursively copies nested objects.

Q5. What are \*args and \*\*kwargs?

Answer: \*args collects variable positional arguments into a tuple, while \*\*kwargs collects keyword arguments into a dictionary.

Q6. What is a list comprehension?

Answer: A concise way to create a list using an expression and an optional condition.
Questions 7–12: Intermediate
Q7. What is a decorator?

Answer: A function that wraps another function to add functionality without modifying its original implementation.

Q8. What is the difference between a generator and a normal function?

Answer: A normal function generally returns a result using return. A generator uses yield to produce values one at a time.

Q9. What is the difference between map() and filter()?

Answer: map() transforms each element, whereas filter() selects elements satisfying a condition.

Q10. What is the purpose of finally?

Answer: It executes when the try/except structure exits, generally for cleanup operations.

Q11. Why do we use virtual environments?

Answer: To isolate dependencies and avoid package version conflicts between projects.
