def Prime(No):
    for i in range(2, No):
        if (No % i == 0):
            return True
        else:
            return False

def main():
    Number = int(input("Enter a number: "))
    
    if (Prime(Number)):
        print(Number," is not a prime number.")
    else:
        print(Number," is a prime number.")
    

if __name__ == "__main__":
    main()