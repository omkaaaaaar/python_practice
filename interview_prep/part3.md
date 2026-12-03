# OOP in Python

Explain the four pillars of OOP.
Understand classes and objects.
Explain self, **init**, inheritance and polymorphism.
Differentiate instance, class and static methods.
Write a small class independently during live coding.

Topic Priority
Classes and objects Must know
**init** and self Must know
Four pillars of OOP Must know
Instance, class and static methods Must know
Inheritance and method overriding Must know
super() Must know
Dunder methods Good to know
Abstract classes (ABC) Good to know
Composition vs inheritance Good to know
@property Good to know
SOLID and DRY Bonus
Writing a class live Must know

# 1 What is OOP?

Must know
OOP stands for Object-Oriented Programming.

It is a programming approach where we organize code around objects, which contain:

- Data (attributes).
- Behaviour (methods).
  Think about an invoice.

An invoice has:

- Invoice ID.
- Vendor name.
- Amount.
- Payment status.
  It can perform actions:
- Calculate tax.
- Calculate total.
- Mark itself as paid.
- Display invoice details.
  Instead of writing separate functions for everything, we can create an Invoice class.

# 2 Classes and objects

A **class** is a blueprint or template.

An **object** is an actual instance created from that blueprint.

Ex:

```
class Invoice:

    def display(self):
        print("Invoice processing")

# Creating an object
invoice1 = Invoice()

# Calling its method
invoice1.display()
```

Here:

- Invoice is the class.
- invoice1 is the object.
- display() is a method.

You can create multiple objects from the same class:
invoice1 = Invoice()
invoice2 = Invoice()
invoice3 = Invoice()

All three objects belong to the same class, but can maintain different data.

" A class is a blueprint that defines the attributes and methods of an object. An object is an instance of that class. For example, in a finance automation system, Invoice could be a class containing invoice ID, vendor name and amount, along with methods to calculate totals and update payment status."

# 3. **init** and self

What is **init**?
**init** is a special method that initializes an object's attributes when an object is created.

```
class Invoice:

    def __init__(self, invoice_id, vendor, amount):

        self.invoice_id = invoice_id
        self.vendor = vendor
        self.amount = amount


invoice1 = Invoice(101, "ABC Ltd", 5000)

print(invoice1.invoice_id)
print(invoice1.vendor)
print(invoice1.amount)
```

O/P
101
ABC Ltd
5000

When this executes:
_invoice1 = Invoice(101, "ABC Ltd", 5000)_
Python creates the object and calls its initialization method

What is _self_?
_self_ refers to the current instance of the class.

```
class Invoice:

    def __init__(self, amount):
        self.amount = amount


invoice1 = Invoice(5000)
invoice2 = Invoice(8000)

print(invoice1.amount)  # 5000
print(invoice2.amount)  # 8000
```

_self.amount_ belongs to the particular object.
Each object maintains its own instance attributes.

_self_ is not a Python keyword. It is a conventional parameter name, although using another name is technically possible.

so, **init** is technically an initializer, not the method that creates the object. Object creation is handled by **new**.

"**init** is the initializer method that sets up an object's attributes when an instance is created. self refers to the current object, allowing us to access its attributes and methods. It also ensures that different objects can maintain their own independent data."

# 4. The four pillars of OOP

Must know – very important

You should be able to explain all four with practical examples.
Four pillars of OOP

1. Encapsulation:
   Bundling data and methods together, with controlled access.

2. Abstraction:
   Hiding implementation details and exposing essential operations.

3. Inheritance:
   Reusing and extending functionality from another class.

4. Polymorphism:
   Different objects responding to the same method interface.

## 4.1 Encapsulation

Encapsulation means bundling data and methods together and controlling how the data is accessed or modified.

Imagine a bank account used for processing vendor payments.

You shouldn't allow arbitrary modifications to the account balance.

```
class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):

        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance


account = BankAccount(10000)

account.deposit(5000)

print(account.get_balance())
# 15000
```

Notice:
self.\_\_balance
The double underscore triggers name mangling, making direct access less convenient.
This is not absolute security or strict private access. Python uses conventions and mechanisms rather than enforced private fields.

Syntax Meaning
name Public
\_name Intended for internal use (convention)
\_\_name Name mangling

"Encapsulation combines data and related methods within a class and controls how the data is accessed. For example, in a BankAccount class, I can keep the balance as an internal attribute and provide deposit and withdrawal methods to control modifications."

## 4.2 Abstraction

Abstraction means hiding implementation details and exposing only the essential functionality.

Imagine using an ATM.
You select Withdraw and enter an amount. You don't need to understand the internal banking infrastructure.

Similarly, in Python:

```
class Payment:

    def process_payment(self, amount):
        raise NotImplementedError


class UpiPayment(Payment):

    def process_payment(self, amount):
        print(f"Processing UPI payment: {amount}")


class BankTransfer(Payment):

    def process_payment(self, amount):
        print(f"Processing bank transfer: {amount}")
```

The user can call:
payment = UpiPayment()
payment.process_payment(5000)

They don't need to know the internal payment implementation.

This example illustrates the idea, but NotImplementedError alone does not create a formal abstract class. We'll cover ABC below.

"Abstraction hides unnecessary implementation details and exposes only the operations that users need. For example, a payment system can expose a process_payment method while hiding the specific logic of UPI or bank transfers."

## 4.3 Inheritance

Inheritance allows one class to reuse and extend the functionality of another class.

Imagine a finance automation system.

You have a general Employee class, and specialized employees such as Accountant and Manager.

```
class Employee:

    def __init__(self, name):
        self.name = name

    def display(self):
        print("Employee:", self.name)


class Accountant(Employee):

    def process_invoice(self):
        print("Processing invoice")


employee = Accountant("Aarav")

employee.display()
employee.process_invoice()
```

Output:
Employee: Aarav
Processing invoice

Accountant inherits the display() method from Employee.

Terminology:

- Parent class: Employee
- Child class: Accountant
- Base class: Another name for parent.
- Derived class: Another name for child.

Types of inheritance
Type Explanation
Single - One child inherits from one parent
Multiple - One child inherits from multiple parents
Multilevel - A class inherits from a child class
Hierarchical - Multiple children inherit from one parent
Hybrid - Combination of inheritance types

"Inheritance allows a child class to reuse and extend the functionality of a parent class. It helps reduce code duplication. For example, different employee types can inherit common attributes such as employee ID and name from a base Employee class."

## 4.4 Polymorphism

Polymorphism means one interface can have different implementations depending on the object.

Consider two payment methods:

```
class UpiPayment:

    def pay(self):
        print("Processing UPI payment")


class BankTransfer:

    def pay(self):
        print("Processing bank transfer")


payments = [
    UpiPayment(),
    BankTransfer()
]

for payment in payments:
    payment.pay()
```

O/P:
Processing UPI payment
Processing bank transfer

Notice that both objects have a method called pay(), but the behaviour differs.

This is an example of polymorphism through method overriding/duck typing.

"Polymorphism means different objects can respond to the same method call in different ways. For example, UPI and bank transfer classes can both implement a pay method, but each class performs its own payment-processing logic."

# 5. Instance, Class and static methods

This is a common Python OOP interview question.

Python supports three commonly used method types.

### 5.1 Instance methods

Instance methods operate on individual objects.
They use _self_.

```
class Invoice:

    def __init__(self, amount):
        self.amount = amount

    def display_amount(self):
        print(self.amount)


invoice = Invoice(5000)
invoice.display_amount()
```

Use instance methods when working with object-specific data.

### 5.2 Class methods

Class methods operate on the class itself.

They use _cls_ and are decorated with _@classmethod_.

```
class Invoice:

    tax_rate = 0.18

    @classmethod
    def get_tax_rate(cls):
        return cls.tax_rate


print(Invoice.get_tax_rate())
# 0.18
```

Notice:

- self refers to an instance.
- cls refers to the class.

Class methods can also be used as alternative constructors.

```
class Invoice:

    def __init__(self, invoice_id, amount):
        self.invoice_id = invoice_id
        self.amount = amount

    @classmethod
    def from_csv(cls, row):
        return cls(int(row[0]), float(row[1]))


invoice = Invoice.from_csv(["101", "5000"])
```

### 5.3 .3 Static methods

Static methods don't automatically receive _self_ or _cls_.

They are decorated using _@staticmethod_.

```
class Invoice:

    @staticmethod
    def validate_amount(amount):
        return amount > 0


print(Invoice.validate_amount(5000))
# True
```

This method is related to invoice functionality but doesn't need any particular invoice object's data.

# 6. Inheritance, overriding and super()

```
class Employee:

    def __init__(self, name):
        self.name = name

    def display(self):
        print("Employee:", self.name)


class Accountant(Employee):

    def __init__(self, name, department):
        super().__init__(name)
        self.department = department

    def display(self):
        print("Accountant:", self.name)
        print("Department:", self.department)


accountant = Accountant("Aarav", "Finance")

accountant.display()
```

What is _super()_?
_super()_ gives access to methods from the next class in the method resolution order (MRO).

In this example:
_super().**init**(name)_
It calls the parent class initializer through the MRO.
This avoids rewriting the parent's initialization logic.

**What is method overriding?**
When a child class provides its own implementation of a method inherited from its parent, it is called method overriding.
_def display(self):_
The _Accountant_ class overrides the parent's _display()_ method.

"Method overriding happens when a child class provides its own implementation of an inherited method. The super function allows us to call the next implementation in the method resolution order, commonly the parent class method. This helps reuse existing functionality while extending it."

# 7. 6. Dunder methods

Dunder means double underscore.

These are special methods that let Python objects work with built-in operations.

For example:
Method Purpose

```
__init__	Initialize an object
__str__	Human-readable string
__repr__	Developer-oriented representation
__eq__	Equality comparison
__len__	Length of an object
```

```
class Invoice:

    def __init__(self, invoice_id, amount):
        self.invoice_id = invoice_id
        self.amount = amount

    def __str__(self):
        return f"Invoice {self.invoice_id}: ₹{self.amount}"

    def __eq__(self, other):
        if not isinstance(other, Invoice):
            return NotImplemented

        return self.invoice_id == other.invoice_id


invoice1 = Invoice(101, 5000)
invoice2 = Invoice(101, 7000)

print(invoice1)
print(invoice1 == invoice2)
```

o/p:
Invoice 101: ₹5000
True

Why is the equality result True?

Because we defined equality based on invoice ID rather than amount.

Difference between **str** and **repr**:

- **str**: Intended for readable output.
- **repr**: Intended to provide an unambiguous developer-facing representation.

"Dunder methods are special methods with double underscores. They allow us to customize how Python objects behave with built-in operations. For example, I can implement **str** to control how an invoice object is displayed and **eq** to compare two invoices based on their IDs."

## Questions

These are the 12 questions I would prioritize.

# Question Model answer

1 What is OOP? A programming paradigm based on objects containing data and behaviour.
2 What is a class? A blueprint for creating objects.
3 What is an object? An instance of a class.
4 What is self? A reference to the current instance.
5 What is **init**? The initializer called when an object is initialized.
6 What are the four pillars? Encapsulation, abstraction, inheritance and polymorphism.
7 What is inheritance? Reusing and extending parent-class functionality.
8 What is method overriding? Providing a new implementation of an inherited method.
9 What is super()? Accesses the next implementation in the MRO.
10 Instance vs class vs static method? Instance uses self, class uses cls, static receives neither automatically.
11 What is polymorphism? Different objects responding to the same method interface differently.
