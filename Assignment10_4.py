def Even(No):
    Even_list = list()
    for i in range (2,No + 1, 2):
        Even_list.append(i)

    return Even_list

def Even_Ans(No):
    Even_list = list()
    for i in range (1, No+1):
        if (i % 2 == 0):
            Even_list.append(i)
    
    return Even_list

def main():
    Number = int(input("Enter a number: "))

    Ans = Even_Ans(Number)
    print (Ans)

if __name__ == "__main__":
    main()