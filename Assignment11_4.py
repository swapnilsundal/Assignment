def Reverse(Number):    
    return (Number[::-1])

def main():
    Number = input("Enter a number: ")

    if Number.isdigit():
        Ans = Reverse(Number)
        print(int(Ans))

    else:
        print("Invlid Input!")

if __name__ == "__main__":
    main()