def calculation(no1, no2):
    addition = no1 + no2
    substraction = no1 - no2
    return addition, substraction

def main():
    value1 = int(input("Enter first number: "))
    value2 = int(input("Enter second number: "))

    ans = calculation(value1, value2)

    print("Result:", ans)
    print("Data type:", type(ans))

if __name__ == "__main__":
    main()

