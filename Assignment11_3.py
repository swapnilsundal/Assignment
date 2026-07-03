def Add(No):
    Sum = 0
    for i in No:
        Sum = Sum + int(i)
    
    return Sum

def main():
    Number = input("Enter a number: ")

    if Number.isdigit():
        Ans = Add(Number)
        print ("Summation is: ", Ans)

    else:
        print("Invalid Input!")

if __name__ == "__main__":
    main()