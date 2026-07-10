def Perfect_Number(No):
    divisors = list()
    for i in range(1,(No // 2) + 1):
        if (No % i == 0):
            divisors.append(i)
    
    print(divisors)
    if (sum(divisors) == No):
        return True
    else:
        return False
    

def main():
    Number = int(input("enter a number: "))

    if (Perfect_Number(Number)):
        print("Its a perfect number")

    else:
        print("Its not a perfect number")


if __name__ == "__main__":
    main()
