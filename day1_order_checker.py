#sales_org = '1000'
amount = int(input("Enter order amount: "))

if amount > 10000:
  print("HIGH value order - needs approval")
else:
  print("Normal order")
