def Facors(No):
    Factor_list = list()
    for i in range (1, No + 1):
        if (No % i == 0):
            Factor_list.append(i)
        
    return Factor_list

def main():
    Number = int(input("Enter a number: "))

    Ans = Facors(Number)
    print(Ans)

if __name__ == "__main__":
    main()