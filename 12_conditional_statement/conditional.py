age = 18

# conditional statement: "if"
if age >= 18:
    print("You can vote")
    print("code end")

# conditional statement: "if-else"
if age >= 18:
    print("You can vote")
else:
    print("You can't vote")

# conditional statement: "if-elif-else"
if age <= 90:
    print("You are over the allowed age.")
elif age >= 18: 
    print("You can drive.")
else:
    print("You cannot drive.")

# Combining conditions
if age >= 18 and age <= 90:
    print("You are within the allowed age range.")
else:
    print("You are outside the allowed age range.")

# Chained comparisons:
if 18 <= age <= 90:
    print("You are within the allowed age range.")