def Odd(No):
    Odd_list = list()
    for i in range (1, No + 1, 2):
        Odd_list.append(i)
    
    return Odd_list

def Odd_Number(No):
    Odd_list = list()
    for i in range (1, No + 1):
        if (i % 2 != 0):
            Odd_list.append(i)

    return Odd_list

def main():
    Number = int(input("Enter a number: "))

    Ans = Odd_Number(Number)
    print(Ans)

if __name__ == "__main__":
    main()
