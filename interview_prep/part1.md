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
