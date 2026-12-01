name = input("Enter the customer name: ")
product_name = input("Enter the product name: ")
days = int(input("Enter the days since delivery: "))

if days <= 7 and days >= 0:
    remaining_days = 7 - days
    print("Product is eligible for return!")
    print("Remaining days for return:", remaining_days)
else:
    print("Product is not eligible for return")

print("Name:", name)
print("Product_name:", product_name)
print("Days:", days)