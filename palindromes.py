'''
Alexander Brown
CSCI-195-A
10-15-23
'''
def isAlphabetic(char):
    ''' checks if character in string is between A and Z or a and z '''
    return 'A' <= char <= 'Z' or 'a' <= char <= 'z'

def isPalindrome(i):
    ''' checks if character is alphabetic then converts each character to lower case '''
    cleanString = [char.lower() for char in i if isAlphabetic(char)]
    
    ''' checks if converted string matches itself if reversed '''
    return cleanString == cleanString[::-1]

def main():
    userInput = input("Enter a string: ")
    if isPalindrome(userInput):
        print("Your string is a palindrome")
    else:
        print("The string is not a palindrome")

main()
