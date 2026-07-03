def Add(No):
    Sum = 0
    for i in range(No + 1):
        Sum = Sum + i
    return Sum

def main():
    No = int(input("Enter a number: "))

    Ret = Add(No)
    print("Sum of frst N natural numbers is: ", Ret)

if __name__ == "__main__":
    main()