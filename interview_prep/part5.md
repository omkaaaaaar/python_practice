# Pandas & Automaion

Just make sure you can explain these 5 lines in plain English:

1. Reading/Writing: pd.read_csv() / df.to_csv(index=False)
2. Checking Missing Values: df.isnull().sum() and filling them with df['Item_Weight'].fillna(mean_val)
3. Cleaning/Normalizing Text: df['col'].replace({'LF': 'Low Fat', 'reg': 'Regular'})
4. Filtering Rows: df[df['Sales'] > 1000]
5. Grouping & Aggregating (Used in your csv_grouped & Gemini stats): df.groupby('Item_Type')['Sales'].sum() or .mean()

(Bonus concept question: If asked "Why use pandas instead of regular Python loops for CSVs?", say: pandas uses vectorized C/NumPy operations under the hood, which makes filtering and aggregating thousands of rows much faster and cleaner than writing manual for loops.)

## 1. Pandas fundamentals – 8 minutes

Pandas is a Python library used to manipulate and analyze structured data.

Install:
pip install pandas openpyxl

Read CSV and Excel files
import pandas as pddf = pd.read_csv("invoices.csv")# Read Exceldf = pd.read_excel("invoices.xlsx")print(df.head())print(df.info())print(df.describe())

Important functions:
Function Purpose
read_csv() Read CSV
read_excel() Read Excel
to_csv() Export CSV
to_excel() Export Excel
head() First 5 rows by default
info() Column types and missing values
describe() Statistical summary
shape Number of rows and columns
columns Column names

Filtering data
Imagine an invoice DataFrame:

```
# Find pending invoices
pending = df[df["status"] == "Pending"]
# Find invoices above ₹10,000
high_value = df[df["amount"] > 10000]
print(pending)
```

Handling missing values
Real business data often has missing information.

```
# Check missing values
print(df.isnull().sum())

# Replace missing amounts with zero
df["amount"] = df["amount"].fillna(0)

# Remove rows containing missing value
df = df.dropna()

```

Interview distinction:

- _fillna()_ replaces missing values.
- _dropna()_ removes rows or columns with missing values.
  Don't blindly replace missing financial amounts with zero in production. A missing amount may indicate an incomplete invoice that needs investigation.

Removing duplicates
_df = df.drop_duplicates()_

To remove duplicate invoice IDs:

```
df = df.drop_duplicates(
    subset=["invoice_id"]
    )
```

How to say it in the interview
"Pandas is a Python library used for data manipulation and analysis. I can use it to read CSV and Excel files, filter records, handle missing values, remove duplicates, perform aggregations and generate reports."

2. Grouping, merging and reporting – 5 minutes
   These are particularly important for automation.
   GROUPBY
   Suppose you want to calculate total invoice amounts for each vendor.
   vendor_totals = df.groupby( "vendor")["amount"].sum()print(vendor_totals)

Other useful aggregations:
df.groupby("vendor")["amount"].mean()
df.groupby("vendor")["amount"].count()
df.groupby("vendor")["amount"].max()

Remember:

- sum() – total.
- mean() – average.
- count() – number of non-null values.
- max() – maximum.
- min() – minimum.
  MERGE
  Suppose you have two Excel/CSV datasets:
- invoices: invoice details.
- payments: payment details.
  You want to combine them using invoice ID.
  result = pd.merge( invoices, payments, on="invoice_id", how="left")

Common merge types:
Pandas merge Meaning
inner Matching records
left All left records
right All right records
outer All records from both

This is conceptually similar to SQL JOINs.
Export report
result.to_excel( "invoice_report.xlsx", index=False)

index=False prevents Pandas from writing its row index as an additional column.
Finance automation example
Invoice processing workflow

1. Read invoice Excel file.
2. Identify missing or duplicate records.
3. Filter pending invoices.
4. Group invoices by vendor.
5. Merge with payment records.
6. Export an Excel reconciliation report.
   Practical BPA use case

```

```
