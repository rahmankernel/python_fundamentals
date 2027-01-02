# Print all odd numbers from 1 to 20:
# for i in range(1, 21):
#     if i % 2 != 0:
#         print(i)

# Print the table of 57:
# for i in range(1, 11):
#     print(57, " X ", i, " = ", 57 * i)

# Print all multiples of 3 from 1 to 50 but skip 15:
# for i in range(1, 51):
#     if i == 15:
#         continue
#     elif i % 3 == 0:
#         print(i)

# Find the first number divisible by both a and b:
# a = int(input("Enter number of a: "))
# b = int(input("Enter number of b: "))

# for i in range(1, 1001):
#     if (i % a == 0) and (i % b == 0):
#         print(i)
#         break

# Print all even numbers from 2 to 50 using a while loop:
# i = 2

# while i <= 50:
#     if i % 2 == 0:
#         print(i)
#     i += 1

# Print the sum of all even numbers from 1 to 100 using a while loop:
# i = 1
# sum_of_even_nums = 0

# while i <= 100:
#     if i % 2 == 0:
#         sum_of_even_nums += i
#     i += 1

# print(sum_of_even_nums)

# Count the number of digits in a given integer using a while loop:
num = int(input("Enter the digit: "))
count = 0

while num > 0:
    count += 1
    num = num // 10
    
print(count)