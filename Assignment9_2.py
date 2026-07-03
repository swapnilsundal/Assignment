def ChkGreater(No1,No2):
    if (No1 > No2):
        return True
    else:
        return False
    
def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))

    if ChkGreater(No1, No2):
        print(No1," is Greater")
    else:
        print(No2," is Greater")

if __name__ == "__main__":
    main()
