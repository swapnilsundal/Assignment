def Add(No1, No2):
    return No1 + No2

def Sub(No1, No2):
    return No1 - No2

def Mult(No1, No2):
    return No1 * No2

def Div(No1, No2):
    return No1 / No2

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))

    Addition = Add(No1, No2)
    print ("Addition is: ", Addition)

    Subtraction = Sub(No1, No2)
    print ("Subtraction is: ", Subtraction)

    Multiplication = Mult(No1, No2)
    print ("Multiplication is: ", Multiplication)

    Division = Div(No1, No2)
    print ("Division is: ", Division)

if __name__ == "__main__":
    main()