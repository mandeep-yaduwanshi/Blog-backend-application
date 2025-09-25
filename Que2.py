# 2. Find the First Non-Repeating Character in a String
# Example: "aabbcdeff" → Output: "c"

def repeating(s):
    freq={}
    for ch in s:
        if ch in freq:
            freq[ch]+=1
        else:
         freq[ch]=1

    for ch in s:
        if freq[ch] ==1:
            return ch
        
    return False


print(repeating("aabbcdeff"))  


