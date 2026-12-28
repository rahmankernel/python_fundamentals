# ---- solution 1 ----

# Take the prices of three products
price1 = float(input("Enter price of product 1: "))
price2 = float(input("Enter price of product 2: "))
price3 = float(input("Enter price of product 3: "))

# Calculate the total and average
total_bill = price1 + price2 + price3
average_price = total_bill / 3

# Display the results
print("Total bill amount: ", total_bill)
print("Average_price: ", average_price)

# ---- solution 2 ----

# Take a superhero name and check it's first letter
superhero_name = input("Enter a superhero name: ")

starts_with_s = superhero_name.lower().startswith('s')

print("Dose the name start with S or s? ", starts_with_s)