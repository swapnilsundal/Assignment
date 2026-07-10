def Vowel(char):
    Vowels= ['a', 'e', 'i', 'o', 'u', "A", "E", "I", "O", "U"]
    if char in Vowels:
        return True
    else:
        return False
    
def main():
    character = input("Enter one character: ")

    if (Vowel((character))):
        print("Vowel")
    else:
        print("Not a Vowel")


if __name__ == "__main__":
    main()

