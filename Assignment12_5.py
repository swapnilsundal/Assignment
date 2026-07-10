def Reverse(Number):  
    Number_list = list()  
    
    for i in range (Number, 0, -1):
        Number_list.append(i)
    
    return Number_list

def main():
    number = input("Enter a number: ")

    if number.isdigit():
        Ans = Reverse(int(number))
        print(" ".join(map(str, Ans)))

    else:
        print("Invlid Input!")

if __name__ == "__main__":
    main()