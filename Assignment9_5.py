def Divisibility(No):
    if (No % 3 == 0) and (No % 5 == 0):
        return True
    else:
        return False

def main():
    No = int(input("Enter a number: "))

    if Divisibility(No):
        print (No," is divisible by 3 and 5")
    else:
        print (No," is not divisible by either 3 or 5 or both")



if __name__ == "__main__":
    main()