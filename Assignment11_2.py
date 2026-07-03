def count(No):
    return len(No)

def main():
    Number = input("Enter a number: ")
    if Number.isdigit():
        Ans = count(Number)
        print("Number of digits are: ", Ans)

    else:
        print("Invalid input!")

    
if __name__ == "__main__":
    main()