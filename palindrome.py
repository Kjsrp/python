def is_palindrome(s):

    return s == s[::-1]




inp = str(input("Enter a string: "))
if is_palindrome(inp):
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")    


    



