# 6. Count Character Frequencies in a String (Using dict / Counter)
# Input: "programming" → { 'p':1, 'r':2, 'o':1, 'g':2, 'a':1, 'm':2, 'i':1, 'n':1 }

data="programming"
freq={}
for ch in data:
        if ch in freq:
            freq[ch]+=1
        else:
         freq[ch]=1

print(freq)