# # 
# 3.	Check if Two Strings are Anagrams
# Example: "listen" and "silent" → True
str1 = "listen"
str2 = "silent"
str1=sorted(str1)
str2=sorted(str2)
if str1 == str2:
    print("Anagram")
else:
    print("not anagram")
