No = input("Enter a number: ")

if No.isdigit():
    cube = int(No) ** 3
    print("Cube is: ", cube)
else:
    print("Invalid input!")
