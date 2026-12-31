# Level-1 for loop 

# Basic Counting.
for i in range(1, 11):
    print(i)

# Reverse counting.
for i in range(20, 0, -1):
    print(i)

# Even Numbers.
for i in range(1, 21):
    if i % 2 == 0:
        print(i)

# Odd Numbers.
for i in range(1, 21):
    if i % 2 != 0:
        print(i)
 
# Step Increment.
for i in range(1, 51, 5):
    print(i)

# Message Repetition.
for i in range(1, 6):
    print("Keep Coding")

# Countdown
for i in range(100, -1, -10):
    print(i)

# Level-2

# Sum of Numbers
total_sum = 0

for i in range(1, 11):
    total_sum += i

print("Total Sum: ", total_sum)

# Sum of Even Numbers
total_even_sum = 0

for i in range(1, 11):
    if i % 2 == 0:
        total_even_sum += i

print("Total Sum: ", total_even_sum)

# Sum of Odd Numbers
total_odd_sum = 0

for i in range(1, 10):
    if i % 2 != 0:
        total_odd_sum += i

print("Total Sum: ", total_odd_sum)

# Multiplication Table
input_num = int(input("Enter a number: "))

for i in range(1, 11):
     print(input_num, " X ", i, " = ", input_num * i)