def table(No):
    Table = list()
    for i in range(1, 11):
        Table.append(int(No) * i )
    return Table
def main():
    No = input("Enter a number: ")

    if No.isdigit():
        Ans = table(No)
        print (Ans)
    else:
        print("Invalid Input!")

if __name__ == "__main__":
    main()