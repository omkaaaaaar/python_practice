amounts = [1000, 2000, 3000]
updated = list(map(lambda x: x * 1.18, amounts))
print(updated)

invoices = ["INV101", "INV102", "INV103"]
for index, invoice in enumerate(invoices):
    print(index, invoice)
