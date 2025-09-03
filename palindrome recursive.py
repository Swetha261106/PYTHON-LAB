def palindrome(s):
    if len(s) <= 1:
        return True
    elif s[0] != s[-1]:
        return False
    else:
        return palindrome (s[1:-1])
text = input("Enter a string : ")
if  palindrome(text):
    print ("the string is a palindrome.")
else:
    print ("The string is not a palindrome.")
