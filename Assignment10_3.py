def factorial(No):
    Fact = 1
    for i in range(1, No+1):
        Fact = Fact * i
    return Fact

def main():
    Number = int(input("Enter a number: "))

    Ans = factorial(Number)
    print("Factorial of entered number is: ", Ans)

if __name__ == "__main__":
    main()