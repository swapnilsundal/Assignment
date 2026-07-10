def Area(No1, No2):
    return (No1 * No2)

def main():
    length = int(input("Enter length: "))
    width = int(input("Enter width: "))

    Ans = Area(length, width)
    print (f"Area of Rectangle is: {Ans}")

if __name__ == "__main__":
    main()