# 1.	Reverse a String Without Using [::-1] or Built-in Functions
# Note: Write a function to reverse a string manually (using loops or recursion).

def palindrome(s):
    left=0
    right=len(s)-1
    while left<right:
        if s[left] != s[right]:
            return False
        left +=1
        right -=1
    
    return True


print(palindrome("madam"))