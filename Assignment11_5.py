def Reverse(Number):    
    Ans = (Number[::-1])
    if (Ans == Number):
        return True
    else:
        False
def main():
    Number = input("Enter a number: ")

    if Number.isdigit():
        if Reverse(Number):
            print("Palindrome")
        else:
            print("Not a palindrome")

if __name__ == "__main__":
    main()