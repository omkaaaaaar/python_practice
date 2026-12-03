# Clean and Production-Style Python

Topic Priority
File handling (TXT, CSV, JSON) Must know
Excel handling with openpyxl Must know
Regex basics Must know
Logging vs print Must know
PEP 8 and docstrings Must know
Type hints Must know
Unit testing with pytest/unittest Must know
Debugging and tracebacks Must know
Modules and packages Good to know
Environment variables and configuration Must know

## 1. File handling in Python

Python allows us to read, write and modify files.

The most common function is:
_open("filename", "mode")_

Common file modes:
_r_ - Read
_w_ - Write(overwrites existing content)
_a_ - Append
_x_ - Create a new file, fails if it exists
_rb_ - Read Binary
_wb_ - Write Binary

### A. Text file handling

```
# Writing
with open("invoices.txt", "w") as file:
    file.write("Invoice 101 processed\n")
    file.write("Invoice 102 processed\n")

# Reading
with open("invoices.txt", "r") as file:
    content = file.read()

print(content)
```

Imortant reading methods:
file.read() # Reads entire file
file.readline() # Reads one line
file.readlines() # Reads all lines into a list

Why use with open()?
It automatically closes the file, even if an exception occurs.

### B. CSV Handling

CSV stands for Comma-Separated Values.

Finance departments frequently exchange transaction records in CSV format.
Example _invoices.csv_:
invoice_id,vendor,amount,status
101,ABC Ltd,5000,Paid
102,XYZ Ltd,7000,Pending
103,PQR Ltd,3000,Paid

Read the file using Python's built-in CSV module:

```
import csv

with open("invoices.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:
        print(row["invoice_id"], row["amount"])

```

_DictReader_ converts each row into a dictionary using the column headers as keys.

Writing a CSV:

```
import csv

data = [
    {"invoice_id": 101, "amount": 5000},
    {"invoice_id": 102, "amount": 7000}
]

with open("report.csv", "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["invoice_id", "amount"]
    )

    writer.writeheader()
    writer.writerows(data)
```

Why use newline=""?
It prevents unwanted blank lines when writing CSV files, particularly on Windows.

### C. JSON handling

It is commonly used for exchanging data between APIs and applications.
{
"invoice_id": 101,
"vendor": "ABC Ltd",
"amount": 5000,
"status": "Paid"
}

```
import json

invoice = {
    "invoice_id": 101,
    "vendor": "ABC Ltd",
    "amount": 5000
}

# Convert Python dictionary to JSON string
json_data = json.dumps(invoice)

print(json_data)

# Convert JSON string to Python dictionary
python_data = json.loads(json_data)

print(python_data["vendor"])


# File Operations
# Write JSON
with open("invoice.json", "w") as file:
    json.dump(invoice, file, indent=4)

# Read JSON
with open("invoice.json", "r") as file:
    data = json.load(file)
```

Function Purpose
json.dumps() Python object → JSON string
json.loads() JSON string → Python object
json.dump() Python object → JSON file
json.load() JSON file → Python object

"Python provides built-in modules for handling different file formats. I use the csv module for tabular CSV data, the json module for structured API data, and standard file handling for text files. I generally use context managers with the with statement to ensure files are closed properly."

## 2. Excel handling using openpyxl

This is particularly relevant to business process automation.
Imagine the finance team sends you an Excel workbook containing purchase orders.
Python can automate reading and writing these spreadsheets.

First, install:
_pip install openpyxl_

```
from openpyxl import load_workbook

workbook = load_workbook("purchase_orders.xlsx")

sheet = workbook.active

for row in sheet.iter_rows(min_row=2, values_only=True):
    print(row)
```

_workbook.active_ selects the active worksheet.

values_only=True returns cell values instead of cell objects.

**Access a specific cell**
print(sheet["A2"].value)
print(sheet["C2"].value)

**Write to Excel**
sheet["D1"] = "Status"
sheet["D2"] = "Approved"
workbook.save("purchase_orders.xlsx")

Create a new Excel workbook

```
from openpyxl import Workbook

workbook = Workbook()

sheet = workbook.active
sheet.title = "Invoice Report"

sheet.append(["Invoice ID", "Vendor", "Amount"])

sheet.append([101, "ABC Ltd", 5000])
sheet.append([102, "XYZ Ltd", 7000])

workbook.save("invoice_report.xlsx")
```

"I have used Python libraries for working with structured datasets. For Excel automation, I can use openpyxl to read workbooks, access worksheets, modify cells and generate reports. It is useful when automating repetitive finance operations such as purchase order reports and invoice processing."

## 3. Regular expressions (Regex)

Regex is used to identify, search and validate patterns in strings.

Imagine receiving invoice IDs in different formats:

- INV1001 – Valid
- INV2002 – Valid
- ABC1001 – Invalid
- INV12 – Invalid

You can use regex to validate them.

```
import re

invoice_id = "INV1001"

pattern = r"^INV\d{4}$"

if re.match(pattern, invoice_id):
    print("Valid invoice ID")
else:
    print("Invalid invoice ID")
```

```
Understand the symbols:
Symbol Meaning
^ Start of string
$ End of string
\d Digit (0–9)
\w Word character
\s Whitespace
+ One or more
* Zero or more
{4} Exactly four repetitions
. Any character (usually)
```

Common regex functions:
re.match() # Checks pattern at beginning
re.search() # Searches anywhere
re.findall() # Returns all matches
re.sub() # Replaces matching text
re.fullmatch() # Requires entire string to match

Ex:

```
text = "Processed INV1001 and INV2002"

result = re.findall(r"INV\d{4}", text)

print(result)
# ['INV1001', 'INV2002']
```

Ex: Replace unwanted characters

```
text = "Invoice #101!"

cleaned = re.sub(r"[^a-zA-Z0-9 ]", "", text)

print(cleaned)
# Invoice 101
```

"Regular expressions are used for pattern matching and string validation. For example, in invoice automation, I can validate invoice IDs, extract transaction references or identify specific patterns in text. Python provides the re module with functions such as match, search, findall and sub."

## 4. Unit testing – pytest and unittest

Imagine you've written a function that calculates invoice totals.

How do you verify that it works correctly?

You write tests.

A unit test checks a small, isolated part of an application, usually a function or method.

Ex:

```
def calculate_total(amount, tax):
    eturn amount + tax

#Expected::
calculate_total(1000, 180)
#1180
```

## Questions:

Q1. What is the difference between CSV and JSON?

CSV stores tabular data in rows and columns. JSON stores structured key-value data and supports nested objects and arrays.

Q2. What is the difference between json.load() and json.loads()?

load() reads JSON from a file-like object. loads() parses a JSON string.

Q3. Why do we use openpyxl?

To read, write and modify Excel .xlsx and .xlsm workbooks using Python.

Q4. What is regex?

A pattern-matching technique used to search, extract and validate strings.

Q5. What is the difference between print and logging?

Print displays output, while logging provides severity levels, configurable destinations and timestamps for application monitoring.

Q6. What is PEP 8?

Python's style guide for writing readable and consistent code.

Q7. What are docstrings?

Documentation strings used to explain modules, classes and functions.

Q8. What are type hints?

Annotations that indicate expected input and return types.

Q9. What is unit testing?

Testing individual components independently to ensure they behave as expected.

Q10. What is the difference between pytest and unittest?

Pytest is an external testing framework with concise syntax; unittest is included in Python's standard library and commonly uses test classes.

Q11. What is a traceback?

A report showing the sequence of function calls leading to an exception, including relevant file locations and error information.

Q12. Why should passwords not be hardcoded?

Hardcoded credentials can accidentally be exposed through source code, repositories or logs. Environment variables and secure secret storage are safer alternatives.
