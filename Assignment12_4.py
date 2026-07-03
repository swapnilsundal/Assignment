def count(No):
    count_list = list()

    for i in range(1, No + 1):
        count_list.append(i)

    return count_list

def main():
    Number = int(input("Enter a number: "))

    Ret = count(Number)
    print (" ".join(map(str, Ret)))

if __name__ == "__main__":
    main()