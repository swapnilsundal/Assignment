def Grade_Calculator(Number):
    if (75 <= Number <= 100):
        return "Distinction"
    
    elif (60 <= Number < 75):
        return "First Class"
    
    elif (50 <= Number < 60):
        return "Second class"
    
    elif (Number < 50):
        return "Fail"
    
    else:
        return "Invalid Input"

def main():
    Mark = input("Enter marks: ")

    Ans = Grade_Calculator(int(Mark))

    print(f"Garde is: {Ans}")

if __name__ == "__main__":
    main()