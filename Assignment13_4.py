def binary(No):
    return (bin(No))
    
def main():

    Number = input("Enter a number: ")

    if Number.isdigit():
        Number1 = Number.strip()
        Ans = binary (int(Number1))
        print(Ans[2:])

    else:
        print ("Invalid Input!")

if __name__ == "__main__":
    main()