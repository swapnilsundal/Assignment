def Area(r):
    return (3.14 * r ** 2)

def main():
    Radius = int(input("Enter radius: "))
    Ret = Area (Radius)
    print("Area of circle is: ", Ret)

if __name__ == "__main__":
    main() 