# for loop:
for i in range(1, 101):
    print(i)

# while loop:
i = 20

while i > 0:
    print(i)
    i -= 1

# loop with break:
for i in range(1, 50):
    if i == 21:
        break
    if i % 2 == 0:
        print(i)

# loop with continue:
for i in range(1, 51):
    if i == 21:
        continue
    if i % 3 == 0:
        print(i)