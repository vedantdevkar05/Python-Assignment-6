def multiplication(no1, no2):
    result = no1 * no2
    return result

def main():
    value1 = int(input("Enter first number: "))
    value2 = int(input("Enter second number: "))

    ans = multiplication(value1, value2)
    print("Multiplication is:", ans)

if __name__ == "__main__":
    main()

