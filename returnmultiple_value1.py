def calculation(no1, no2):
    return no1 + no2, no1 - no2

add, sub = calculation(20, 10)

print("Addition:", add)
print("Substraction:", sub)

# Reason: Tuple unpacking assigns each returned
# value to a separate variable.